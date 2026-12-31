"""Ilustraciones del Dosis 'No necesitas cambiar tu vida entera'. Genera ilustraciones/NN.svg.

Correr desde la raíz del repo:
  python "05 Reel 2 Dosis In progress/produccion/2027-03-23-pequenos-cambios/ilustraciones.py"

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


def pesa(f, x, y):
    return (linea(f, x - 70, y, x + 70, y, ancho=12) +
            "".join(f'<rect x="{x + d - 18}" y="{y - 45}" width="36" height="90" rx="10" fill="{acento(f)}" stroke="{tinta(f)}"/>' for d in (-75, 75)))


def plato(f, x, y):
    return f'<ellipse cx="{x}" cy="{y}" rx="90" ry="32" fill="{relleno(f)}" stroke="{tinta(f)}"/><ellipse cx="{x}" cy="{y - 6}" rx="48" ry="17" fill="{acento(f)}" stroke="none"/>'


def e1(f):
    monton = [montana(f, 720, w=480, h=460)]
    return [piso(f), *monton, monigote(f, 250, cara="neutra"), aparece(cruz(f, 720, 660, 170), 4)]


def e2(f):
    return [piso(f), escalera(f, 420), aparece(monigote(f, 480, y=790, escala=0.8, cara="feliz"), 5, "sube")]


def e3(f):
    return [piso(f), calendario(f, 150, 200, "LUNES", 280, 230, tam=54), monigote(f, 680, pose="celebrando", cara="feliz")]


def e4(f):
    return [piso(f), monigote(f, 540, pose="cabizbajo", cara="esfuerzo"), aparece(pesa(f, 230, 330), 0),
            aparece(plato(f, 540, 250), 1), aparece(libro(f, 850, 340, 0.45), 2)]


def e5(f):
    return [piso(f), monigote(f, 170, escala=0.8, cara="sorprendida"), aparece(escalera(f, 320, escalones=12, ancho=52, alto=54), 3, "sube"),
            aparece(bandera(f, 915, y=232, escala=0.55), 7)]


def e6(f):
    return [piso(f), calendario(f, 110, 190, "DÍA 3", 260, 220, tam=58), monigote(f, 470, pose="sentado", cara="triste"),
            aparece(bateria(f, 820, 640, 1.0, 0.25), 6)]


def e7(f):
    return [piso(f), monigote(f, 540, escala=1.3, pose="cabizbajo", cara="triste")]


def e8(f):
    return [piso(f), escalera(f, 260, escalones=8, ancho=75, alto=90), aparece(cruz(f, 560, 520, 240, tinta(f)), 4)]


def e9(f):
    mas = "".join(texto_mano(f, 300 + i * 200 + 100, 880 - (i + 1) * 150 - 25, "+1", 96) for i in range(3))
    return [piso(f), escalera(f, 300, escalones=3, ancho=200, alto=150), aparece(mas, 4)]


def e10(f):
    return [piso(f), calendario(f, 120, 200, "HOY", 260, 220, tam=62), monigote(f, 500, cara="feliz"),
            aparece(reloj(f, 830, 340, 130, 1), 6)]


def e11(f):
    return [piso(f), aparece(libro(f, 320, 480, 0.8), 1), aparece(vaso(f, 790, escala=1.1, nivel=0.7), 5)]


def e12(f):
    huellas = huella(f, 640, 845, 1.3, 90), huella(f, 820, 845, 1.3, 90)
    return [piso(f), calendario(f, 110, 190, "MAÑANA", 300, 230, tam=50), monigote(f, 390, cara="feliz"),
            aparece(huellas[0], 1), aparece(huellas[1], 3)]


def e13(f):
    return [piso(f), escalera(f, 190, escalones=5, ancho=130, alto=90), bandera(f, 790, y=430, escala=0.8),
            aparece(monigote(f, 650, y=430, escala=0.8, pose="celebrando", cara="feliz"), 3)]


def e14(f):
    return [piso(f), monigote(f, 260, pose="saca", cara="feliz"), aparece(sobre(f, 540, 560, 1.1), 7, "sube"),
            monigote(f, 820, pose="cabizbajo", cara="neutra", mira=-1)]


def e15(f):
    return [piso(f), monigote(f, 250, cara="feliz"), aparece(globo(f, 640, 330, 1.2), 2)]


def e16(f):
    return [piso(f), escalera(f, 360, escalones=1, ancho=300, alto=130), monigote(f, 200, cara="feliz"),
            aparece(pregunta(f, 800, 480, 2.0), 4)]


if __name__ == "__main__":
    os.makedirs(os.path.join(AQUI, "ilustraciones"), exist_ok=True)
    for n, fondo in FONDOS.items():
        svg = escena(fondo, *globals()[f"e{n}"](fondo))
        open(os.path.join(AQUI, "ilustraciones", f"{n:02d}.svg"), "w", encoding="utf-8").write(svg)
    print(f"{len(FONDOS)} ilustraciones en {os.path.join(AQUI, 'ilustraciones')}")
