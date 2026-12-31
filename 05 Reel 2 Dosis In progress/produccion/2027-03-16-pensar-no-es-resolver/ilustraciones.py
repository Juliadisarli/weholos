"""Ilustraciones del Dosis 'Pensar no es resolver'. Genera ilustraciones/NN.svg.

Correr desde la raíz del repo:
  python "05 Reel 2 Dosis In progress/produccion/2027-03-16-pensar-no-es-resolver/ilustraciones.py"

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
    return [piso(f), monigote(f, 540, escala=1.2, cara="neutra"), aparece(enredo(f, 540, 320, 1.4), 1)]


def e2(f):
    return [aparece(rueda(f, 540, 500, 340), 5), monigote(f, 540, y=800, escala=0.9, cara="neutra")]


def e3(f):
    return [piso(f), monigote(f, 540, cara="neutra"), aparece(globo(f, 250, 320, 0.8), 1), aparece(globo(f, 830, 320, 0.8), 3),
            aparece(flecha(f, 400, 200, 690, 200, ACENTO) + flecha(f, 690, 460, 400, 460, ACENTO), 4, "fade")]


def e4(f):
    return [piso(f), monigote(f, 430, pose="sentado", cara="triste"), aparece(pregunta(f, 730, 420, 2.0), 3)]


def e5(f):
    return [piso(f), monigote(f, 540, escala=1.2, pose="cabizbajo", cara="triste"), aparece(pregunta(f, 260, 450, 1.3), 1),
            aparece(pregunta(f, 540, 210, 1.5), 2), aparece(pregunta(f, 820, 450, 1.3), 3)]


def e6(f):
    luna = f'<path d="M140,150 a75,75 0 1,0 66,112 a60,60 0 1,1 -66,-112 Z" fill="{acento(f)}" stroke="{tinta(f)}" stroke-width="5"/>'
    return [piso(f), aparece(luna, 0), aparece(rueda(f, 570, 560, 280, girando=True), 4)]


def e7(f):
    return [piso(f), despertador(f, 270, 500, 1.1, sonando=True), aparece(bateria(f, 770, 590, 1.3, 0.25), 3)]


def e8(f):
    return [rueda(f, 540, 500, 340, girando=True), monigote(f, 540, y=805, escala=0.95, pose="empujando", cara="esfuerzo")]


def e9(f):
    return [piso(f), rueda(f, 540, 540, 300), aparece(cruz(f, 540, 540, 230, tinta(f)), 2)]


def e10(f):
    return [piso(f), rueda(f, 760, 630, 210), aparece(monigote(f, 260, cara="neutra"), 0)]


def e11(f):
    return [piso(f), monigote(f, 190, cara="neutra"), aparece(planta(f, 410, escala=0.6), 2), aparece(reloj(f, 420, 260, 90, 20), 3),
            aparece(vaso(f, 620, escala=0.6, nivel=0.5), 4), aparece(libro(f, 720, 420, 0.45), 5), aparece(sobre(f, 870, 780, 0.9), 7)]


def e12(f):
    return [piso(f), monigote(f, 300, pose="saca", cara="feliz"), aparece(huella(f, 500, 845, 1.3, 90), 3),
            aparece(enredo(f, 770, 330, 0.9), 6, "sube")]


def e13(f):
    return [piso(f), rueda(f, 850, 720, 120), aparece(puerta(f, 250, estado="abierta"), 4),
            monigote(f, 530, pose="celebrando", cara="feliz")]


def e14(f):
    return [piso(f), monigote(f, 260, pose="saca", cara="feliz"), aparece(sobre(f, 540, 560, 1.1), 5, "sube"),
            monigote(f, 820, pose="cabizbajo", cara="neutra", mira=-1), enredo(f, 820, 340, 0.6)]


def e15(f):
    return [piso(f), monigote(f, 250, cara="feliz"), aparece(globo(f, 640, 330, 1.2), 2)]


def e16(f):
    return [piso(f), rueda(f, 420, 560, 280), aparece(pregunta(f, 860, 430, 2.0), 4)]


if __name__ == "__main__":
    os.makedirs(os.path.join(AQUI, "ilustraciones"), exist_ok=True)
    for n, fondo in FONDOS.items():
        svg = escena(fondo, *globals()[f"e{n}"](fondo))
        open(os.path.join(AQUI, "ilustraciones", f"{n:02d}.svg"), "w", encoding="utf-8").write(svg)
    print(f"{len(FONDOS)} ilustraciones en {os.path.join(AQUI, 'ilustraciones')}")
