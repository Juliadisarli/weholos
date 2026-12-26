"""Arma el video final de un Dosis.

Uso:
  python renderizar.py <carpeta_produccion> [--fps 30] [--musica pista.mp3] [--efectos 1.0] [--procesos 3] [--previa]

Estructura: gancho relámpago (2 s, sin voz) -> escenas con voz -> pantalla del artículo con su URL
(escena "tipo": "cierre") -> tarjeta final (2 s).

Necesita en la carpeta: escenas.json, ilustraciones/NN.svg, voz/voz.mp3, voz/tiempos.json.
Escribe:
  reel.html          -> el reel animado (se puede abrir en el navegador para revisar)
  previa.jpg         -> hoja de contactos con un cuadro por escena (el primero es el cuadro 0)
  reel.mp4           -> video 1080x1920 con voz y sonidos sutiles (no con --previa)

Requiere Playwright (Python) y Google Chrome instalado, y ffmpeg en el PATH.
"""
import argparse
import concurrent.futures
import json
import os
import pathlib
import shutil
import subprocess
import sys

import efectos

AQUI = pathlib.Path(__file__).resolve().parent
ASSETS = AQUI.parent / "assets"
PLANTILLA = ASSETS / "plantilla.html"
TARJETA_SEG = 2.0
PORTADA_SEG = 2.0  # gancho relámpago en pantalla antes de la voz


def armar_html(carpeta):
    datos = json.loads((carpeta / "escenas.json").read_text(encoding="utf-8"))
    tiempos = json.loads((carpeta / "voz" / "tiempos.json").read_text(encoding="utf-8"))
    svgs = {}
    for e in datos["escenas"]:
        if e.get("tipo") == "cierre":
            continue
        f = carpeta / "ilustraciones" / f"{e['n']:02d}.svg"
        if not f.exists():
            sys.exit(f"Falta la ilustración {f}")
        svgs[e["n"]] = f.read_text(encoding="utf-8")
    tarjeta = datos.get("tarjeta", "Dosis, una idea a la vez")
    serie, _, lema = tarjeta.partition(",")
    html = PLANTILLA.read_text(encoding="utf-8")
    for k, v in {
        "{{FUENTES}}": (ASSETS / "fonts").as_uri(),
        "{{SERIE}}": serie.strip(), "{{LEMA}}": lema.strip(),
        "{{DATOS}}": json.dumps(datos, ensure_ascii=False),
        "{{TIEMPOS}}": json.dumps(tiempos, ensure_ascii=False),
        "{{SVGS}}": json.dumps(svgs, ensure_ascii=False),
        "{{TARJETA_SEG}}": str(TARJETA_SEG), "{{PORTADA_SEG}}": str(PORTADA_SEG),
    }.items():
        html = html.replace(k, v)
    destino = carpeta / "reel.html"
    destino.write_text(html, encoding="utf-8")
    return destino, tiempos


