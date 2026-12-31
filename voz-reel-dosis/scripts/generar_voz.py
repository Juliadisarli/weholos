"""Genera la voz en off de un Dosis y los tiempos de cada palabra y escena.

Uso:
  python generar_voz.py <carpeta_produccion> [--motor elevenlabs|archivo|edge] [--audio descargado.mp3] [--voz hombre-40s|mujer-50s|mujer-30s|ID] [--velocidad 1.0] [--estabilidad 0.6] [--desde-escena N]

Lee <carpeta>/escenas.json y escribe:
  <carpeta>/voz/voz.mp3
  <carpeta>/voz/tiempos.json  -> {"duracion", "palabras": [...], "escenas": [{"n","ini","fin","palabras":[{"p","ini","fin"}]}]}
  (escenas[].palabras = cada palabra del guion, con su puntuación, y el momento exacto en que se dice)

Motores:
  elevenlabs (por defecto): necesita ELEVENLABS_API_KEY, en el entorno o en el .env de la raíz del repo.
     Usa el endpoint /with-timestamps (tiempos por letra) y el modelo eleven_v4.
  archivo: usa un audio ya generado en la web de ElevenLabs (--audio). No necesita key: Whisper lo escucha
     y le pone tiempo a cada palabra del guion. El texto del audio tiene que ser el del guion, completo.
  edge: voces neuronales gratuitas de Microsoft (paquete edge-tts). Solo para pruebas:
     usa un servicio no oficial y puede dejar de funcionar.
"""
import argparse
import asyncio
import base64
import json
import os
import re
import shutil
import ssl
import subprocess
import sys
import unicodedata
import urllib.request

VOCES = {  # voces de la serie, con el nombre que tienen en ElevenLabs: --voz acepta el nombre o cualquier ID
    "hombre-40s": "8mBRP99B2Ng2QwsJMFQl",  # "Dosis - Hombre Maduro 40s" (El Faraon), grave y serio. Oficial
    "mujer-50s": "kQ0Xixs8bMNEDJ39XaWl",  # "Dosis Mujer Madura 50s"
    "mujer-30s": "6GeY4S3FALEKQ17qEWby",  # "Dosis - Mujer 30s", cálida y cercana
}
VOZ_ELEVEN = VOCES["hombre-40s"]
MODELO = "eleven_v4"
FUERA_DE_VOZ = 3.0  # portada final con latido, la suma el editor
CIERRE_SEG = 4.5  # mínimo que se ve la pantalla final
AIRE_FINAL = 1.2  # tiempo que queda la pantalla después de la última palabra
PAUSA_CIERRE = 0.15  # respiro entre la última palabra y la pantalla final
PRONUNCIACION = {"weholos": "Ouiólos"}  # suena "Wiólos" (tilde: sin ella acentúa la última, 31/12/2026); con W, el v4 dice "Biolos"; "Uíolos" falla a veces (29/12/2026) · cómo se escribe para la voz; en pantalla va como en el guion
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

def acelerar(mp3, palabras, factor):
    """Cambia el ritmo sin cambiar el tono (ffmpeg atempo) y ajusta los tiempos en la misma proporción."""
    tmp = mp3 + ".tmp.mp3"
    subprocess.run([shutil.which("ffmpeg"), "-v", "error", "-y", "-i", mp3, "-af", f"atempo={factor}",
                    "-ar", "44100", "-b:a", "128k", tmp], check=True)
    os.replace(tmp, mp3)
    return [{**w, "ini": round(w["ini"] / factor, 3), "fin": round(w["fin"] / factor, 3)} for w in palabras]


def _contexto_ssl():
    """Certificados del sistema más los de certifi, si están: el Python de python.org en macOS no trae propios,
    y en Windows un antivirus o proxy puede usar uno que solo conoce el sistema."""
    contexto = ssl.create_default_context()
    try:
        import certifi
        contexto.load_verify_locations(cafile=certifi.where())
    except ImportError:
        pass
    return contexto


