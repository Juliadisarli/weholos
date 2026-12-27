"""Ilustraciones del Dosis 'Quererte no es ser egoísta'. Genera ilustraciones/NN.svg.

Correr desde la raíz del repo:
  python "05 Reel 2 Dosis In progress/produccion/2027-01-05-amor-propio/ilustraciones.py"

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
    return [piso(f), monigote(f, 380, pose="parado", cara="feliz"), aparece(planta(f, 660), 1)]


def e2(f):
    return [piso(f), aparece(planta(f, 540, escala=1.4), 6), aparece(enfasis(540, 560, 190, [-150, -120, -90, -60, -30], 44), 6, "fade")]


def e3(f):
    return [piso(f), aparece(calendario(f, 120, 200, "MAÑANA", 230, 190, tam=40), 4), aparece(planta(f, 640, escala=1.3, estado="marchita"), 7, "fade")]


def e4(f):
    return [piso(f), monigote(f, 360, pose="levantando", cara="esfuerzo"), gotas(f, 270, 470), aparece(caja(f, 580, w=230, h=150), 2),
            aparece(caja(f, 580, y=PISO - 150, w=190, h=130), 4, "sube"), planta(f, 870, escala=0.7, estado="marchita")]


def e5(f):
    return [aparece(circulo_numero(f, 330, 500, 1, escala=2.6), 4), aparece(circulo_numero(f, 750, 500, 2, escala=2.6), 4)]


def e6(f):
    return [piso(f), circulo_numero(f, 140, 140, 1), monigote(f, 390, pose="parado", cara="feliz"),
            aparece(monigote(f, 690, pose="parado", cara="feliz", mira=-1), 7),
            aparece(chispas(f, [(540, 420)], tam=1.3), 7)]


def e7(f):
    return [piso(f), circulo_numero(f, 140, 140, 2), monigote(f, 340, pose="saca", cara="neutra"),
            aparece(f'<rect x="560" y="500" width="300" height="190" rx="12" fill="{acento(f)}" stroke="{tinta(f)}"/>'
                    + linea(f, 710, 690, 710, PISO) + texto_mano(f, 710, 640, "NO", 140, "#FFFFFF"), 5)]


def e8(f):
    return [piso(f), planta(f, 540, escala=1.3), aparece(chispas(f, [(300, 420), (800, 400), (260, 680), (830, 660)], tam=1.3), 6)]


def regadera(f, x, y):
    t, c = tinta(f), acento(f)
    cuerpo = (f'<path d="M-80,-60 L90,-60 L90,80 L-80,80 Z" fill="{c}" stroke="{t}"/>'
              f'<path d="M90,-35 q85,5 60,65 q-15,30 -60,25" stroke="{t}" stroke-width="12"/>'  # asa
              f'<path d="M-55,-60 q50,-70 110,0" stroke="{t}" stroke-width="12"/>'
              f'<path d="M-80,45 L-180,-35 L-165,-55 L-80,5 Z" fill="{c}" stroke="{t}"/>'  # pico
              f'<path d="M-200,-22 L-150,-78" stroke="{t}" stroke-width="16"/>')
    return grupo(cuerpo, x, y, rot=-28)


def e9(f):
    return [piso(f), planta(f, 420, escala=1.2), aparece(regadera(f, 720, 390), 1),
            aparece(gotas(f, 500, 450, acento(f)), 4, "sube")]


def e10(f):
    hoja = f'<rect x="420" y="300" width="380" height="480" rx="18" fill="#FFFFFF" stroke="{tinta(f)}"/>'
    renglones = "".join(aparece(circulo_numero(f, 480, 400 + i * 130, i + 1, escala=0.7) + linea(f, 540, 400 + i * 130, 750, 400 + i * 130), 5 + i)
                        for i in range(3))
    return [calendario(f, 100, 150, "HOY", 220, 180, tam=56), hoja, renglones, piso(f), monigote(f, 240, pose="saca", cara="feliz")]


def e11(f):
    return [piso(f), planta(f, 540, escala=1.3),
            aparece(gotas(f, 420, 340, acento(f)), 1, "sube"), aparece(gotas(f, 540, 300, acento(f)), 3, "sube"),
            aparece(gotas(f, 650, 350, acento(f)), 5, "sube")]


def e12(f):
    return [piso(f), aparece(planta(f, 650, escala=1.2, estado="grande"), 4, "sube"),
            aparece(monigote(f, 300, pose="celebrando", cara="feliz"), 6)]


def e13(f):
    return [piso(f), planta(f, 540, escala=1.2), aparece(pregunta(f, 560, 360, 1.6), 1),
            aparece(enfasis(560, 360, 120, [-165, -140, -40, -15], 32, TINTA), 2, "fade")]


def e14(f):
    return [piso(f), monigote(f, 360, pose="cabizbajo", cara="triste"),
            aparece(planta(f, 700, escala=1.1, estado="marchita"), 3, "fade")]


def e16(f):
    return [piso(f), monigote(f, 280, pose="parado", cara="feliz"), aparece(globo(f, 560, 380), 2),
            planta(f, 800, escala=0.9)]


if __name__ == "__main__":
    os.makedirs(os.path.join(AQUI, "ilustraciones"), exist_ok=True)
    for n, fondo in FONDOS.items():
        svg = escena(fondo, *globals()[f"e{n}"](fondo))
        open(os.path.join(AQUI, "ilustraciones", f"{n:02d}.svg"), "w", encoding="utf-8").write(svg)
    print(f"{len(FONDOS)} ilustraciones en {os.path.join(AQUI, 'ilustraciones')}")
