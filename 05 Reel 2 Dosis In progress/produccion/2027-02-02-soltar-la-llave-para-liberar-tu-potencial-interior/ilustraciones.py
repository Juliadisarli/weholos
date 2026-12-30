"""Ilustraciones del Dosis 'Si todavía duele, te toca soltar'. Genera ilustraciones/NN.svg.

Correr desde la raíz del repo:
  python "05 Reel 2 Dosis In progress/produccion/2027-02-02-soltar-la-llave-para-liberar-tu-potencial-interior/ilustraciones.py"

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
    return [piso(f), monigote(f, 290, pose="cabizbajo", cara="triste"), libro(f, 690, 720, 0.85, marca="borron"),
            aparece(flecha(f, 640, 230, 370, 420, ACENTO), 5)]


def e2(f):
    return [aparece(libro(f, 540, 520, 1.5), 5), aparece(enfasis(540, 520, 450, [-140, -115, -90, -65, -40], 45), 5, "fade")]


def e3(f):
    return [libro(f, 540, 550, 1.75), aparece(monigote(f, 690, 700, 0.6, cara="triste"), 1),
            aparece(monigote(f, 880, 700, 0.6, cara="neutra", mira=1), 4)]


def e4(f):
    return [piso(f), monigote(f, 270, cara="triste"), aparece(libro(f, 710, 560, 1.1, marca="borron"), 3)]


def e5(f):
    return [piso(f), monigote(f, 250, pose="saca", cara="neutra"), libro(f, 700, 620, 1.1, marca="borron", pasando=True),
            aparece(flecha(f, 330, 420, 560, 370, ACENTO), 4)]


def globo_texto(f, x, y, txt, escala=1.0, pesado=True):
    t = tinta(f)
    forma = (f'<path d="M-200,-95 L200,-95 Q225,-95 225,-70 L225,55 Q225,80 200,80 L-60,80 L-130,135 L-120,80 L-200,80 '
             f'Q-225,80 -225,55 L-225,-70 Q-225,-95 -200,-95 Z" fill="{relleno(f)}" stroke="{t}" stroke-width="{14 if pesado else 6}"/>')
    return grupo(forma + texto_mano(f, 0, 15, txt, 82, ACENTO), x, y, escala)


def e6(f):
    return [piso(f), monigote(f, 470, pose="cabizbajo", cara="triste"), aparece(globo_texto(f, 660, 290, "no puedo"), 5)]


def e7(f):
    pausa = "".join(f'<rect x="{x}" y="240" width="60" height="180" rx="14" fill="{acento(f)}" stroke="{tinta(f)}"/>' for x in (480, 580))
    return [piso(f), monigote(f, 260, pose="sentado", cara="neutra"), reloj(f, 850, 560, 150, 20), aparece(pausa, 7)]


def e8(f):
    return [piso(f), monigote(f, 270, pose="saca", cara="triste"), libro(f, 620, 640, 1.0, marca="borron"),
            aparece(enfasis(380, 690, 40, [-140, -100, -60], 34), 2)]


def e9(f):
    return [piso(f), monigote(f, 540, escala=1.3, cara="neutra"), aparece(enfasis(540, 450, 100, [-150, -120, -90, -60, -30], 45), 4)]


def e10(f):
    return [libro(f, 640, 520, 1.3),
            aparece(libro(f, 640, 520, 1.3, marca="brote"), 3, "fade"), piso(f), monigote(f, 150, escala=0.85, cara="feliz")]


def e11(f):
    return [piso(f), monigote(f, 220, pose="saca", cara="feliz"), libro(f, 690, 610, 1.15, marca="sol"),
            aparece(flecha(f, 830, 300, 520, 300, ACENTO), 6)]


def e12(f):
    return [piso(f), monigote(f, 260, pose="saca", cara="feliz"), aparece(sobre(f, 540, 560, 1.1), 4, "sube"),
            monigote(f, 820, cara="feliz", mira=-1)]


def e13(f):
    return [piso(f), monigote(f, 250, cara="feliz"), aparece(globo(f, 560, 340), 2), libro(f, 780, 750, 0.6)]


def e14(f):
    return [libro(f, 500, 580, 1.55, pasando=True), aparece(pregunta(f, 870, 240, 1.7), 1)]


if __name__ == "__main__":
    os.makedirs(os.path.join(AQUI, "ilustraciones"), exist_ok=True)
    for n, fondo in FONDOS.items():
        svg = escena(fondo, *globals()[f"e{n}"](fondo))
        open(os.path.join(AQUI, "ilustraciones", f"{n:02d}.svg"), "w", encoding="utf-8").write(svg)
    print(f"{len(FONDOS)} ilustraciones en {os.path.join(AQUI, 'ilustraciones')}")
