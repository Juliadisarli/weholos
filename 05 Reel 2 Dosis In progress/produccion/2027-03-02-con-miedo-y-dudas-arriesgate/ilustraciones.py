"""Ilustraciones del Dosis 'Con miedo y dudas, pero arriésgate'. Genera ilustraciones/NN.svg.

Correr desde la raíz del repo:
  python "05 Reel 2 Dosis In progress/produccion/2027-03-02-con-miedo-y-dudas-arriesgate/ilustraciones.py"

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
    return [piso(f), pasto(f, 520, 960, alto=170), monigote(f, 300, pose="saca", cara="sorprendida"),
            aparece(pregunta(f, 180, 330, 1.2), 1), aparece(pregunta(f, 450, 290, 1.5), 3)]


def e2(f):
    return [piso(f), monigote(f, 150, escala=0.75, cara="neutra"), aparece(pasto(f, 300, 960, alto=200), 2),
            pasto(f, 340, 940, y=760, alto=90, paso=70), pasto(f, 380, 900, y=660, alto=60, paso=80)]


def e3(f):
    return [piso(f), pasto(f, 620, 960, alto=170), monigote(f, 330, pose="sentado", cara="neutra"),
            aparece(flecha(f, 330, 450, 180, 420), 1), aparece(flecha(f, 420, 450, 580, 420), 1)]


def e4(f):
    return [piso(f), monigote(f, 540, pose="sentado", cara="triste"), aparece(pregunta(f, 270, 520, 1.3), 1),
            aparece(pregunta(f, 540, 310, 1.8), 2), aparece(pregunta(f, 830, 500, 1.3), 3)]


def e5(f):
    hojas = lambda x, y, r: grupo(f'<rect x="-55" y="-50" width="110" height="100" rx="8" fill="#FFFFFF" stroke="{tinta(f)}"/>'
                                  f'<rect x="-55" y="-50" width="110" height="26" rx="8" fill="{acento(f)}" stroke="{tinta(f)}"/>', x, y, 1, r)
    return [piso(f), monigote(f, 260, cara="neutra"), calendario(f, 480, 420, "", 240, 220),
            aparece(hojas(800, 370, 18), 2), aparece(hojas(900, 230, -24), 3), aparece(hojas(680, 190, 30), 4)]


def e6(f):
    pasos = "".join(huella(f, x, y, 0.7, 90) for x, y in [(470, 850), (545, 815), (620, 850), (695, 815)])
    return [piso(f), monigote(f, 220, cara="neutra"), aparece(monigote(f, 860, escala=0.75, cara="feliz"), 2),
            aparece(pasos, 3, "fade")]


def e7(f):
    return [piso(f), monigote(f, 540, escala=1.2, pose="cabizbajo", cara="triste"), aparece(pregunta(f, 830, 420, 1.6), 5)]


def e8(f):
    return [piso(f), pasto(f, 420, 760, alto=150), monigote(f, 220, pose="cabizbajo", cara="triste", mira=-1),
            aparece(bandera(f, 830, escala=1.1), 3)]


def e9(f):
    return [piso(f), pasto(f, 440, 740, alto=170), monigote(f, 260, escala=1.15, cara="neutra"),
            bandera(f, 830, escala=1.1), aparece(flecha(f, 370, 540, 760, 480, ACENTO), 4, "fade")]


def e10(f):
    miedo = monigote(f, 290, escala=0.55, cara="sorprendida")
    return [piso(f), pasto(f, 720, 960, alto=150), monigote(f, 500, cara="neutra"), aparece(miedo, 6)]


def e11(f):
    marca = f'<ellipse cx="270" cy="334" rx="108" ry="56" stroke="{acento(f)}" stroke-width="10"/>'
    return [piso(f), calendario(f, 140, 190, "HOY", 260, 230, tam=64), aparece(marca, 2), monigote(f, 590, cara="feliz"),
            aparece(huella(f, 790, 845, 1.3, 90), 6)]


def e12(f):
    camino = "".join(huella(f, x, y, 0.95, 90) for x, y in [(350, 862), (440, 832), (530, 862), (620, 832), (710, 862)])
    return [piso(f), pasto(f, 120, 160, alto=130), aparece(camino, 1, "fade"), monigote(f, 260, pose="celebrando", cara="feliz"),
            bandera(f, 830, escala=1.1)]


def e13(f):
    return [piso(f), monigote(f, 260, pose="saca", cara="feliz"), aparece(sobre(f, 540, 560, 1.1), 5, "sube"),
            monigote(f, 820, pose="cabizbajo", cara="neutra", mira=-1)]


def e14(f):
    return [piso(f), monigote(f, 250, cara="feliz"), aparece(globo(f, 640, 330, 1.2), 2)]


def e15(f):
    puntos = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{acento(f)}" stroke="none"/>'
                     for x, y, r in [(180, 850, 22), (290, 815, 20), (395, 775, 18), (490, 730, 16), (570, 685, 14), (635, 640, 12)])
    return [piso(f), aparece(puntos, 0, "fade"), pasto(f, 620, 960, alto=190), aparece(pregunta(f, 730, 420, 2.0), 3)]


if __name__ == "__main__":
    os.makedirs(os.path.join(AQUI, "ilustraciones"), exist_ok=True)
    for n, fondo in FONDOS.items():
        svg = escena(fondo, *globals()[f"e{n}"](fondo))
        open(os.path.join(AQUI, "ilustraciones", f"{n:02d}.svg"), "w", encoding="utf-8").write(svg)
    print(f"{len(FONDOS)} ilustraciones en {os.path.join(AQUI, 'ilustraciones')}")
