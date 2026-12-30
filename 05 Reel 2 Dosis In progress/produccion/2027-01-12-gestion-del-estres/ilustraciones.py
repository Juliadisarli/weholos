"""Ilustraciones del Dosis 'No tienes que poder con todo'. Genera ilustraciones/NN.svg.

Correr desde la raíz del repo:
  python "05 Reel 2 Dosis In progress/produccion/2027-01-12-gestion-del-estres/ilustraciones.py"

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


def gota(f, x, y, escala=2.2):
    return grupo(f'<path d="M0,-16 Q12,4 0,12 Q-12,4 0,-16 Z" fill="{acento(f)}" stroke="{tinta(f)}" stroke-width="3"/>', x, y, escala)


def hoja(f, x=420):
    renglones = "".join(aparece(circulo_numero(f, x + 60, 400 + i * 130, i + 1, escala=0.7)
                                + linea(f, x + 120, 400 + i * 130, x + 330, 400 + i * 130), 2 + i) for i in range(3))
    return f'<rect x="{x}" y="300" width="380" height="480" rx="18" fill="#FFFFFF" stroke="{tinta(f)}"/>' + renglones


def e1(f):
    return [piso(f), monigote(f, 420, pose="levantando", cara="esfuerzo"), gotas(f, 330, 470), aparece(caja(f, 650, w=250, h=160), 2),
            aparece(caja(f, 650, y=PISO - 160, w=210, h=140), 4, "sube"), aparece(caja(f, 650, y=PISO - 300, w=160, h=110), 5, "sube")]


def e2(f):
    return [piso(f), aparece(vaso(f, 540, escala=1.5, nivel=0.15), 5),
            aparece(enfasis(540, 500, 90, [-145, -118, -90, -62, -35], 50), 5, "fade")]


def e3(f):
    return [piso(f), vaso(f, 540, escala=1.5, nivel=0.3), aparece(gota(f, 540, 330), 4, "sube")]


def e4(f):
    return [piso(f), aparece(celular(f, 210, 560), 0), aparece(papeles(f, 380, pilas=1, alto=8), 1, "sube"),
            vaso(f, 720, escala=1.3, nivel=0.7), aparece(gota(f, 720, 390), 2, "sube")]


def e5(f):
    return [piso(f), vaso(f, 540, escala=1.5, nivel=0.96), aparece(gota(f, 540, 330), 4, "sube"),
            aparece(vaso(f, 540, escala=1.5, nivel=1.2), 7, "fade")]


def e6(f):
    return [aparece(circulo_numero(f, 330, 500, 1, escala=2.6), 5), aparece(circulo_numero(f, 750, 500, 2, escala=2.6), 5)]


def e7(f):
    aire = "".join(f'<path d="M520,{y} q50,-28 100,0 q50,28 100,0" stroke="{acento(f)}" stroke-width="9"/>' for y in (520, 590, 660))
    return [piso(f), circulo_numero(f, 140, 140, 1), monigote(f, 380, pose="parado", cara="feliz"), aparece(aire, 1, "fade")]


def e8(f):
    return [piso(f), circulo_numero(f, 140, 140, 2), monigote(f, 260, pose="saca", cara="neutra"), hoja(f, 480)]


def e9(f):
    return [aparece(reloj(f, 540, 500, 230, 2), 8), aparece(chispas(f, [(230, 300), (860, 320), (250, 720), (840, 700)], tam=1.3), 5)]


def e10(f):
    return [piso(f), calendario(f, 100, 150, "HOY", 220, 180, tam=56), monigote(f, 360, pose="parado", cara="feliz"),
            aparece(reloj(f, 750, 500, 170, 1), 4)]


def e11(f):
    return [piso(f), monigote(f, 300, pose="mirando_celular", cara="feliz"), aparece(monigote(f, 790, pose="parado", cara="feliz", mira=-1), 3),
            aparece(globo(f, 560, 330, escala=0.8), 4)]


def e12(f):
    return [piso(f), monigote(f, 430, pose="cabizbajo", cara="triste"),
            aparece(monigote(f, 640, pose="parado", cara="feliz", mira=-1), 6),
            aparece(chispas(f, [(780, 420)], tam=1.3), 8)]


def e13(f):
    return [piso(f), monigote(f, 280, pose="parado", cara="feliz"), aparece(globo(f, 560, 380), 2), vaso(f, 810, escala=0.8, nivel=0.5)]


def e14(f):
    return [piso(f), vaso(f, 540, escala=1.3, nivel=0.7), aparece(pregunta(f, 560, 360, 1.6), 1),
            aparece(enfasis(560, 360, 120, [-165, -140, -40, -15], 32, TINTA), 2, "fade")]


if __name__ == "__main__":
    os.makedirs(os.path.join(AQUI, "ilustraciones"), exist_ok=True)
    for n, fondo in FONDOS.items():
        svg = escena(fondo, *globals()[f"e{n}"](fondo))
        open(os.path.join(AQUI, "ilustraciones", f"{n:02d}.svg"), "w", encoding="utf-8").write(svg)
    print(f"{len(FONDOS)} ilustraciones en {os.path.join(AQUI, 'ilustraciones')}")
