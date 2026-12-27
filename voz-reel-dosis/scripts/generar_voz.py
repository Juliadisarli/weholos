"""Genera la voz en off de un Dosis y los tiempos de cada palabra y escena.

Uso:
  python generar_voz.py <carpeta_produccion> [--motor elevenlabs|edge] [--voz ID] [--velocidad 0.93]

Lee <carpeta>/escenas.json y escribe:
  <carpeta>/voz/voz.mp3
  <carpeta>/voz/tiempos.json  -> {"duracion", "palabras": [...], "escenas": [{"n","ini","fin","palabras":[{"p","ini","fin"}]}]}
  (escenas[].palabras = cada palabra del guion, con su puntuación, y el momento exacto en que se dice)

Motores:
  elevenlabs (por defecto): necesita ELEVENLABS_API_KEY, en el entorno o en el .env de la raíz del repo.
     Usa el endpoint /with-timestamps (tiempos por letra) y el modelo eleven_multilingual_v2.
  edge: voces neuronales gratuitas de Microsoft (paquete edge-tts). Solo para pruebas:
     usa un servicio no oficial y puede dejar de funcionar.
"""
import argparse
import asyncio
import base64
import json
import os
import re
import ssl
import sys
import unicodedata
import urllib.request

VOZ_ELEVEN = "LH9vZGFwmJzGyYZz5DOc"  # "Dosis Voice", diseñada el 26/12/2026
FUERA_DE_VOZ = 3.0  # portada final con latido, la suma el editor
CIERRE_SEG = 4.5  # mínimo que se ve la pantalla final
AIRE_FINAL = 1.2  # tiempo que queda la pantalla después de la última palabra
PAUSA_CIERRE = 0.15  # respiro entre la última palabra y la pantalla final
PRONUNCIACION = {"weholos": "Wiolos"}  # cómo se escribe para la voz; en pantalla va como en el guion
VOZ_EDGE = "en-US-AvaMultilingualNeural"  # habla español nativo; la más natural de las gratuitas


def _key():
    """ELEVENLABS_API_KEY del entorno o, si no está, del .env de la raíz del repo (ignorado por git)."""
    if os.environ.get("ELEVENLABS_API_KEY"):
        return os.environ["ELEVENLABS_API_KEY"]
    carpeta = os.path.dirname(os.path.abspath(__file__))
    while True:
        env = os.path.join(carpeta, ".env")
        if os.path.isfile(env):
            for linea in open(env, encoding="utf-8-sig"):
                k, _, v = linea.partition("=")
                if k.strip() == "ELEVENLABS_API_KEY" and v.strip():
                    return v.strip().strip("\"'")
        arriba = os.path.dirname(carpeta)
        if arriba == carpeta:
            return None
        carpeta = arriba


def _hablado(texto):
    """Cambia cada palabra del diccionario por cómo debe sonar, sin alterar la cantidad de palabras."""
    for escrita, dicha in PRONUNCIACION.items():
        texto = re.sub(rf"\b{escrita}\b", dicha, texto, flags=re.I)
    return texto


def _letras(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9ñ]", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


# ---------- motores ----------

def _contexto_ssl():
    """El Python de python.org en macOS no trae certificados: usar los de certifi si están."""
    try:
        import certifi
    except ImportError:
        return None
    return ssl.create_default_context(cafile=certifi.where())


def eleven(texto, voz, velocidad, mp3):
    key = _key()
    if not key:
        sys.exit("Falta ELEVENLABS_API_KEY. Ver SKILL.md, sección 'Conectar ElevenLabs'.")
    body = json.dumps({
        "text": texto, "model_id": "eleven_multilingual_v2", "language_code": "es",
        "voice_settings": {"stability": 0.5, "similarity_boost": 0.75, "style": 0.2, "speed": velocidad},
    }).encode("utf-8")
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/text-to-speech/{voz}/with-timestamps?output_format=mp3_44100_128",
        data=body, headers={"xi-api-key": key, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=120, context=_contexto_ssl()) as r:
            data = json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        sys.exit(f"ElevenLabs respondió {e.code}: {e.read().decode('utf-8', 'ignore')[:400]}")
    open(mp3, "wb").write(base64.b64decode(data["audio_base64"]))
    al = data.get("normalized_alignment") or data["alignment"]
    palabras, actual, ini = [], "", None
    for ch, a, b in zip(al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]):
        if ch.isspace():
            if actual:
                palabras.append({"p": actual, "ini": ini, "fin": fin})
            actual, ini = "", None
            continue
        if ini is None:
            ini = a
        actual, fin = actual + ch, b
    if actual:
        palabras.append({"p": actual, "ini": ini, "fin": fin})
    return palabras


def edge(texto, voz, velocidad, mp3):
    import edge_tts

    async def run():
        pct = round((velocidad - 1) * 100)
        com = edge_tts.Communicate(texto, voz, rate=f"{pct:+d}%", boundary="WordBoundary")
        palabras = []
        with open(mp3, "wb") as f:
            async for c in com.stream():
                if c["type"] == "audio":
                    f.write(c["data"])
                elif c["type"] == "WordBoundary":
                    ini = c["offset"] / 1e7
                    palabras.append({"p": c["text"], "ini": ini, "fin": ini + c["duration"] / 1e7})
        return palabras

    return asyncio.run(run())


