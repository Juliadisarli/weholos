"""Sonidos sutiles de Dosis, sintetizados (sin licencias de terceros).

pista(eventos, duracion, destino) escribe un WAV mono con un sonido por evento {"t": seg, "s": nombre}:
  golpe     -> primer golpe del latido de la portada
  tuc       -> segundo golpe del latido, más suave
  pop       -> un objeto aparece
  soplo     -> algo entra desde abajo
  roce      -> algo se funde o se escribe
  campanita -> momento fuerte (palabra subrayada) y la URL del artículo
"""
import wave

import numpy as np

SR = 44100
SEPARACION = 0.35  # segundos mínimos entre dos sonidos: si caen juntos, queda el primero (la campanita tiene prioridad)
LATIDO = ("golpe", "tuc")  # van pegados: nunca se descartan entre sí
VOLUMEN = {"golpe": 0.7, "tuc": 0.45, "pop": 0.10, "soplo": 0.07, "roce": 0.045, "campanita": 0.07}


def _t(seg):
    return np.arange(int(seg * SR)) / SR


def _ruido(seg, desde, hasta):
    """Ruido con solo las frecuencias entre desde y hasta (Hz). Semilla fija: siempre suena igual."""
    n = int(seg * SR)
    f = np.fft.rfft(np.random.default_rng(7).normal(size=n))
    hz = np.fft.rfftfreq(n, 1 / SR)
    f[(hz < desde) | (hz > hasta)] = 0
    x = np.fft.irfft(f, n)
    return x / np.abs(x).max()


def _sonido(nombre):
    if nombre in LATIDO:
        t = _t(0.22)
        fase = 2 * np.pi * (65 * t + 130 * (1 - np.exp(-25 * t)) / 25)
        x = (np.sin(fase) + 0.35 * np.sin(2 * fase)) * np.exp(-19 * t) * np.minimum(1, t * 400)  # armónico: parlantes chicos
        return x / np.abs(x).max()
    elif nombre == "pop":
        t = _t(0.12)
        x = np.sin(2 * np.pi * (420 * t + 1800 * t ** 2)) * np.exp(-38 * t)
    elif nombre == "soplo":
        t = _t(0.35)
        x = _ruido(0.35, 300, 1800) * np.sin(np.pi * t / 0.35) ** 2
    elif nombre == "roce":
        t = _t(0.25)
        x = _ruido(0.25, 1500, 5000) * np.sin(np.pi * t / 0.25) ** 2
    elif nombre == "campanita":
        t = _t(0.9)
        x = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-d * t) for f, a, d in [(1046.5, 1, 5), (1568, .5, 7), (2093, .25, 9)])
    else:
        raise ValueError(f"Sonido desconocido: {nombre}")
    x = x * np.minimum(1, t * 300)  # entrada sin chasquido
    x = x * np.minimum(1, (t[-1] - t) * 100)
    return x / np.abs(x).max()


def elegir(eventos):
    """Deja todo el latido; del resto prioriza las campanitas y descarta lo que quede pegado a otro sonido."""
    quedan = []
    for e in sorted((e for e in eventos if e["s"] not in LATIDO), key=lambda e: (e["s"] != "campanita", e["t"])):
        if all(abs(e["t"] - q["t"]) >= SEPARACION for q in quedan):
            quedan.append(e)
    return sorted(quedan + [e for e in eventos if e["s"] in LATIDO], key=lambda e: e["t"])


def pista(eventos, duracion, destino, nivel=1.0):
    mezcla = np.zeros(int(duracion * SR) + SR)
    usados = elegir(eventos)
    for e in usados:
        x = _sonido(e["s"]) * VOLUMEN[e["s"]] * (1 if e["s"] in LATIDO else nivel)
        i = int(e["t"] * SR)
        mezcla[i:i + len(x)] += x[:len(mezcla) - i]
    with wave.open(str(destino), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(mezcla[:int(duracion * SR)], -1, 1) * 32767).astype("<i2").tobytes())
    return usados
