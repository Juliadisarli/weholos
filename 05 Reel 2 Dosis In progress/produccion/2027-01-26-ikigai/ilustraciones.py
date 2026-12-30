"""Ilustraciones del Dosis '¿Para qué suena tu despertador?'. Genera ilustraciones/NN.svg.

Correr desde la raíz del repo:
  python "05 Reel 2 Dosis In progress/produccion/2027-01-26-ikigai/ilustraciones.py"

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


def cama(f, x=300):
    t = tinta(f)
    return (f'<path d="M{x},640 L{x},880 M{x},790 L{x+520},790 M{x+520},720 L{x+520},880" stroke="{t}" stroke-width="10"/>'
            f'<rect x="{x+20}" y="735" width="120" height="50" rx="22" fill="{relleno(f)}" stroke="{t}"/>')


def manta(f, x=300):
    return f'<path d="M{x+150},790 q60,-95 200,-70 q110,14 170,70 Z" fill="{relleno(f)}" stroke="{tinta(f)}"/>'


def acostado(f, x=300):
    t = tinta(f)
    return (f'<circle cx="{x+90}" cy="700" r="50" fill="{relleno(f)}" stroke="{t}"/>'
            f'<path d="M{x+70},695 q10,10 22,0 M{x+105},695 q10,10 22,0 M{x+88},722 l20,0" stroke="{t}" stroke-width="5"/>')


def luna(f, x, y):
    return f'<path d="M{x},{y} a70,70 0 1,0 60,105 a56,56 0 1,1 -60,-105 Z" fill="{acento(f)}" stroke="{tinta(f)}" stroke-width="5"/>'


def dialogo(f, x, y, txt="", escala=1.0):
    t = tinta(f)
    forma = f'<path d="M-160,-90 L160,-90 Q185,-90 185,-65 L185,45 Q185,70 160,70 L-40,70 L-100,125 L-95,70 L-160,70 Q-185,70 -185,45 L-185,-65 Q-185,-90 -160,-90 Z" fill="{relleno(f)}" stroke="{t}"/>'
    return grupo(forma + (texto_mano(f, 0, 12, txt, 66) if txt else ""), x, y, escala)


def e1(f):
    return [piso(f), cama(f), acostado(f), manta(f), aparece(despertador(f, 830, 420, 1.05, sonando=True), 5)]


def e2(f):
    return [despertador(f, 440, 520, 1.5), aparece(pregunta(f, 790, 450, 2.0), 6)]


def e3(f):
    return [piso(f), cama(f, 130), acostado(f, 130), aparece(manta(f, 130), 3, "sube"), despertador(f, 840, 620, 0.8),
            aparece(texto_mano(f, 840, 380, "5 min más", 80, ACENTO), 3)]


def e4(f):
    return [piso(f), cama(f, 260), monigote(f, 620, pose="cabizbajo", cara="neutra")]


def e5(f):
    return [piso(f), aparece(monigote(f, 220, pose="mirando_celular", cara="neutra"), 0),
            aparece(monigote(f, 540, pose="mirando_celular", cara="neutra"), 1),
            aparece(monigote(f, 830, pose="parado", cara="neutra") + papeles(f, 950, pilas=1, alto=7), 2)]


def e6(f):
    return [piso(f), luna(f, 180, 150), monigote(f, 320, cara="neutra"), aparece(monigote(f, 790, cara="feliz", mira=-1), 3),
            aparece(dialogo(f, 680, 330, "¿y tu día?"), 6)]


def e7(f):
    return [piso(f), monigote(f, 380, pose="cabizbajo", cara="triste"), aparece(dialogo(f, 660, 360, "...", 1.1), 3)]


def e8(f):
    return [piso(f), aparece(despertador(f, 760, 430, 0.9), 3), monigote(f, 330, cara="feliz"),
            aparece(chispas(f, [(620, 270), (920, 290)], tam=1.4), 5)]


def e9(f):
    t = tinta(f)
    mano = (f'<path d="M250,880 L400,730 M330,900 L470,780" stroke="{t}"/>'  # antebrazo
            f'<path d="M400,730 Q420,650 470,640 Q495,645 480,690 L520,690 L720,680 Q755,685 735,710 L640,725 '
            f'L745,730 Q772,745 745,760 L640,765 L720,775 Q740,795 710,802 L600,805 Q530,815 470,780 Z" fill="{relleno(f)}" stroke="{t}"/>')
    return [mano, aparece(chispas(f, [(610, 560)], tam=2.2), 5)]


def e10(f):
    return [piso(f), calendario(f, 110, 180, "HOY", 240, 200, tam=60), monigote(f, 390, cara="neutra"),
            aparece(reloj(f, 760, 500, 180, 45), 11)]


def e11(f):
    lienzo = (f'<rect x="640" y="330" width="240" height="220" fill="{relleno(f)}" stroke="{tinta(f)}"/>'
              f'<path d="M670,500 Q720,370 760,450 T850,380" stroke="{acento(f)}" stroke-width="16"/>'
              f'<path d="M660,550 L620,760 M860,550 L900,760" stroke="{tinta(f)}"/>')
    nube = (f'<path d="M250,330 C150,330 140,190 270,190 C270,90 440,70 500,140 C570,50 760,70 780,160 '
            f'C900,130 990,230 910,300 C960,390 830,420 790,380" stroke="{tinta(f)}" stroke-width="5"/>'
            f'<circle cx="280" cy="380" r="20" stroke="{tinta(f)}" stroke-width="5"/>'
            f'<circle cx="335" cy="440" r="12" stroke="{tinta(f)}" stroke-width="5"/>')
    return [piso(f), aparece(nube, 0, "fade"), monigote(f, 420, pose="saca", cara="feliz"), aparece(lienzo, 2)]


def e12(f):
    lazo = f'<path d="M540,300 q-90,-90 -110,-20 q10,50 110,20 q100,30 110,-20 q-20,-70 -110,20 Z" fill="{acento(f)}" stroke="{tinta(f)}" stroke-width="5"/>'
    return [aparece(reloj(f, 540, 550, 230, 15), 1), aparece(lazo, 2)]


def e13(f):
    return [piso(f), aparece(enfasis(540, 550, 90, [-150, -120, -60, -30], 40), 3, "fade"), monigote(f, 540, escala=1.25, cara="feliz")]


def e14(f):
    return [piso(f), monigote(f, 340, pose="celebrando", cara="feliz"), aparece(despertador(f, 770, 450, 1.0, sonando=True), 2)]


def e15(f):
    return [piso(f), monigote(f, 260, pose="saca", cara="feliz"), aparece(sobre(f, 540, 560, 1.1), 7, "sube"),
            monigote(f, 820, cara="feliz", mira=-1)]


def e16(f):
    return [piso(f), monigote(f, 260, cara="feliz"), aparece(globo(f, 560, 370), 2), despertador(f, 850, 740, 0.7)]


def e17(f):
    return [despertador(f, 470, 540, 1.6, sonando=True), aparece(pregunta(f, 830, 430, 1.8), 2)]


if __name__ == "__main__":
    os.makedirs(os.path.join(AQUI, "ilustraciones"), exist_ok=True)
    for n, fondo in FONDOS.items():
        svg = escena(fondo, *globals()[f"e{n}"](fondo))
        open(os.path.join(AQUI, "ilustraciones", f"{n:02d}.svg"), "w", encoding="utf-8").write(svg)
    print(f"{len(FONDOS)} ilustraciones en {os.path.join(AQUI, 'ilustraciones')}")
