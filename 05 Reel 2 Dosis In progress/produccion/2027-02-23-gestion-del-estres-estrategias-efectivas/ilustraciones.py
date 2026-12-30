"""Ilustraciones del Dosis 'Cargas el celular y te olvidas de ti'. Genera ilustraciones/NN.svg.

Correr desde la raíz del repo:
  python "05 Reel 2 Dosis In progress/produccion/2027-02-23-gestion-del-estres-estrategias-efectivas/ilustraciones.py"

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


def cable(f, x1, y1, x2, y2):
    """Cable que termina en un enchufe."""
    t = tinta(f)
    return (f'<path d="M{x1},{y1} C{x1},{y1+110} {x2-110},{y2} {x2},{y2}" stroke="{t}" stroke-width="8"/>'
            f'<rect x="{x2}" y="{y2-30}" width="55" height="60" rx="10" fill="{acento(f)}" stroke="{t}"/>'
            f'<path d="M{x2+55},{y2-14} l26,0 M{x2+55},{y2+14} l26,0" stroke="{t}"/>')


def notas(f, puntos):
    c = acento(f)
    return "".join(grupo(f'<ellipse cx="0" cy="0" rx="24" ry="18" fill="{c}" stroke="none"/>'
                         f'<path d="M22,0 L22,-80 q30,10 34,40" stroke="{c}" stroke-width="10"/>', x, y) for x, y in puntos)


def e1(f):
    return [piso(f), monigote(f, 300, pose="cabizbajo", cara="triste"), aparece(celular(f, 660, 480), 2) + cable(f, 660, 545, 880, 720)]


def e2(f):
    return [aparece(bateria(f, 540, 500, 1.6, 1.0), 5)]


def e3(f):
    return [piso(f), calendario(f, 110, 190, "HOY", 240, 200, tam=60), monigote(f, 380, cara="neutra"),
            aparece(bateria(f, 750, 580, 1.2, 0.5), 5)]


def e4(f):
    return [piso(f), bateria(f, 540, 540, 1.3, 0.5), aparece(papeles(f, 110, pilas=2, alto=9), 0),
            aparece(reloj(f, 880, 300, 110, 40), 1), aparece(celular(f, 190, 300), 2)]


def e5(f):
    luna = f'<path d="M800,190 a80,80 0 1,0 70,120 a64,64 0 1,1 -70,-120 Z" fill="{acento(f)}" stroke="{tinta(f)}" stroke-width="5"/>'
    return [piso(f), monigote(f, 460, escala=1.2, pose="cabizbajo", cara="triste"), aparece(luna, 7)]


def e6(f):
    forma = (f'<path d="M-170,-80 L170,-80 Q195,-80 195,-55 L195,45 Q195,70 170,70 L-50,70 L-120,125 L-105,70 L-170,70 '
             f'Q-195,70 -195,45 L-195,-55 Q-195,-80 -170,-80 Z" fill="{relleno(f)}" stroke="{tinta(f)}"/>')
    return [piso(f), monigote(f, 300, cara="esfuerzo"), aparece(grupo(forma + texto_mano(f, 0, 20, "aguanto", 82, ACENTO), 520, 330), 2),
            bateria(f, 860, 660, 0.85, 0.25)]


def e7(f):
    return [piso(f), monigote(f, 280, pose="saca", cara="esfuerzo"), monigote(f, 780, cara="triste", mira=-1),
            aparece(texto_mano(f, 530, 500, "!!!", 190, ACENTO), 2)]


def e8(f):
    alerta = texto_mano(f, 850, 430, "!", 300, ACENTO)
    return [aparece(bateria(f, 500, 520, 1.6, 0.25), 3), aparece(alerta, 5)]


def e9(f):
    return [bateria(f, 420, 480, 1.3, 0.25), cable(f, 420, 755, 790, 820), aparece(reloj(f, 830, 330, 130, 25), 6)]


def e10(f):
    return [piso(f), calendario(f, 110, 190, "HOY", 240, 200, tam=60), monigote(f, 470, cara="feliz"),
            aparece(notas(f, [(720, 420), (870, 330)]), 3)]


def e11(f):
    return [piso(f), monigote(f, 400, pose="celebrando", cara="feliz"), notas(f, [(150, 350), (620, 260)]),
            aparece(bateria(f, 850, 600, 1.0, 0.75), 3)]


def e12(f):
    return [piso(f), bateria(f, 690, 480, 1.3, 1.0), cable(f, 690, 755, 920, 820), monigote(f, 260, cara="feliz"),
            aparece(chispas(f, [(500, 270), (900, 250)], tam=1.5), 5)]


def e13(f):
    return [piso(f), monigote(f, 260, pose="saca", cara="feliz"), aparece(sobre(f, 540, 560, 1.1), 4, "sube"),
            monigote(f, 820, pose="cabizbajo", cara="neutra", mira=-1)]


def e14(f):
    return [piso(f), monigote(f, 220, cara="feliz"), aparece(globo(f, 500, 330), 2), bateria(f, 830, 650, 0.9, 1.0)]


def e15(f):
    return [bateria(f, 440, 510, 1.6, 0.25), aparece(pregunta(f, 830, 400, 2.0), 3)]


if __name__ == "__main__":
    os.makedirs(os.path.join(AQUI, "ilustraciones"), exist_ok=True)
    for n, fondo in FONDOS.items():
        svg = escena(fondo, *globals()[f"e{n}"](fondo))
        open(os.path.join(AQUI, "ilustraciones", f"{n:02d}.svg"), "w", encoding="utf-8").write(svg)
    print(f"{len(FONDOS)} ilustraciones en {os.path.join(AQUI, 'ilustraciones')}")
