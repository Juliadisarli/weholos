"""Librería de dibujo de Dosis: monigotes y objetos en SVG con trazo de apariencia hecha a mano.

Lienzo de ilustración: 1080 x 1000 px (la mitad superior del reel). El piso va en y=880.
Cada función devuelve un string SVG. `escena(...)` arma el archivo completo.

Animación: envolver cualquier elemento con `aparece(svg, palabra=N)` para que el editor
lo muestre cuando se dice la palabra N de la escena (0 = desde el principio).

Colores: usar siempre `tinta(fondo)` para el trazo y `acento(fondo)` para la metáfora,
así se respeta la rotación de marca.
"""
import math

W, H, PISO = 1080, 1000, 880

PALETA = {
    "blanco": "#FFFFFF", "negro": "#000000", "aguamarina": "#00FFC0", "violeta": "#3421FF",
    "marino": "#1D2C5C", "piel": "#FFFFFF", "gris": "#B8BCC8",
}
_TINTA = {"blanco": "#1D2C5C", "negro": "#FFFFFF", "aguamarina": "#1D2C5C", "violeta": "#FFFFFF"}
_ACENTO = {"blanco": "#3421FF", "negro": "#00FFC0", "aguamarina": "#3421FF", "violeta": "#00FFC0"}
_RELLENO = {"blanco": "#FFFFFF", "negro": "#000000", "aguamarina": "#00FFC0", "violeta": "#3421FF"}


def tinta(fondo):
    return _TINTA[fondo]


def acento(fondo):
    return _ACENTO[fondo]


def relleno(fondo):
    return _RELLENO[fondo]


def escena(fondo, *elementos):
    """Archivo SVG completo. El filtro 'mano' ondula los trazos; el editor cambia su semilla
    unas 8 veces por segundo para que el dibujo 'respire' como una animación a mano."""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<defs>
  <filter id="mano" x="-5%" y="-5%" width="110%" height="110%">
    <feTurbulence type="fractalNoise" baseFrequency="0.018" numOctaves="2" seed="1" result="r"/>
    <feDisplacementMap in="SourceGraphic" in2="r" scale="5"/>
  </filter>
