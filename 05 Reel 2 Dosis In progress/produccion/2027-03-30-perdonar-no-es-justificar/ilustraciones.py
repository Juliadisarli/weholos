"""Ilustraciones del Dosis 'Perdonar no es justificar'. Genera ilustraciones/NN.svg.

Correr desde la raíz del repo:
  python "05 Reel 2 Dosis In progress/produccion/2027-03-30-perdonar-no-es-justificar/ilustraciones.py"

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


def cargado(f, x, pose="cabizbajo", cara="triste", escala=1.1):
    """Monigote que lleva la mochila a la espalda."""
    return mochila(f, x - 95, 760, 0.85) + monigote(f, x, escala=escala, pose=pose, cara=cara)


def mesa(f, x, y=610):
    return linea(f, x - 200, y, x + 200, y, ancho=10) + linea(f, x - 165, y, x - 165, 880) + linea(f, x + 165, y, x + 165, 880)


def luna(f, x, y):
    return f'<path d="M{x},{y} a75,75 0 1,0 66,112 a60,60 0 1,1 -66,-112 Z" fill="{acento(f)}" stroke="{tinta(f)}" stroke-width="5"/>'


def e1(f):
    sello = f'<circle cx="720" cy="470" r="150" stroke="{acento(f)}" stroke-width="14"/>' + texto_mano(f, 720, 515, "OK", 150, ACENTO)
    return [piso(f), monigote(f, 280, cara="neutra"), sello, aparece(cruz(f, 720, 740, 90, tinta(f)), 3)]


def e2(f):
    return [piso(f), aparece(mochila(f, 640, 875, 1.7), 3), monigote(f, 260, cara="sorprendida")]


def e3(f):
    return [piso(f), monigote(f, 280, cara="triste"), aparece(monigote(f, 830, escala=0.75, cara="neutra"), 1),
            aparece(flecha(f, 660, 560, 930, 540), 4, "fade")]


def e4(f):
    return [piso(f), luna(f, 170, 160), monigote(f, 420, pose="sentado", cara="triste"),
            aparece(flecha(f, 590, 280, 870, 280, ACENTO) + flecha(f, 870, 500, 590, 500, ACENTO), 2, "fade"),
            aparece(enredo(f, 730, 390, 0.9), 3)]


def e5(f):
    return [piso(f), cargado(f, 560), aparece(papeles(f, 830, pilas=2, alto=9), 3), aparece(luna(f, 860, 180), 7)]


def e6(f):
    return [piso(f), cargado(f, 440, cara="neutra", pose="parado"), aparece(pregunta(f, 780, 420, 2.0), 2)]


def e7(f):
    return [piso(f), mochila(f, 400, 735, 1.15), aparece(monigote(f, 540, escala=1.15, pose="empujando", cara="esfuerzo"), 0)]


def e8(f):
    return [piso(f), calendario(f, 150, 330, "AYER", 260, 230, tam=60), puerta(f, 780, estado="abierta"),
            aparece(cruz(f, 280, 690, 90), 3), aparece(cruz(f, 780, 270, 90), 5)]


def e9(f):
    forma = (f'<rect x="330" y="200" width="580" height="220" rx="50" fill="{relleno(f)}" stroke="{tinta(f)}"/>'
             f'<path d="M420,420 L390,500 L500,420" stroke="{tinta(f)}"/>')
    return [piso(f), monigote(f, 260, cara="neutra"), forma, texto_mano(f, 620, 340, "estuvo bien", 100),
            aparece(cruz(f, 660, 630, 100), 3)]


def e10(f):
    return [piso(f), aparece(mochila(f, 750, 875, 1.0), 1, "sube"), monigote(f, 330, cara="feliz")]


def e11(f):
    return [piso(f), calendario(f, 110, 190, "HOY", 240, 200, tam=60), aparece(mano(f, 640, 500, 1.1, cerrada=True, arena=False), 1),
            aparece(piedra(f, 870, 470, 1.3), 1)]


def e12(f):
    return [piso(f), mesa(f, 640), monigote(f, 250, pose="saca", cara="neutra"), aparece(piedra(f, 640, 560, 1.2), 1, "sube")]


def e13(f):
    return [piso(f), mochila(f, 190, 875, 0.85), aparece(monigote(f, 620, escala=1.2, pose="celebrando", cara="feliz"), 4)]


def e14(f):
    return [piso(f), monigote(f, 260, pose="saca", cara="feliz"), aparece(sobre(f, 540, 560, 1.1), 6, "sube"),
            cargado(f, 860, escala=1.0)]


def e15(f):
    return [piso(f), monigote(f, 250, cara="feliz"), aparece(globo(f, 640, 330, 1.2), 2)]


def e16(f):
    return [piso(f), piedra(f, 420, 790, 2.2), aparece(pregunta(f, 780, 450, 2.0), 1)]


if __name__ == "__main__":
    os.makedirs(os.path.join(AQUI, "ilustraciones"), exist_ok=True)
    for n, fondo in FONDOS.items():
        svg = escena(fondo, *globals()[f"e{n}"](fondo))
        open(os.path.join(AQUI, "ilustraciones", f"{n:02d}.svg"), "w", encoding="utf-8").write(svg)
    print(f"{len(FONDOS)} ilustraciones en {os.path.join(AQUI, 'ilustraciones')}")
