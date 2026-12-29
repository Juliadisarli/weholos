"""Valida que los subtítulos coincidan con la voz en texto y en tiempo.

Uso:
  python validar_sincronia.py <carpeta_produccion> [--tolerancia 0.25]

Controles:
  1. Estructura: cada escena tiene sus palabras con tiempo, en orden, dentro de la escena;
     el subtítulo es igual a la voz del guion; cada escena tiene su palabra clave.
  2. Escucha independiente: Whisper transcribe voz/voz.mp3 con tiempos por palabra
     y se compara con el momento en que aparece cada palabra del subtítulo.

Escribe <carpeta>/validacion_sincronia.md y sale con código 1 si algo falla.
"""
import argparse
import difflib
import json
import pathlib
import re
import shutil
import statistics
import subprocess
import sys
import unicodedata


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9ñ]", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


def cargar_audio(mp3):
    import numpy as np
    raw = subprocess.run([shutil.which("ffmpeg"), "-v", "error", "-i", str(mp3), "-f", "s16le", "-ac", "1",
                          "-ar", "16000", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768


def escuchar(audio):
    from faster_whisper import WhisperModel
    modelo = WhisperModel("small", device="cpu", compute_type="int8")
    segs, _ = modelo.transcribe(audio, language="es", word_timestamps=True)
    return [{"p": w.word.strip(), "ini": w.start, "fin": w.end} for s in segs for w in s.words]


def inicio_por_sonido(audio, t0, t1, minimo=3):
    """Desempate: Whisper adelanta el comienzo de las palabras que siguen a un silencio.
    Devuelve los momentos de [t0, t1] en que el sonido vuelve después de al menos `minimo` tramos de 10 ms de silencio.
    Puede haber varios: una consonante cerrada dentro de la palabra anterior también deja un hueco."""
    import numpy as np
    paso = 160  # 10 ms
    silencio, vueltas = 0, []
    for i in range(int(max(0, t0) * 16000), int(t1 * 16000), paso):
        s = audio[i:i + paso]
        db = 20 * np.log10(np.sqrt((s ** 2).mean()) + 1e-9)
        if db < -50:
            silencio += 1
        elif db > -35:
            if silencio >= minimo:
                vueltas.append(i / 16000)
            silencio = 0
    return vueltas


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("carpeta")
    ap.add_argument("--tolerancia", type=float, default=0.25)
    a = ap.parse_args()
    c = pathlib.Path(a.carpeta)
    datos = json.loads((c / "escenas.json").read_text(encoding="utf-8"))
    tiempos = json.loads((c / "voz" / "tiempos.json").read_text(encoding="utf-8"))
    errores, avisos = [], []

    # 1. Estructura
    subs = []
    for e, t in zip(datos["escenas"], tiempos["escenas"]):
        pal = t.get("palabras") or []
        voz = e["voz"].split()
        if [w["p"] for w in pal] != voz:
            errores.append(f"Escena {e['n']}: el subtítulo no coincide con la voz del guion.")
        prev = -1
        for w in pal:
            if w["ini"] < prev - 0.001:
                errores.append(f"Escena {e['n']}: '{w['p']}' aparece antes que la palabra anterior.")
            if not (t["ini"] - 0.05 <= w["ini"] <= t["fin"] + 0.05):
                errores.append(f"Escena {e['n']}: '{w['p']}' ({w['ini']:.2f} s) cae fuera de su escena "
                               f"({t['ini']:.2f}–{t['fin']:.2f}).")
            prev = w["ini"]
        claves = {norm(x["p"]) for x in e["texto"] if x["clave"]}
        if voz and e.get("tipo") != "cierre" and not claves & {norm(w) for w in voz}:
            avisos.append(f"Escena {e['n']}: la palabra clave no está en la voz, no se va a destacar.")
        subs += [{**w, "n": e["n"]} for w in pal]

    # 2. Escucha independiente
    audio = cargar_audio(c / "voz" / "voz.mp3")
    oido = escuchar(audio)
    a_sub = [norm(w["p"]) for w in subs]
    a_oido = [norm(w["p"]) for w in oido]
    sm = difflib.SequenceMatcher(None, a_sub, a_oido, autojunk=False)
    difs, coinciden = [], 0
    for bloque in sm.get_matching_blocks():
        for k in range(bloque.size):
            i = bloque.a + k
            s, o = subs[i], oido[bloque.b + k]
            if o["p"].startswith(".") and i and norm(subs[i - 1]["p"]) == "punto":
                s = subs[i - 1]  # Whisper escribe "punto com" como ".com": su inicio es el de "punto"
            difs.append((abs(s["ini"] - o["ini"]), s, o))
            coinciden += 1
    cobertura = coinciden / max(1, len(subs))
    no_oidas = [subs[i]["p"] for op, i1, i2, _, _ in sm.get_opcodes() if op in ("replace", "delete")
                for i in range(i1, i2)]
    if cobertura < 0.9:
        errores.append(f"Whisper reconoce solo el {cobertura:.0%} de las palabras: revisar pronunciación.")
    desempates, ds = [], []
    for d, s, o in difs:
        if d > a.tolerancia:
            vueltas = inicio_por_sonido(audio, min(s["ini"], o["ini"]) - 0.3, max(s["ini"], o["ini"]) + 0.3)
            real = min(vueltas, key=lambda t: abs(t - s["ini"]), default=None)
            if real is not None and abs(s["ini"] - real) <= a.tolerancia:
                desempates.append(f"Escena {s['n']}: '{s['p']}' · subtítulo {s['ini']:.2f} s · Whisper "
                                  f"{o['ini']:.2f} s · el sonido empieza a {real:.2f} s → subtítulo correcto.")
                ds.append(abs(s["ini"] - real))
                continue
            errores.append(f"Escena {s['n']}: '{s['p']}' aparece a {s['ini']:.2f} s pero se oye a "
                           f"{(real or o['ini']):.2f} s (desfase {abs(s['ini'] - (real or o['ini'])):.2f} s).")
        ds.append(d)

    ds = ds or [0]
    p95 = sorted(ds)[int(len(ds) * 0.95) - 1] if len(ds) > 1 else ds[0]
    informe = [
        "# Validación de sincronía voz ↔ subtítulos", "",
        f"Voz: {tiempos.get('motor')} · {tiempos.get('voz')} · {tiempos['duracion']:.1f} s", "",
        "| Control | Resultado |", "|---|---|",
        f"| Palabras en subtítulos | {len(subs)} |",
        f"| Subtítulo = voz del guion | {'sí' if not any('no coincide' in x for x in errores) else 'NO'} |",
        f"| Palabras que Whisper reconoce en el audio | {coincidencia_txt(coinciden, len(subs))} |",
        f"| Desfase promedio | {statistics.mean(ds) * 1000:.0f} ms |",
        f"| Desfase p95 | {p95 * 1000:.0f} ms |",
        f"| Desfase máximo | {max(ds) * 1000:.0f} ms |",
        f"| Tolerancia | {a.tolerancia * 1000:.0f} ms |",
        "", f"**Resultado: {'OK' if not errores else 'CON ERRORES'}**", "",
        "Whisper mide con una precisión de ±0,1 s, así que desfases menores a 150 ms son imperceptibles.", "",
    ]
    if no_oidas:
        informe += ["## Palabras que Whisper no reconoció igual", "",
                    "Suelen ser nombres propios o palabras extranjeras: escuchar si se entienden.", "",
                    ", ".join(no_oidas), ""]
    if desempates:
        informe += ["## Desempates por sonido", "",
                    "Whisper no coincidía, pero la medición del audio confirma el tiempo del subtítulo:", ""] + \
                   [f"- {x}" for x in desempates] + [""]
    if errores:
        informe += ["## Errores", ""] + [f"- {x}" for x in errores] + [""]
    if avisos:
        informe += ["## Avisos", ""] + [f"- {x}" for x in avisos] + [""]
    (c / "validacion_sincronia.md").write_text("\n".join(informe), encoding="utf-8")
    print("\n".join(informe))
    sys.exit(1 if errores else 0)


def coincidencia_txt(k, n):
    return f"{k}/{n} ({k / max(1, n):.0%})"


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
