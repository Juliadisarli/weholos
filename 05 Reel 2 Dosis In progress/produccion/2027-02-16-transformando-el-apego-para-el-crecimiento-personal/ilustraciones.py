"""Ilustraciones del Dosis 'Cuanto más aprietas, más se te escapa'. Genera ilustraciones/NN.svg.

Correr desde la raíz del repo:
  python "05 Reel 2 Dosis In progress/produccion/2027-02-16-transformando-el-apego-para-el-crecimiento-personal/ilustraciones.py"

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


def e1(f):
    return [piso(f), aparece(mano(f, 540, 470, 1.4, cerrada=True), 0)]


def e2(f):
    return [aparece(mano(f, 560, 560, 1.6, corazon=True), 4)]


def e3(f):
    return [piso(f), monigote(f, 430, pose="mirando_celular", cara="neutra"), aparece(sobre(f, 800, 420), 2)]


def e4(f):
    return [piso(f), monigote(f, 280, pose="mirando_celular", cara="neutra"), reloj(f, 730, 480, 190, 10),
            aparece(pregunta(f, 960, 270, 1.2), 3)]


def e5(f):
    nube_ = globo_dudas(f, 660, 330)
    return [piso(f), monigote(f, 300, cara="triste"), aparece(nube_, 2)]


def globo_dudas(f, x, y):
    forma = (f'<path d="M-200,-110 L200,-110 Q225,-110 225,-85 L225,60 Q225,85 200,85 L-60,85 L-135,145 L-120,85 L-200,85 '
             f'Q-225,85 -225,60 L-225,-85 Q-225,-110 -200,-110 Z" fill="{relleno(f)}" stroke="{tinta(f)}"/>')
    return grupo(forma + "".join(pregunta(f, d, 0, 0.9) for d in (-120, 0, 120)), x, y)


def e6(f):
    return [piso(f), monigote(f, 270, pose="mirando_celular", cara="esfuerzo"), aparece(globo(f, 590, 250, 0.65), 0),
            aparece(globo(f, 820, 430, 0.65), 2), aparece(lupa(f, 650, 620, 90), 3)]


def e7(f):
    return [piso(f), monigote(f, 240, pose="saca", cara="triste"), monigote(f, 780, cara="neutra", mira=1),
            aparece(flecha(f, 640, 330, 960, 320, ACENTO), 5)]


def e8(f):
    return [piso(f), monigote(f, 230, pose="cabizbajo", cara="triste"), aparece(mano(f, 700, 470, 1.1, cerrada=True), 5)]


def e9(f):
    return [calendario(f, 110, 190, "HOY", 240, 200, tam=60), aparece(mano(f, 610, 620, 1.5), 3)]


def e10(f):
    t = tinta(f)
    mesa = f'<path d="M720,690 L990,690 M750,690 L750,880 M960,690 L960,880" stroke="{t}" stroke-width="10"/>'
    return [piso(f), monigote(f, 220, cara="feliz"), mesa, aparece(celular(f, 855, 620, brillo=False), 2),
            aparece(reloj(f, 520, 370, 150, 60), 5)]


def e11(f):
    return [aparece(mano(f, 560, 560, 1.6, corazon=True), 6)]


def e12(f):
    return [piso(f), monigote(f, 260, pose="saca", cara="feliz"), aparece(sobre(f, 540, 560, 1.1), 4, "sube"),
            monigote(f, 820, cara="feliz", mira=-1)]


def e13(f):
    return [piso(f), monigote(f, 220, cara="feliz"), aparece(globo(f, 500, 330), 2), mano(f, 760, 680, 0.8, corazon=True)]


def e14(f):
    return [piso(f), mano(f, 440, 470, 1.3, cerrada=True), aparece(pregunta(f, 830, 380, 2.0), 2)]


if __name__ == "__main__":
    os.makedirs(os.path.join(AQUI, "ilustraciones"), exist_ok=True)
    for n, fondo in FONDOS.items():
        svg = escena(fondo, *globals()[f"e{n}"](fondo))
        open(os.path.join(AQUI, "ilustraciones", f"{n:02d}.svg"), "w", encoding="utf-8").write(svg)
    print(f"{len(FONDOS)} ilustraciones en {os.path.join(AQUI, 'ilustraciones')}")