</defs>
<g filter="url(#mano)" stroke-linecap="round" stroke-linejoin="round" fill="none" stroke-width="7">
{chr(10).join(elementos)}
</g>
</svg>"""


def aparece(svg, palabra=0, efecto="pop"):
    """efecto: pop (crece), fade (aparece), sube (entra desde abajo)."""
    return f'<g class="anim" data-palabra="{palabra}" data-efecto="{efecto}">{svg}</g>'


def grupo(svg, x=0, y=0, escala=1, rot=0):
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({escala})">{svg}</g>'


# ---------- básicos ----------

def piso(fondo, x1=90, x2=990, y=PISO):
    return f'<path d="M{x1},{y} Q{(x1+x2)/2},{y+4} {x2},{y-2}" stroke="{tinta(fondo)}"/>'


def linea(fondo, x1, y1, x2, y2, color=None, ancho=7):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color or tinta(fondo)}" stroke-width="{ancho}"/>'


def texto_mano(fondo, x, y, txt, tam=64, color=None, anclaje="middle", rot=0):
    return (f'<text x="{x}" y="{y}" font-family="Caveat" font-weight="700" font-size="{tam}" '
            f'fill="{color or tinta(fondo)}" stroke="none" text-anchor="{anclaje}" '
            f'transform="rotate({rot} {x} {y})">{txt}</text>')


def flecha(fondo, x1, y1, x2, y2, color=None):
    c = color or tinta(fondo)
    ang = math.atan2(y2 - y1, x2 - x1)
    a1 = (x2 - 30 * math.cos(ang - 0.5), y2 - 30 * math.sin(ang - 0.5))
    a2 = (x2 - 30 * math.cos(ang + 0.5), y2 - 30 * math.sin(ang + 0.5))
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2 - 25
    return (f'<path d="M{x1},{y1} Q{mx},{my} {x2},{y2}" stroke="{c}"/>'
            f'<path d="M{a1[0]:.0f},{a1[1]:.0f} L{x2},{y2} L{a2[0]:.0f},{a2[1]:.0f}" stroke="{c}"/>')


def pregunta(fondo, x, y, tam=1.0, color=None):
    c = color or acento(fondo)
    return grupo(f'<path d="M-35,-40 Q-35,-90 5,-90 Q45,-90 45,-50 Q45,-20 5,0 L5,35" stroke="{c}" stroke-width="12"/>'
                 f'<circle cx="5" cy="75" r="9" fill="{c}" stroke="none"/>', x, y, tam)


def chispas(fondo, puntos, color=None, tam=1.0):
    c = color or acento(fondo)
    out = []
    for (x, y) in puntos:
        out.append(grupo(f'<path d="M0,-28 Q3,-3 28,0 Q3,3 0,28 Q-3,3 -28,0 Q-3,-3 0,-28 Z" fill="{c}" stroke="none"/>', x, y, tam))
    return "".join(out)


def gotas(fondo, x, y, color=None):
    c = color or tinta(fondo)
    return "".join(grupo(f'<path d="M0,-16 Q12,4 0,12 Q-12,4 0,-16 Z" stroke="{c}" stroke-width="5"/>', x + dx, y + dy)
                   for dx, dy in [(0, 0), (34, 18), (-6, 44)])


def comillas(fondo, x, y, color=None, tam=1.0):
    c = color or acento(fondo)
    una = '<path d="M0,0 Q-30,0 -30,30 Q-30,55 -5,55 Q15,55 15,35 Q15,15 -10,15 Q-10,-5 10,-15" fill="{c}" stroke="{c}" stroke-width="4"/>'.format(c=c)
    return grupo(una, x, y, tam) + grupo(una, x + 70 * tam, y, tam)


def circulo_numero(fondo, x, y, n, color=None, escala=1.0):
    c = color or tinta(fondo)
    return grupo(f'<circle cx="0" cy="0" r="48" stroke="{c}"/>'
                 f'<text x="0" y="22" font-family="Poppins" font-weight="700" font-size="62" fill="{c}" '
                 f'stroke="none" text-anchor="middle">{n}</text>', x, y, escala)


def cruz(fondo, x, y, tam=120, color=None):
    c = color or acento(fondo)
    return (f'<path d="M{x-tam},{y-tam*0.8} L{x+tam},{y+tam*0.8}" stroke="{c}" stroke-width="14"/>'
            f'<path d="M{x+tam},{y-tam*0.8} L{x-tam},{y+tam*0.8}" stroke="{c}" stroke-width="14"/>')


# ---------- monigote ----------

def monigote(fondo, x, y=PISO, escala=1.0, pose="parado", cara="feliz", anteojos=False, mira=1, color_ropa=None):
    """Monigote de cabeza redonda. (x, y) = punto entre los pies.
    pose: parado, sentado, empujando, levantando, cabizbajo, celebrando, mirando_celular, saca
    cara: feliz, neutra, triste, sorprendida, esfuerzo
    mira: 1 hacia la derecha, -1 hacia la izquierda."""
    t = tinta(fondo)
    f = relleno(fondo)
    p = []
    cab_y = -330
    torso_top, cadera = -275, -150
    if pose == "sentado":
        cab_y, torso_top, cadera = -230, -175, -50
    if pose == "cabizbajo":
        cab_y = -305
    hx = 0
    if pose in ("empujando", "levantando"):
        hx = 28 * mira
    # piernas
    if pose == "sentado":
        p.append(f'<path d="M0,{cadera} L{70*mira},{cadera} L{80*mira},0" stroke="{t}"/>')
        p.append(f'<path d="M0,{cadera} L{55*mira},{cadera+8} L{50*mira},0" stroke="{t}"/>')
    elif pose == "empujando":
        p.append(f'<path d="M{hx*0.4},{cadera} L{-50*mira},-60 L{-75*mira},0" stroke="{t}"/>')
        p.append(f'<path d="M{hx*0.4},{cadera} L{20*mira},-70 L{30*mira},0" stroke="{t}"/>')
    else:
        p.append(f'<path d="M0,{cadera} L-38,0" stroke="{t}"/>')
        p.append(f'<path d="M0,{cadera} L38,0" stroke="{t}"/>')
    # torso
    if color_ropa:
        p.append(f'<path d="M{hx},{torso_top} L{-40},{cadera+10} L{40},{cadera+10} Z" fill="{color_ropa}" stroke="{t}"/>')
    else:
        p.append(f'<path d="M{hx},{torso_top} L0,{cadera}" stroke="{t}"/>')
    # brazos
    hom = torso_top + 30
    brazos = {
        "parado": [(-55, hom + 110), (55, hom + 110)],
        "sentado": [(-50, hom + 95), (60, hom + 90)],
        "empujando": [(105 * mira, hom + 10), (105 * mira, hom + 45)],
        "levantando": [(90 * mira, hom + 90), (60 * mira, hom + 100)],
        "cabizbajo": [(-35, hom + 120), (35, hom + 120)],
        "celebrando": [(-75, hom - 95), (75, hom - 95)],
        "mirando_celular": [(55 * mira, hom + 20), (-45 * mira, hom + 105)],
        "saca": [(85 * mira, hom + 50), (-50 * mira, hom + 100)],
    }[pose]
    for bx, by in brazos:
        codo_x = (hx + bx) / 2 + (8 if bx > 0 else -8)
        p.append(f'<path d="M{hx},{hom} Q{codo_x},{(hom+by)/2+15} {hx+bx if pose!="empujando" else bx},{by}" stroke="{t}"/>')
    # cabeza
    cx = hx + (12 * mira if pose == "cabizbajo" else 0)
    p.append(f'<circle cx="{cx}" cy="{cab_y}" r="52" fill="{f}" stroke="{t}"/>')
    ox = 10 * mira
    oy = cab_y - 6 + (12 if pose == "cabizbajo" else 0)
    if cara == "sorprendida":
        p.append(f'<circle cx="{cx-16+ox}" cy="{oy}" r="6" fill="{t}" stroke="none"/><circle cx="{cx+16+ox}" cy="{oy}" r="6" fill="{t}" stroke="none"/>')
        p.append(f'<ellipse cx="{cx+ox}" cy="{oy+30}" rx="9" ry="12" stroke="{t}" stroke-width="5"/>')
    else:
        if cara == "esfuerzo":
            p.append(f'<path d="M{cx-26+ox},{oy-6} L{cx-10+ox},{oy} L{cx-26+ox},{oy+6}" stroke="{t}" stroke-width="5"/>')
            p.append(f'<path d="M{cx+26+ox},{oy-6} L{cx+10+ox},{oy} L{cx+26+ox},{oy+6}" stroke="{t}" stroke-width="5"/>')
        else:
            p.append(f'<circle cx="{cx-16+ox}" cy="{oy}" r="6" fill="{t}" stroke="none"/><circle cx="{cx+16+ox}" cy="{oy}" r="6" fill="{t}" stroke="none"/>')
        boca = {"feliz": f"M{cx-18+ox},{oy+22} Q{cx+ox},{oy+40} {cx+18+ox},{oy+22}",
                "neutra": f"M{cx-14+ox},{oy+28} L{cx+14+ox},{oy+28}",
                "triste": f"M{cx-16+ox},{oy+34} Q{cx+ox},{oy+20} {cx+16+ox},{oy+34}",
                "esfuerzo": f"M{cx-16+ox},{oy+28} L{cx+16+ox},{oy+28}"}[cara]
        p.append(f'<path d="{boca}" stroke="{t}" stroke-width="5"/>')
    if anteojos:
        p.append(f'<circle cx="{cx-16+ox}" cy="{oy}" r="15" stroke="{t}" stroke-width="4"/>'
                 f'<circle cx="{cx+16+ox}" cy="{oy}" r="15" stroke="{t}" stroke-width="4"/>'
                 f'<path d="M{cx-1+ox},{oy} L{cx+1+ox},{oy}" stroke="{t}" stroke-width="4"/>')
    return grupo("".join(p), x, y, escala)


# ---------- objetos ----------

def caja(fondo, x, y=PISO, w=260, h=200, color=None, etiqueta=None, abierta=False, luz=False, tam_etiqueta=40):
    """Caja de cartón. (x, y) = centro de la base."""
    t = tinta(fondo)
    c = color or acento(fondo)
    x0, y0 = x - w / 2, y - h
    p = [f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="6" fill="{c}" stroke="{t}"/>',
         f'<path d="M{x0+w*0.42},{y0} L{x0+w*0.42},{y0+h*0.28} L{x0+w*0.58},{y0+h*0.28} L{x0+w*0.58},{y0}" stroke="{t}" stroke-width="5"/>']
    if abierta:
        p.append(f'<path d="M{x0},{y0} L{x0-w*0.22},{y0-h*0.45}" stroke="{t}"/><path d="M{x0+w},{y0} L{x0+w+w*0.22},{y0-h*0.45}" stroke="{t}"/>')
    if luz:
        lc = "#FFFFFF" if fondo != "blanco" else "#00FFC0"
        for dx, dy in [(-0.25, -0.9), (0, -1.1), (0.25, -0.9), (-0.42, -0.55), (0.42, -0.55)]:
            p.append(f'<path d="M{x+dx*w*0.35},{y0-12} L{x+dx*w},{y0+dy*h*0.7}" stroke="{lc}" stroke-width="9"/>')
    if etiqueta:
        ty = y0 + h * 0.66
        txt_color = "#FFFFFF" if c in ("#3421FF", "#1D2C5C", "#000000") else "#1D2C5C"
        p.append(f'<text x="{x}" y="{ty}" font-family="Caveat" font-weight="700" font-size="{tam_etiqueta}" fill="{txt_color}" stroke="none" text-anchor="middle">{etiqueta}</text>')
    return "".join(p)


def calendario(fondo, x, y, texto="", w=220, h=200, color_cabecera=None, tam=46):
    """Hoja de calendario. (x, y) = esquina superior izquierda."""
    t = tinta(fondo)
    cc = color_cabecera or acento(fondo)
    p = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#FFFFFF" stroke="{t}"/>',
         f'<rect x="{x}" y="{y}" width="{w}" height="{h*0.25}" rx="10" fill="{cc}" stroke="{t}"/>',
         f'<line x1="{x+w*0.28}" y1="{y-18}" x2="{x+w*0.28}" y2="{y+18}" stroke="{t}"/>',
         f'<line x1="{x+w*0.72}" y1="{y-18}" x2="{x+w*0.72}" y2="{y+18}" stroke="{t}"/>']
    if texto:
        p.append(f'<text x="{x+w/2}" y="{y+h*0.72}" font-family="Poppins" font-weight="700" font-size="{tam}" fill="#111111" stroke="none" text-anchor="middle">{texto}</text>')
    else:
        for r in range(3):
            for c in range(4):
                p.append(f'<rect x="{x+22+c*46}" y="{y+h*0.36+r*38}" width="28" height="22" fill="#D8DAE2" stroke="none"/>')
    return "".join(p)


def reloj(fondo, x, y, r=130, minutos=5, color=None):
    t = tinta(fondo)
    c = color or acento(fondo)
    ang = -math.pi / 2 + minutos / 60 * 2 * math.pi
    p = [f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFFFFF" stroke="{t}"/>',
         f'<path d="M{x},{y} L{x},{y-r} A{r},{r} 0 {1 if minutos>30 else 0},1 {x+r*math.cos(ang):.1f},{y+r*math.sin(ang):.1f} Z" fill="{c}" stroke="none" opacity="0.85"/>',
         f'<circle cx="{x}" cy="{y}" r="{r}" stroke="{t}"/>']
    for i in range(12):
        a = i / 12 * 2 * math.pi
        p.append(f'<line x1="{x+r*0.82*math.cos(a):.1f}" y1="{y+r*0.82*math.sin(a):.1f}" x2="{x+r*0.95*math.cos(a):.1f}" y2="{y+r*0.95*math.sin(a):.1f}" stroke="#111111" stroke-width="5"/>')
    p.append(f'<line x1="{x}" y1="{y}" x2="{x+r*0.75*math.cos(ang):.1f}" y2="{y+r*0.75*math.sin(ang):.1f}" stroke="#111111" stroke-width="8"/>')
    p.append(f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y-r*0.5}" stroke="#111111" stroke-width="9"/>')
    return "".join(p)


def papeles(fondo, x, y=PISO, pilas=3, alto=8):
    t = tinta(fondo)
    p = []
    for k in range(pilas):
        px = x + k * 95
        for i in range(alto - k * 2):
            p.append(f'<rect x="{px-38+(i%2)*4}" y="{y-14-i*16}" width="76" height="14" fill="#FFFFFF" stroke="{t}" stroke-width="4"/>')
    return "".join(p)


def celular(fondo, x, y, brillo=True):
    t = tinta(fondo)
    p = [f'<rect x="{x-38}" y="{y-65}" width="76" height="130" rx="12" fill="#1D2C5C" stroke="{t}"/>',
         f'<rect x="{x-28}" y="{y-52}" width="56" height="100" rx="4" fill="{"#FFFFFF" if fondo == "aguamarina" else "#00FFC0"}" stroke="none"/>']
    if brillo:
        for a in range(-60, 61, 30):
            r = math.radians(a - 90)
            p.append(f'<line x1="{x+95*math.cos(r):.0f}" y1="{y-20+95*math.sin(r):.0f}" x2="{x+130*math.cos(r):.0f}" y2="{y-20+130*math.sin(r):.0f}" stroke="{acento(fondo)}" stroke-width="7"/>')
    return "".join(p)


def montana(fondo, x, y=PISO, w=520, h=520, color=None):
    t = tinta(fondo)
    c = color or "none"
    return (f'<path d="M{x-w/2},{y} L{x-w*0.08},{y-h} L{x+w*0.1},{y-h*0.78} L{x+w/2},{y} Z" fill="{c}" stroke="{t}"/>'
            f'<path d="M{x-w*0.2},{y-h*0.6} L{x-w*0.08},{y-h*0.5} L{x+w*0.02},{y-h*0.62}" stroke="{t}" stroke-width="5"/>')


def lupa(fondo, x, y, r=70):
    t = tinta(fondo)
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFFFFF" fill-opacity="0.35" stroke="{t}" stroke-width="9"/>'
            f'<line x1="{x+r*0.7}" y1="{y+r*0.7}" x2="{x+r*1.6}" y2="{y+r*1.6}" stroke="{t}" stroke-width="16"/>')


def cuadro_torcido(fondo, x, y, w=200, h=150, rot=-8):
    t = tinta(fondo)
    return grupo(f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" fill="#FFFFFF" stroke="{t}"/>'
                 f'<path d="M{-w/2+25},{h/2-25} L{-w/6},{-h/8} L{w/10},{h/6} L{w/2-25},{-h/3}" stroke="#3421FF" stroke-width="6"/>',
                 x, y, 1, rot)


def palabra_escrita(fondo, x, y, txt, tam=120, color=None):
    return texto_mano(fondo, x, y, txt, tam, color)