# ---------- tiempos por escena ----------

def tiempos_escenas(escenas, palabras):
    """Asigna palabras a escenas contando letras, así no importa cómo cada motor corta las palabras."""
    limites, acum = [], 0
    for e in escenas:
        limites.append(acum)
        acum += len(_letras(e["voz"]))
    inicios, cuenta, i = [], 0, 0
    for w in palabras:
        while i < len(limites) and cuenta >= limites[i]:
            inicios.append(w["ini"])
            i += 1
        cuenta += len(_letras(w["p"]))
    mudo = not escenas[-1]["voz"].strip()  # pantalla final sin voz
    fin_total = palabras[-1]["fin"] + (PAUSA_CIERRE + CIERRE_SEG if mudo else 0.6)
    if mudo:
        del inicios[len(escenas) - 1:]
        inicios += [fin_total] * (len(escenas) - 1 - len(inicios)) + [palabras[-1]["fin"] + PAUSA_CIERRE]
    while len(inicios) < len(escenas):
        inicios.append(fin_total)
    if not mudo:  # pantalla final con voz: que alcance para leerla
        fin_total = max(palabras[-1]["fin"] + AIRE_FINAL, inicios[len(escenas) - 1] + CIERRE_SEG)
    inicios[0] = 0.0
    return [{"n": e["n"], "ini": round(inicios[k], 3),
             "fin": round(inicios[k + 1] if k + 1 < len(escenas) else fin_total, 3)}
            for k, e in enumerate(escenas)], round(fin_total, 3)


def subtitulos(escenas, palabras):
    """Le da a cada palabra del guion (tal como se ve en pantalla, con su puntuación)
    el tiempo exacto en que la voz la pronuncia. Alinea por posición de letras."""
    marcas, acum = [], 0  # (letra_inicio, letra_fin, ini, fin) de cada palabra del motor
    for w in palabras:
        n = len(_letras(w["p"]))
        marcas.append((acum, acum + n, w["ini"], w["fin"]))
        acum += n

    def tiempo_en(pos, campo):
        for a, b, ini, fin in marcas:
            if a <= pos < b or (campo == "fin" and a < pos <= b):
                return ini if campo == "ini" else fin
        return marcas[-1][3]

    salida, pos, ultimo = [], 0, 0.0
    for e in escenas:
        lista = []
        for tok in e["voz"].split():
            n = len(_letras(tok))
            ini = tiempo_en(pos, "ini") if n else ultimo
            fin = tiempo_en(pos + n, "fin") if n else ultimo
            lista.append({"p": tok, "ini": round(ini, 3), "fin": round(fin, 3)})
            pos += n
            ultimo = fin
        salida.append(lista)
    return salida


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("carpeta")
    ap.add_argument("--motor", default="elevenlabs", choices=["elevenlabs", "edge"])
    ap.add_argument("--voz")
    ap.add_argument("--velocidad", type=float, default=0.93)
    a = ap.parse_args()

    datos = json.load(open(os.path.join(a.carpeta, "escenas.json"), encoding="utf-8"))
    habladas = [{**e, "voz": _hablado(e["voz"])} for e in datos["escenas"]]
    texto = " ".join(e["voz"].strip() for e in habladas).strip()
    os.makedirs(os.path.join(a.carpeta, "voz"), exist_ok=True)
    mp3 = os.path.join(a.carpeta, "voz", "voz.mp3")
    if a.motor == "elevenlabs":
        palabras = eleven(texto, a.voz or VOZ_ELEVEN, a.velocidad, mp3)
    else:
        palabras = edge(texto, a.voz or VOZ_EDGE, a.velocidad, mp3)
    if not palabras:
        sys.exit("El motor no devolvió tiempos de palabras.")
    escenas, dur = tiempos_escenas(habladas, palabras)
    for e, subs, original in zip(escenas, subtitulos(habladas, palabras), datos["escenas"]):
        e["palabras"] = [{**w, "p": p} for w, p in zip(subs, original["voz"].split())]
    salida = {"motor": a.motor, "voz": a.voz or (VOZ_ELEVEN if a.motor == "elevenlabs" else VOZ_EDGE),
              "duracion": dur, "palabras": palabras, "escenas": escenas}
    json.dump(salida, open(os.path.join(a.carpeta, "voz", "tiempos.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print(f"Voz: {mp3} · {dur:.1f} s · {len(palabras)} palabras · {len(escenas)} escenas")
    total, ritmo = dur + FUERA_DE_VOZ, len(palabras) / dur
    print(f"Reel completo: {total:.1f} s · {ritmo:.1f} palabras por segundo")
    if not 45 <= total <= 60:
        print("AVISO: el reel tiene que durar entre 45 y 60 s. Ajustar --velocidad o recortar el guion.")
    if ritmo > 2.8:
        print("AVISO: suena apurada. Generar otra toma: el ritmo cambia de una a otra aun con la misma velocidad.")
    for e in escenas:
        print(f"  escena {e['n']:>2}: {e['ini']:6.2f} – {e['fin']:6.2f}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