def previa(page, carpeta, tiempos):
    from PIL import Image
    cuadros = []
    momentos = [0.0] + [PORTADA_SEG + e["ini"] + (e["fin"] - e["ini"]) * 0.85 for e in tiempos["escenas"]]
    for k, t in enumerate(momentos):  # el primero es el cuadro 0: el gancho ya tiene que leerse
        page.evaluate(f"render({t})")
        tmp = carpeta / f"_p{k}.png"
        page.screenshot(path=str(tmp))
        cuadros.append(Image.open(tmp).resize((270, 480)))
        tmp.unlink()
    page.evaluate(f"render({PORTADA_SEG + tiempos['duracion'] + 1})")
    tmp = carpeta / "_pt.png"
    page.screenshot(path=str(tmp))
    cuadros.append(Image.open(tmp).resize((270, 480)))
    tmp.unlink()
    cols = 7
    filas = (len(cuadros) + cols - 1) // cols
    hoja = Image.new("RGB", (cols * 270, filas * 480), "#222222")
    for i, c in enumerate(cuadros):
        hoja.paste(c, ((i % cols) * 270, (i // cols) * 480))
    hoja.save(carpeta / "previa.jpg", quality=88)
    print(f"Previa: {carpeta / 'previa.jpg'}")


def tramo(args):
    """Renderiza los cuadros [a, b) en su propio Chrome: cada cuadro depende solo del tiempo."""
    html, ffmpeg, fps, a, b, destino = args
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        nav = p.chromium.launch(channel="chrome")
        page = nav.new_page(viewport={"width": 1080, "height": 1920})
        page.goto(html)
        page.evaluate("document.fonts.ready")
        page.wait_for_timeout(300)
        proc = subprocess.Popen([ffmpeg, "-v", "error", "-y", "-f", "image2pipe", "-framerate", str(fps),
                                 "-c:v", "mjpeg", "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                                 "-crf", "20", "-preset", "medium", destino], stdin=subprocess.PIPE)
        for i in range(a, b):
            page.evaluate(f"render({i / fps})")
            proc.stdin.write(page.screenshot(type="jpeg", quality=92))
        proc.stdin.close()
        if proc.wait():
            raise RuntimeError(f"ffmpeg falló en {destino}")
        nav.close()
    return destino


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("carpeta")
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--musica")
    ap.add_argument("--previa", action="store_true")
    ap.add_argument("--efectos", type=float, default=1.0, help="volumen de los sonidos sutiles (0 = sin sonidos, salvo el gancho)")
    ap.add_argument("--procesos", type=int, default=3, help="Chromes en paralelo")
    a = ap.parse_args()
    carpeta = pathlib.Path(a.carpeta).resolve()
    html, tiempos = armar_html(carpeta)
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg and not a.previa:
        sys.exit("No encuentro ffmpeg en el PATH.")

    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        nav = p.chromium.launch(channel="chrome")
        page = nav.new_page(viewport={"width": 1080, "height": 1920})
        page.goto(html.as_uri())
        page.evaluate("document.fonts.ready")
        page.wait_for_timeout(300)
        previa(page, carpeta, tiempos)
        if a.previa:
            nav.close()
            return
        dur = page.evaluate("window.DURACION")
        eventos = page.evaluate("window.EVENTOS()")
        nav.close()
    total = int(dur * a.fps)
    n = max(1, a.procesos)
    cortes = [total * k // n for k in range(n + 1)]
    partes = [carpeta / f"_t{k}.mp4" for k in range(n)]
    with concurrent.futures.ProcessPoolExecutor(n) as ex:
        list(ex.map(tramo, [(html.as_uri(), ffmpeg, a.fps, cortes[k], cortes[k + 1], str(partes[k])) for k in range(n)]))
    lista = carpeta / "_tramos.txt"
    lista.write_text("".join(f"file '{x.name}'\n" for x in partes), encoding="utf-8")
    mudo = carpeta / "_mudo.mp4"
    subprocess.run([ffmpeg, "-v", "error", "-y", "-f", "concat", "-i", str(lista), "-c", "copy", str(mudo)], check=True)
    for x in partes + [lista]:
        x.unlink()

    salida = carpeta / "reel.mp4"
    sonidos = carpeta / "_efectos.wav"
    for e in efectos.pista(eventos, dur, sonidos, a.efectos):
        print(f"  sonido {e['t']:6.2f} s  {e['s']}")
    cmd = [ffmpeg, "-v", "error", "-y", "-i", str(mudo), "-i", str(carpeta / "voz" / "voz.mp3"), "-i", str(sonidos)]
    filtros = [f"[1:a]aresample=44100,adelay={int(PORTADA_SEG * 1000)}:all=1[v]"]
    pistas = "[v][2:a]"
    if a.musica:
        cmd += ["-stream_loop", "-1", "-i", a.musica]
        filtros.append("[3:a]volume=0.12[m]")
        pistas += "[m]"
    filtros.append(f"{pistas}amix=inputs={pistas.count('[')}:duration=longest:normalize=0,alimiter=limit=0.95:level=0,apad[a]")
    cmd += ["-filter_complex", ";".join(filtros), "-map", "0:v", "-map", "[a]"]
    cmd += ["-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{dur:.2f}", str(salida)]
    subprocess.run(cmd, check=True)
    mudo.unlink()
    sonidos.unlink()
    print(f"Video: {salida} · {dur:.1f} s")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
