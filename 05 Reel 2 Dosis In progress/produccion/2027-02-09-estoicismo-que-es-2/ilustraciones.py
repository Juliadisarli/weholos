"""Ilustraciones del Dosis 'No controlas la lluvia, sí tu paraguas'. Genera ilustraciones/NN.svg.

Correr desde la raíz del repo:
  python "05 Reel 2 Dosis In progress/produccion/2027-02-09-estoicismo-que-es-2/ilustraciones.py"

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


def caen(f, x1, x2, y1, filas=2, paso=90):
    return lluvia(f, [(x + (i % 2) * 40, y1 + i * 110) for i in range(filas) for x in range(x1, x2, paso)])


def cubierto(f, x, cara="feliz"):
    """Monigote con el paraguas abierto."""
    return monigote(f, x, pose="saca", cara=cara) + paraguas(f, x + 85, 690)


def e1(f):
    return [piso(f), nube(f, 540, 150, 1.6), aparece(caen(f, 120, 330, 290, 4) + caen(f, 800, 1000, 290, 4), 3, "fade"),
            monigote(f, 460, pose="saca", cara="feliz"), aparece(paraguas(f, 545, 690), 4)]


def e2(f):
    return [piso(f), aparece(nube(f, 540, 280, 2.0), 5), monigote(f, 540, cara="neutra")]


def e3(f):
    t, c = tinta(f), acento(f)
    auto = (f'<path d="M-90,20 L-90,-10 L-55,-15 L-30,-50 L40,-50 L65,-15 L95,-5 L95,20 Z" fill="{c}" stroke="{t}"/>'
            f'<circle cx="-45" cy="24" r="22" fill="{relleno(f)}" stroke="{t}"/><circle cx="50" cy="24" r="22" fill="{relleno(f)}" stroke="{t}"/>')
    return [aparece(grupo(auto, 220, 500, 1.6), 0), aparece(celular(f, 540, 500), 1), aparece(globo(f, 850, 490, 0.75), 4),
            caen(f, 180, 940, 150, 1, 120)]


def e4(f):
    return [piso(f), monigote(f, 420, pose="celebrando", cara="esfuerzo"), aparece(nube(f, 470, 330, 1.2), 5)]


def e5(f):
    return [piso(f), monigote(f, 540, cara="triste"), nube(f, 540, 300, 1.0),
            aparece(flecha(f, 760, 420, 760, 720, ACENTO), 1) + aparece(flecha(f, 320, 720, 320, 420, ACENTO), 4)]


def e6(f):
    t = tinta(f)
    casa = (f'<path d="M600,880 L600,560 L780,420 L960,560 L960,880" stroke="{t}" stroke-width="10"/>'
            f'<rect x="730" y="690" width="100" height="190" fill="{acento(f)}" stroke="{t}"/>')
    return [piso(f), casa, monigote(f, 350, pose="cabizbajo", cara="triste"), aparece(nube(f, 360, 300, 0.9), 4)]


def e7(f):
    return [piso(f), monigote(f, 280, pose="cabizbajo", cara="neutra"), monigote(f, 760, cara="triste", mira=-1),
            aparece(nube(f, 760, 260, 1.0), 3), aparece(caen(f, 670, 880, 370, 1, 70), 5)]


def e8(f):
    return [piso(f), nube(f, 230, 150, 1.1), caen(f, 130, 330, 270, 2), monigote(f, 540, pose="saca", cara="neutra"),
            aparece(paraguas(f, 625, 690, abierto=False), 7)]


def e9(f):
    return [piso(f), calendario(f, 130, 200, "HOY", 240, 200, tam=60), monigote(f, 620, pose="mirando_celular", cara="neutra"),
            aparece(enfasis(620, 550, 90, [-140, -110, -70, -40], 40), 4, "fade")]


def e10(f):
    return [piso(f), monigote(f, 250, pose="saca", cara="neutra"), paraguas(f, 335, 690, abierto=False),
            aparece(globo(f, 650, 330, 1.2), 1), aparece(pregunta(f, 930, 620, 1.8), 3)]


def e11(f):
    return [piso(f), nube(f, 540, 140, 1.5), monigote(f, 450, pose="saca", cara="feliz"), aparece(paraguas(f, 535, 690), 5),
            aparece(caen(f, 110, 300, 300, 4) + caen(f, 790, 990, 300, 4), 9, "fade")]


def e12(f):
    return [piso(f), nube(f, 540, 140, 1.5), caen(f, 110, 300, 300, 4), caen(f, 790, 990, 300, 4), cubierto(f, 450)]


def e13(f):
    return [piso(f), monigote(f, 260, pose="saca", cara="feliz"), aparece(sobre(f, 540, 560, 1.1), 3, "sube"),
            monigote(f, 820, cara="feliz", mira=-1)]


def e14(f):
    return [piso(f), cubierto(f, 230), aparece(globo(f, 700, 340), 2)]


def e15(f):
    return [piso(f), nube(f, 540, 140, 1.4), caen(f, 120, 280, 290, 4), caen(f, 760, 900, 290, 2), cubierto(f, 420, "neutra"),
            aparece(pregunta(f, 890, 640, 1.9), 1)]


if __name__ == "__main__":
    os.makedirs(os.path.join(AQUI, "ilustraciones"), exist_ok=True)
    for n, fondo in FONDOS.items():
        svg = escena(fondo, *globals()[f"e{n}"](fondo))
        open(os.path.join(AQUI, "ilustraciones", f"{n:02d}.svg"), "w", encoding="utf-8").write(svg)
    print(f"{len(FONDOS)} ilustraciones en {os.path.join(AQUI, 'ilustraciones')}")
