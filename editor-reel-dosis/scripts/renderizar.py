"""Arma el video final de un Dosis.

Uso:
  python renderizar.py <carpeta_produccion> [--fps 30] [--musica pista.mp3|no] [--musica-db 18] [--solo-audio --salida otro.mp4] [--efectos 1.0] [--procesos 3] [--previa]

Estructura: escenas con voz (arranca directo) -> pantalla del artículo con voz (escena "tipo": "cierre")
-> portada con latido (3 s, sin voz).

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
import re
import shutil
import subprocess
import sys
import urllib.parse

import efectos

AQUI = pathlib.Path(__file__).resolve().parent
ASSETS = AQUI.parent / "assets"
MUSICA = ASSETS / "musica" / "dosis-ambiente.mp3"  # generada en ElevenLabs Music para la serie
PLANTILLA = ASSETS / "plantilla.html"
PORTADA_SEG = 3.0  # portada al final, después de la voz


def _relativa(ruta, carpeta):
    """Ruta desde la carpeta de producción: reel.html se sube al repo y tiene que abrir en cualquier equipo."""
    return urllib.parse.quote(pathlib.Path(os.path.relpath(ruta, carpeta.resolve())).as_posix())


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
        "{{FUENTES}}": _relativa(ASSETS / "fonts", carpeta),
        "{{SERIE}}": serie.strip(), "{{LEMA}}": lema.strip(),
        "{{DATOS}}": json.dumps(datos, ensure_ascii=False),
        "{{TIEMPOS}}": json.dumps(tiempos, ensure_ascii=False),
        "{{SVGS}}": json.dumps(svgs, ensure_ascii=False),
        "{{PORTADA_SEG}}": str(PORTADA_SEG), "{{MARCA}}": _relativa(ASSETS / "marca", carpeta),
    }.items():
        html = html.replace(k, v)
    destino = carpeta / "reel.html"
    destino.write_text(html, encoding="utf-8")
    return destino, tiempos


def previa(page, carpeta, tiempos):
    from PIL import Image
    cuadros = []
    momentos = [e["ini"] + (e["fin"] - e["ini"]) * 0.85 for e in tiempos["escenas"]] + [tiempos["duracion"] + PORTADA_SEG - 0.1]
    for k, t in enumerate(momentos):  # la portada cierra la hoja
        page.evaluate(f"render({t})")
        tmp = carpeta / f"_p{k}.png"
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


def sonoridad(ffmpeg, audio):
    """Volumen percibido de un audio, en LUFS."""
    out = subprocess.run([ffmpeg, "-hide_banner", "-nostats", "-i", str(audio), "-vn", "-af", "ebur128", "-f", "null", "-"],
                         capture_output=True, text=True, encoding="utf-8", errors="ignore").stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", out)[-1])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("carpeta")
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--musica", default=str(MUSICA), help="pista de fondo (por defecto, la de la serie; 'no' para dejarlo sin música)")
    ap.add_argument("--musica-db", type=float, default=18, help="cuántos dB más baja que la voz va la música")
    ap.add_argument("--solo-audio", action="store_true", help="usa la imagen del reel.mp4 que ya existe y solo rehace el sonido")
    ap.add_argument("--salida", default="reel.mp4", help="nombre del video final")
    ap.add_argument("--previa", action="store_true")
    ap.add_argument("--efectos", type=float, default=1.0, help="volumen de los sonidos sutiles (0 = sin sonidos, salvo el latido)")
    ap.add_argument("--procesos", type=int, default=3, help="Chromes en paralelo")
    a = ap.parse_args()
    if a.musica == "no":
        a.musica = None
    elif not pathlib.Path(a.musica).is_file():
        sys.exit(f"No encuentro la música: {a.musica}")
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
        if not a.solo_audio:
            previa(page, carpeta, tiempos)
        if a.previa:
            nav.close()
            return
        dur = page.evaluate("window.DURACION")
        eventos = page.evaluate("window.EVENTOS()")
        nav.close()
    if a.solo_audio:
        mudo = carpeta / "reel.mp4"
        if a.salida == "reel.mp4":
            sys.exit("Con --solo-audio hay que dar otro nombre en --salida.")
    else:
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

    salida = carpeta / a.salida
    sonidos = carpeta / f"_efectos_{salida.stem}.wav"
    for e in efectos.pista(eventos, dur, sonidos, a.efectos):
        print(f"  sonido {e['t']:6.2f} s  {e['s']}")
    cmd = [ffmpeg, "-v", "error", "-y", "-i", str(mudo), "-i", str(carpeta / "voz" / "voz.mp3"), "-i", str(sonidos)]
    filtros = [f"[1:a]aresample=44100[v]"]
    pistas = "[v][2:a]"
    if a.musica:
        cmd += ["-stream_loop", "-1", "-i", a.musica]
        # Siempre a la misma distancia de la voz, sin graves ni choque con las consonantes, y con entrada y salida suaves
        ganancia = sonoridad(ffmpeg, carpeta / "voz" / "voz.mp3") - a.musica_db - sonoridad(ffmpeg, a.musica)
        filtros.append(f"[3:a]aresample=44100,volume={ganancia:.1f}dB,highpass=f=90,equalizer=f=2500:t=q:w=0.8:g=-4,"
                       f"afade=t=in:d=1.5,afade=t=out:st={dur - 2.5:.2f}:d=2.5[m]")
        pistas += "[m]"
    filtros.append(f"{pistas}amix=inputs={pistas.count('[')}:duration=longest:normalize=0,alimiter=limit=0.95:level=0,apad[a]")
    cmd += ["-filter_complex", ";".join(filtros), "-map", "0:v", "-map", "[a]"]
    cmd += ["-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{dur:.2f}", str(salida)]
    subprocess.run(cmd, check=True)
    if not a.solo_audio:
        mudo.unlink()
    sonidos.unlink()
    print(f"Video: {salida} · {dur:.1f} s")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