def eleven(texto, voz, velocidad, mp3, modelo=MODELO, estabilidad=0.6):
    key = _key()
    if not key:
        sys.exit("Falta ELEVENLABS_API_KEY. Ver SKILL.md, sección 'Conectar ElevenLabs'.")
    ignora_velocidad = modelo.startswith("eleven_v4")  # comprobado el 29/12/2026: 60,9 s a 1.0 y 60,5 s a 1.1
    body = json.dumps({
        "text": texto, "model_id": modelo, "language_code": "es",
        "voice_settings": {"stability": estabilidad, "similarity_boost": 0.75, "style": 0.2, "speed": 1.0 if ignora_velocidad else velocidad},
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
    if ignora_velocidad and velocidad != 1.0:
        palabras = acelerar(mp3, palabras, velocidad)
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


def archivo(texto, audio, mp3):
    """Copia el audio sin el silencio inicial y alinea las palabras del guion con lo que oye Whisper."""
    import difflib
    raiz = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    sys.path.insert(0, os.path.join(raiz, "editor-reel-dosis", "scripts"))
    from validar_sincronia import cargar_audio, escuchar, inicio_por_sonido
    subprocess.run([shutil.which("ffmpeg"), "-v", "error", "-y", "-i", audio, "-af",
                    "silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.05",
                    "-ar", "44100", "-b:a", "128k", mp3], check=True)
    onda = cargar_audio(mp3)
    oido = escuchar(onda)
    guion = texto.split()
    ini, fin = [None] * len(guion), [None] * len(guion)
    sm = difflib.SequenceMatcher(None, [_letras(p) for p in guion], [_letras(_hablado(w["p"])) for w in oido], autojunk=False)
    for op, a1, a2, b1, b2 in sm.get_opcodes():
        if op == "equal":
            for k in range(a2 - a1):
                ini[a1 + k], fin[a1 + k] = oido[b1 + k]["ini"], oido[b1 + k]["fin"]
        elif op == "replace":  # "cinco" / "5", "Piers" / "Pierce": repartir ese tramo según las letras
            t0, t1 = oido[b1]["ini"], oido[b2 - 1]["fin"]
            total, acum = sum(max(1, len(_letras(p))) for p in guion[a1:a2]), 0
            for k in range(a1, a2):
                n = max(1, len(_letras(guion[k])))
                ini[k], fin[k] = t0 + (t1 - t0) * acum / total, t0 + (t1 - t0) * (acum + n) / total
                acum += n
        elif op == "delete":
            print("AVISO: no se oye en el audio: " + " ".join(guion[a1:a2]))
        else:
            print("AVISO: el audio dice algo que no está en el guion: " + " ".join(w["p"] for w in oido[b1:b2]))
    iguales = sum(b.size for b in sm.get_matching_blocks()) / len(guion)
    if iguales < 0.85:
        sys.exit(f"El audio coincide solo en un {iguales:.0%} con el guion. ¿Es la toma de este Dosis?")
    for k in range(len(guion)):
        if ini[k] is None:
            ini[k] = fin[k - 1] if k else 0.0
            fin[k] = next((x for x in ini[k + 1:] if x is not None), ini[k] + 0.2)
        # Whisper adelanta las palabras que siguen a una pausa: usar el momento en que vuelve el sonido.
        if k:
            vueltas = inicio_por_sonido(onda, ini[k] - 0.15, min(fin[k] - 0.05, ini[k] + 0.7), minimo=6)
            if vueltas:
                ini[k] = vueltas[0]
        if k:
            ini[k] = max(ini[k], ini[k - 1])
        fin[k] = max(fin[k], ini[k] + 0.05)
    return [{"p": p, "ini": round(float(a), 3), "fin": round(float(b), 3)} for p, a, b in zip(guion, ini, fin)]


def desde_escena(carpeta, n, habladas, generar):
    """Rehace la voz desde la escena n hasta el final y la une a la toma que ya existe, en el silencio previo."""
    import numpy as np
    ffmpeg, voz = shutil.which("ffmpeg"), os.path.join(carpeta, "voz")
    mp3, nuevo = os.path.join(voz, "voz.mp3"), os.path.join(voz, "_nuevo.mp3")
    previo = json.load(open(os.path.join(voz, "tiempos.json"), encoding="utf-8"))
    k = next((i for i, e in enumerate(habladas) if e["n"] == n), 0)
    if not k:
        sys.exit("--desde-escena necesita una escena que exista y no sea la primera.")
    t0 = previo["escenas"][k]["palabras"][0]["ini"]
    antes = [w for w in previo["palabras"] if w["ini"] < t0 - 0.01]

    def onda(ruta):
        raw = subprocess.run([ffmpeg, "-v", "error", "-i", ruta, "-f", "s16le", "-ac", "1", "-ar", "44100", "-"],
                             capture_output=True, check=True).stdout
        return np.frombuffer(raw, np.int16).astype(np.float32) / 32768

    def fuerza(x):  # volumen de la parte hablada, sin contar los silencios
        r = np.sqrt((x[:len(x) // 2205 * 2205].reshape(-1, 2205) ** 2).mean(1))
        return np.sqrt((r[r > r.max() * 0.1] ** 2).mean())

    palabras = generar(" ".join(e["voz"].strip() for e in habladas[k:]).strip(), nuevo)
    a, b = onda(mp3), onda(nuevo)
    os.remove(nuevo)
    b = b * (fuerza(a) / fuerza(b))
    # cortar en el punto más silencioso entre la última palabra que queda y la primera nueva
    ini, fin = int((antes[-1]["fin"] - 0.05) * 44100), int(t0 * 44100)
    corte = min(range(ini, max(ini + 1, fin - 441), 220), key=lambda i: float((a[i:i + 441] ** 2).mean()))
    salto = int(t0 * 44100) - int(palabras[0]["ini"] * 44100)
    desde = max(0, corte - salto)
    a, b = a[:corte].copy(), b[desde:].copy()
    f = np.linspace(0, 1, 441, dtype=np.float32)  # 10 ms, para que la unión no haga clic
    a[-441:] *= f[::-1]
    b[:441] *= f
    unido = np.concatenate([a, np.zeros(max(0, desde + salto - corte), np.float32), b])
    subprocess.run([ffmpeg, "-v", "error", "-y", "-f", "f32le", "-ac", "1", "-ar", "44100", "-i", "-", "-b:a", "192k", mp3],
                   input=unido.astype(np.float32).tobytes(), check=True)
    return antes + [{**w, "ini": round(w["ini"] + salto / 44100, 3), "fin": round(w["fin"] + salto / 44100, 3)} for w in palabras]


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
    ap.add_argument("--motor", default="elevenlabs", choices=["elevenlabs", "archivo", "edge"])
    ap.add_argument("--audio", help="audio ya generado, para --motor archivo")
    ap.add_argument("--voz", help="nombre de una voz de la serie (" + ", ".join(VOCES) + ") o un ID")
    ap.add_argument("--modelo", default=MODELO, help="modelo de ElevenLabs (eleven_v4, eleven_multilingual_v2)")
    ap.add_argument("--estabilidad", type=float, default=0.6, help="0 a 1; más alta = más pareja y sobria, con menos gestos")
    ap.add_argument("--velocidad", type=float, default=1.0)
    ap.add_argument("--desde-escena", type=int, metavar="N", help="rehace solo de la escena N al final y conserva el resto de la toma")
    a = ap.parse_args()

    if a.motor == "elevenlabs" and a.voz:
        a.voz = VOCES.get(a.voz.lower(), a.voz)
        if not re.fullmatch(r"[A-Za-z0-9]{20}", a.voz):
            sys.exit(f"No conozco la voz '{a.voz}'. Opciones: {', '.join(VOCES)}, o un ID de ElevenLabs.")
    datos = json.load(open(os.path.join(a.carpeta, "escenas.json"), encoding="utf-8"))
    habladas = [{**e, "voz": _hablado(e["voz"])} for e in datos["escenas"]]
    texto = " ".join(e["voz"].strip() for e in habladas).strip()
    os.makedirs(os.path.join(a.carpeta, "voz"), exist_ok=True)
    mp3 = os.path.join(a.carpeta, "voz", "voz.mp3")
    if a.desde_escena:
        if a.motor != "elevenlabs":
            sys.exit("--desde-escena funciona solo con ElevenLabs.")
        palabras = desde_escena(a.carpeta, a.desde_escena, habladas,
                                lambda t, destino: eleven(t, a.voz or VOZ_ELEVEN, a.velocidad, destino, a.modelo, a.estabilidad))
    elif a.motor == "elevenlabs":
        palabras = eleven(texto, a.voz or VOZ_ELEVEN, a.velocidad, mp3, a.modelo, a.estabilidad)
    elif a.motor == "archivo":
        if not a.audio or not os.path.isfile(a.audio):
            sys.exit("Falta --audio con la ruta del audio descargado.")
        palabras = archivo(texto, a.audio, mp3)
    else:
        palabras = edge(texto, a.voz or VOZ_EDGE, a.velocidad, mp3)
    if not palabras:
        sys.exit("El motor no devolvió tiempos de palabras.")
    escenas, dur = tiempos_escenas(habladas, palabras)
    for e, subs, original in zip(escenas, subtitulos(habladas, palabras), datos["escenas"]):
        e["palabras"] = [{**w, "p": p} for w, p in zip(subs, original["voz"].split())]
    salida = {"motor": a.motor, "voz": a.voz or {"elevenlabs": VOZ_ELEVEN, "archivo": os.path.basename(a.audio or ""), "edge": VOZ_EDGE}[a.motor],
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
