"""Ilustraciones del Dosis 'Un límite no es un muro'. Genera ilustraciones/NN.svg.

Correr desde la raíz del repo:
  python "05 Reel 2 Dosis In progress/produccion/2027-03-09-un-limite-no-es-un-muro/ilustraciones.py"

Los números de `palabra=` cuentan las palabras de la voz de cada escena desde 0.
"""
import json
import os
import sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(RAIZ, "ilustrador-reel-dosis", "scripts"))
from dibujo import *  # noqa: E402,F401,F403

AQUI = os.path.dirname(os.path.abspath(__file__))
FONDOS = {e["n"]: e["fondo"] for e in json.load(open(os.path.join(AQUI, "escenas.json"), encoding="utf-8"))["escenas"] if e.get("tipo") != "cierre"}


def pensamiento(f, x, y, txt, tam=80, w=200):
    """Globo de texto corto; (x, y) = centro."""
    forma = (f'<rect x="{x - w}" y="{y - 80}" width="{2 * w}" height="150" rx="70" fill="{relleno(f)}" stroke="{tinta(f)}"/>'
             f'<circle cx="{x - w + 40}" cy="{y + 100}" r="18" stroke="{tinta(f)}"/><circle cx="{x - w}" cy="{y + 140}" r="10" stroke="{tinta(f)}"/>')
    return forma + texto_mano(f, x, y + 20, txt, tam, ACENTO)


def e1(f):
    return [piso(f), muro(f, 700), monigote(f, 240, cara="neutra"), aparece(cruz(f, 700, 680, 170), 4)]


def e2(f):
    return [piso(f), aparece(puerta(f, 640, escala=1.15), 2), monigote(f, 380, pose="saca", cara="feliz")]


def e3(f):
    return [piso(f), monigote(f, 280, cara="feliz"), monigote(f, 800, cara="feliz", mira=-1),
            aparece(globo(f, 720, 330, 0.9), 1)]


def e4(f):
    return [piso(f), monigote(f, 330, cara="esfuerzo"), aparece(pensamiento(f, 680, 300, "NO", 130, 180), 3)]


def e5(f):
    return [piso(f), monigote(f, 540, pose="cabizbajo", cara="triste"), aparece(calendario(f, 140, 230, "", 220, 200), 0),
            aparece(papeles(f, 790, pilas=2, alto=11), 2), aparece(celular(f, 860, 380), 4)]


def e6(f):
    return [piso(f), puerta(f, 210, estado="abierta"), aparece(monigote(f, 470, escala=0.85, cara="feliz"), 0),
            aparece(monigote(f, 660, escala=0.85, cara="neutra"), 1), aparece(monigote(f, 850, escala=0.85, cara="feliz"), 3)]


def e7(f):
    luna = f'<path d="M200,190 a80,80 0 1,0 70,120 a64,64 0 1,1 -70,-120 Z" fill="{acento(f)}" stroke="{tinta(f)}" stroke-width="5"/>'
    return [piso(f), aparece(luna, 2), monigote(f, 430, pose="sentado", cara="triste"), aparece(bateria(f, 790, 640, 1.0, 0.25), 6)]


def e8(f):
    return [piso(f), monigote(f, 330, pose="cabizbajo", cara="esfuerzo", mira=-1), monigote(f, 760, cara="triste"),
            aparece(texto_mano(f, 540, 420, "!!!", 150, ACENTO), 2)]


def e9(f):
    return [piso(f), puerta(f, 260, estado="entornada"), monigote(f, 570, cara="feliz"),
            aparece(planta(f, 850, escala=0.8, estado="chica"), 6)]


def e10(f):
    return [piso(f), puerta(f, 540, estado="entornada"), monigote(f, 220, cara="feliz"), monigote(f, 860, cara="neutra", mira=-1)]


def e11(f):
    return [piso(f), monigote(f, 250, cara="feliz"), aparece(pensamiento(f, 660, 320, "Déjame pensarlo", 76, 300), 4)]


def e12(f):
    return [piso(f), monigote(f, 330, pose="celebrando", cara="feliz"), aparece(planta(f, 780, estado="grande"), 5, "sube")]


def e13(f):
    return [piso(f), monigote(f, 260, pose="saca", cara="feliz"), aparece(sobre(f, 540, 560, 1.1), 7, "sube"),
            monigote(f, 820, pose="cabizbajo", cara="neutra", mira=-1)]


def e14(f):
    return [piso(f), monigote(f, 250, cara="feliz"), aparece(globo(f, 640, 330, 1.2), 2)]


def e15(f):
    return [piso(f), puerta(f, 420, escala=1.15), aparece(pregunta(f, 800, 450, 2.0), 3)]


if __name__ == "__main__":
    os.makedirs(os.path.join(AQUI, "ilustraciones"), exist_ok=True)
    for n, fondo in FONDOS.items():
        svg = escena(fondo, *globals()[f"e{n}"](fondo))
        open(os.path.join(AQUI, "ilustraciones", f"{n:02d}.svg"), "w", encoding="utf-8").write(svg)
    print(f"{len(FONDOS)} ilustraciones en {os.path.join(AQUI, 'ilustraciones')}")
