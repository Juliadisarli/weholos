"""Arma el video final de un Dosis.

Uso:
  python renderizar.py <carpeta_produccion> [--fps 30] [--musica pista.mp3] [--previa]

Necesita en la carpeta: escenas.json, ilustraciones/NN.svg, voz/voz.mp3, voz/tiempos.json.
Escribe:
  reel.html          -> el reel animado (se puede abrir en el navegador para revisar)
  previa.jpg         -> hoja de contactos con un cuadro por escena
  reel.mp4           -> video 1080x1920 con voz (no con --previa)

Requiere Playwright (Python) y Google Chrome instalado, y ffmpeg en el PATH.
"""
import argparse
import json
import os
import pathlib
import shutil
import subprocess
import sys

AQUI = pathlib.Path(__file__).resolve().parent
ASSETS = AQUI.parent / "assets"
TARJETA_SEG = 2.0


def armar_html(carpeta):
    datos = json.loads((carpeta / "escenas.json").read_text(encoding="utf-8"))
    tiempos = json.loads((carpeta / "voz" / "tiempos.json").read_text(encoding="utf-8"))
    svgs = {}
    for e in datos["escenas"]:
        f = carpeta / "ilustraciones" / f"{e['n']:02d}.svg"
        if not f.exists():
            sys.exit(f"Falta la ilustración {f}")
        svgs[e["n"]] = f.read_text(encoding="utf-8")
    tarjeta = datos.get("tarjeta", "Dosis, una idea a la vez")
    serie, _, lema = tarjeta.partition(",")
    html = (ASSETS / "plantilla.html").read_text(encoding="utf-8")
    for k, v in {
        "{{FUENTES}}": (ASSETS / "fonts").as_uri(),
        "{{SERIE}}": serie.strip(), "{{LEMA}}": lema.strip(),
        "{{DATOS}}": json.dumps(datos, ensure_ascii=False),
        "{{TIEMPOS}}": json.dumps(tiempos, ensure_ascii=False),
        "{{SVGS}}": json.dumps(svgs, ensure_ascii=False),
        "{{TARJETA_SEG}}": str(TARJETA_SEG),
    }.items():
        html = html.replace(k, v)
    destino = carpeta / "reel.html"
    destino.write_text(html, encoding="utf-8")
    return destino, tiempos


def previa(page, carpeta, tiempos):
    from PIL import Image
    cuadros = []
    for e in tiempos["escenas"]:
        t = e["ini"] + (e["fin"] - e["ini"]) * 0.85
        page.evaluate(f"render({t})")
        tmp = carpeta / f"_p{e['n']}.png"
        page.screenshot(path=str(tmp))
        cuadros.append(Image.open(tmp).resize((270, 480)))
        tmp.unlink()
    page.evaluate(f"render({tiempos['duracion'] + 1})")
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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("carpeta")
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--musica")
    ap.add_argument("--previa", action="store_true")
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
        total = int(dur * a.fps)
        mudo = carpeta / "_mudo.mp4"
        proc = subprocess.Popen([ffmpeg, "-v", "error", "-y", "-f", "image2pipe", "-framerate", str(a.fps),
                                 "-c:v", "mjpeg", "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                                 "-crf", "20", "-preset", "medium", str(mudo)], stdin=subprocess.PIPE)
        for i in range(total):
            page.evaluate(f"render({i / a.fps})")
            proc.stdin.write(page.screenshot(type="jpeg", quality=92))
            if i % (a.fps * 5) == 0:
                print(f"  {i / a.fps:5.1f} / {dur:.1f} s", flush=True)
        proc.stdin.close()
        proc.wait()
        nav.close()

    salida = carpeta / "reel.mp4"
    cmd = [ffmpeg, "-v", "error", "-y", "-i", str(mudo), "-i", str(carpeta / "voz" / "voz.mp3")]
    if a.musica:
        cmd += ["-stream_loop", "-1", "-i", a.musica, "-filter_complex",
                "[2:a]volume=0.12[m];[1:a][m]amix=inputs=2:duration=first:dropout_transition=0,apad[a]",
                "-map", "0:v", "-map", "[a]"]
    else:
        cmd += ["-af", "apad", "-map", "0:v", "-map", "1:a"]
    cmd += ["-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{dur:.2f}", str(salida)]
    subprocess.run(cmd, check=True)
    mudo.unlink()
    print(f"Video: {salida} · {dur:.1f} s")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
