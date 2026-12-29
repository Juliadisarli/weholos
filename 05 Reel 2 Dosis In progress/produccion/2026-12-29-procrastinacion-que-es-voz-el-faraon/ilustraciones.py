"""Ilustraciones del Dosis 'Dejarlo para mañana no es pereza'. Genera ilustraciones/NN.svg.

Correr desde la raíz del repo:
  python "05 Reel 2 Dosis In progress/produccion/2026-12-29-procrastinacion-que-es/ilustraciones.py"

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
    return [piso(f), calendario(f, 120, 250), monigote(f, 400, pose="sentado", cara="neutra"),
            aparece(caja(f, 720), 2)]


def e6(f):
    return [piso(f), aparece(caja(f, 540, w=420, h=320, etiqueta="eso que postergas", tam_etiqueta=62), 4),
            aparece(enfasis(540, 560, 250, [-135, -112, -90, -68, -45], 44), 6, "fade")]


def e7(f):
    return [piso(f), monigote(f, 300, pose="levantando", cara="esfuerzo"), gotas(f, 220, 470),
            caja(f, 520, w=300, h=230), aparece(calendario(f, 720, 220, "MAÑANA", 230, 190, tam=40), 2),
            aparece(caja(f, 840, w=130, h=100), 3)]


def e8(f):
    return [piso(f), monigote(f, 260, pose="empujando", cara="esfuerzo"), caja(f, 480, w=280, h=220),
            calendario(f, 720, 220, "MAÑANA", 230, 190, tam=40),
            aparece(flecha(f, 640, 620, 860, 520, acento(f)), 2)]


def e9(f):
    return [aparece(calendario(f, 120, 180, "MAÑANA", 230, 190, tam=40), 0, "fade"),
            aparece(pregunta(f, 560, 560, 2.4), 1),
            aparece(enfasis(560, 540, 190, [-160, -135, -45, -20], 40, TINTA), 2, "fade")]


def e10(f):
    return [piso(f), monigote(f, 280, pose="cabizbajo", cara="triste"), caja(f, 640, w=320, h=240),
            aparece(caja(f, 640, y=PISO - 240, w=230, h=160, color=TINTA, etiqueta="culpa", tam_etiqueta=56), 7, "sube"),
            aparece(enfasis(640, 550, 165, [-200, -180, 0, 20], 30, TINTA), 8, "fade")]


def e11(f):
    return [aparece(circulo_numero(f, 330, 500, 1, escala=2.6), 0), aparece(circulo_numero(f, 750, 500, 2, escala=2.6), 4)]


def e12(f):
    return [piso(f), circulo_numero(f, 140, 140, 1), monigote(f, 420, pose="mirando_celular", cara="feliz"),
            aparece(celular(f, 545, 640), 1), caja(f, 860, w=200, h=150)]


def e13(f):
    return [piso(f), circulo_numero(f, 140, 140, 2), aparece(montana(f, 680, w=620, h=600), 2, "sube"),
            caja(f, 680, w=200, h=150), monigote(f, 280, escala=0.6, pose="parado", cara="triste")]


def e15(f):
    return [piso(f), caja(f, 540, w=420, h=320),
            aparece(chispas(f, [(260, 420), (820, 380), (300, 700), (800, 690)], tam=1.3), 6)]


def e16(f):
    return [piso(f), aparece(caja(f, 540, w=420, h=320, abierta=True), 0),
            aparece(enfasis(540, 535, 60, [-145, -118, -90, -62, -35], 130, ACENTO, 10), 1, "fade"),
            aparece(monigote(f, 880, escala=0.8, pose="celebrando", cara="feliz"), 1)]


def e17(f):
    return [aparece(reloj(f, 540, 500, 230, 5), 2), aparece(enfasis(540, 500, 255, [-60, -40, -20], 46), 4, "fade")]


def e18(f):
    return [piso(f), calendario(f, 90, 120, "HOY", 220, 180, tam=56), reloj(f, 880, 260, 110, 2),
            monigote(f, 360, pose="saca", cara="feliz"), caja(f, 650, w=300, h=230, abierta=True),
            aparece(f'<circle cx="450" cy="560" r="34" fill="{acento(f)}" stroke="{tinta(f)}"/>', 4, "sube"),
            aparece(reloj(f, 880, 260, 110, 5), 6, "fade")]


def e19(f):
    return [piso(f), caja(f, 640, w=300, h=230, abierta=True), monigote(f, 320, pose="celebrando", cara="feliz"),
            aparece(chispas(f, [(520, 380), (800, 420), (180, 330)]), 3)]


def e20(f):
    return [piso(f), caja(f, 540, w=320, h=240), aparece(pregunta(f, 560, 420, 1.6), 1),
            aparece(enfasis(560, 420, 120, [-165, -140, -40, -15], 32, TINTA), 2, "fade")]


def e22(f):
    return [piso(f), monigote(f, 280, pose="parado", cara="feliz"), aparece(globo(f, 560, 380), 2),
            caja(f, 800, w=220, h=170)]


if __name__ == "__main__":
    os.makedirs(os.path.join(AQUI, "ilustraciones"), exist_ok=True)
    for n, fondo in FONDOS.items():
        svg = escena(fondo, *globals()[f"e{n}"](fondo))
        open(os.path.join(AQUI, "ilustraciones", f"{n:02d}.svg"), "w", encoding="utf-8").write(svg)
    print(f"{len(FONDOS)} ilustraciones en {os.path.join(AQUI, 'ilustraciones')}")
