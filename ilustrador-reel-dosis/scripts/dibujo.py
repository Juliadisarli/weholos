"""Librería de dibujo de Dosis: monigotes y objetos en SVG con trazo de apariencia hecha a mano.

Lienzo de ilustración: 1080 x 1000 px (la mitad superior del reel). El piso va en y=880.
Cada función devuelve un string SVG. `escena(...)` arma el archivo completo.

Animación: envolver cualquier elemento con `aparece(svg, palabra=N)` para que el editor
lo muestre cuando se dice la palabra N de la escena (0 = desde el principio).

Colores: fondo blanco, línea negra y metáfora en violeta. Usar siempre `tinta(fondo)` para el
trazo y `acento(fondo)` para la metáfora. Los gestos del monigote salen solos de la pose y la cara;
`enfasis(...)` marca un objeto.
"""
import math

W, H, PISO = 1080, 1000, 880

TINTA, ACENTO = "#000000", "#3421FF"
PALETA = {
    "blanco": "#FFFFFF", "negro": TINTA, "aguamarina": "#00FFC0", "violeta": ACENTO,
    "marino": "#1D2C5C", "piel": "#FFFFFF", "gris": "#B8BCC8",
}
_TINTA = {"blanco": TINTA}
_ACENTO = {"blanco": ACENTO}
_RELLENO = {"blanco": "#FFFFFF"}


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


def enfasis(x, y, radio, angulos, largo=34, color=ACENTO, ancho=7):
    """Rayitas que salen de (x, y): llaman la atención sobre algo. Ángulos en grados, -90 = arriba."""
    out = []
    for a in angulos:
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        out.append(_raya(x + radio * c, y + radio * s, x + (radio + largo) * c, y + (radio + largo) * s, color, ancho))
    return "".join(out)


def _raya(x1, y1, x2, y2, color=TINTA, ancho=6):
    return f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{color}" stroke-width="{ancho}"/>'


def _arco(x, y, dx, dy, curva, color=TINTA, ancho=5):
    return f'<path d="M{x:.0f},{y:.0f} q{dx / 2:.0f},{curva:.0f} {dx:.0f},{dy:.0f}" stroke="{color}" stroke-width="{ancho}"/>'


def gestos(pose="parado", cara="feliz", mira=1):
    """Cejas, mejillas y líneas de emoción del monigote (coordenadas desde sus pies)."""
    cab_y = {"sentado": -230, "cabizbajo": -305}.get(pose, -330)
    cx = {"empujando": 28 * mira, "levantando": 28 * mira, "cabizbajo": 12 * mira}.get(pose, 0)
    ox, oy = cx + 10 * mira, cab_y - 6 + (12 if pose == "cabizbajo" else 0)
    g = []
    if cara == "esfuerzo":
        g += [_raya(ox - 30, oy - 24, ox - 8, oy - 15, ancho=5), _raya(ox + 30, oy - 24, ox + 8, oy - 15, ancho=5)]
    elif cara == "triste":
        g += [_raya(ox - 28, oy - 14, ox - 8, oy - 24, ancho=5), _raya(ox + 28, oy - 14, ox + 8, oy - 24, ancho=5)]
    else:
        alza = 8 if cara == "feliz" else 0
        g += [_arco(ox - 27, oy - 18, 20, 0, -8 - alza / 2), _arco(ox + 7, oy - 18, 20, 0, -8 - alza / 2)]
    if cara == "feliz":
        g += [_raya(ox - 36, oy + 18, ox - 27, oy + 14, ACENTO, 5), _raya(ox + 27, oy + 14, ox + 36, oy + 18, ACENTO, 5)]
    if pose == "sentado":  # puntos suspensivos: lo está pensando
        g += [f'<circle cx="{cx + 78 + i * 30}" cy="{cab_y - 52 - i * 14}" r="{6 + i * 2}" fill="{TINTA}" stroke="none"/>' for i in range(3)]
    if pose == "empujando":  # líneas de fuerza detrás y en los pies
        g += [_raya(-150 * mira, h, -100 * mira, h) for h in (-250, -200, -150)]
        g += [_arco(-105 * mira, -8, -34 * mira, -14, -14), _arco(-95 * mira, -30, -26 * mira, -18, -10)]
    if pose == "levantando":  # brazos que tiemblan
        g += [_arco(58 * mira, -135, 16 * mira, 22, -12), _arco(44 * mira, -112, 14 * mira, 20, -10),
              enfasis(cx, cab_y, 68, [-120, -90, -60], 22, TINTA, 5)]
    if pose == "cabizbajo":  # nubecita de desánimo
        g += [f'<path d="M{cx - 48},{cab_y - 92} q-24,-4 -12,-24 q8,-12 24,-8 q10,-26 38,-18 q22,-4 24,16 q26,0 22,20 q-4,16 -26,14 z" stroke="{TINTA}" stroke-width="5"/>']
        g += [_raya(cx + d, cab_y - 78, cx + d - 7, cab_y - 62, ancho=5) for d in (-30, -2, 26)]
    if pose == "celebrando":
        g += [enfasis(cx, cab_y, 70, [-140, -115, -90, -65, -40], 32),
              _arco(-112, -330, -4, 44, -22), _arco(112, -330, 4, 44, 22)]
    if pose == "mirando_celular":
        g += [enfasis(cx - 8, cab_y, 66, [-150, -125, -100], 22, TINTA, 5)]
    if pose == "saca":
        g += [enfasis(92 * mira, -185, 30, [-120, -90, -60], 20, TINTA, 5)]
    return "".join(g)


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
    return grupo("".join(p), x, y, escala) + grupo(gestos(pose, cara, mira), x, y, escala)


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
        p.append(enfasis(x, y0 + 15, 60, [-145, -118, -90, -62, -35], 130, ACENTO, 10))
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
         f'<rect x="{x-28}" y="{y-52}" width="56" height="100" rx="4" fill="#FFFFFF" stroke="none"/>']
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


def planta(fondo, x, y=PISO, escala=1.0, estado="chica"):
    """Maceta con planta: metáfora de algo que se cuida. estado: chica, marchita o grande (con flor)."""
    t, c = tinta(fondo), acento(fondo)
    p = [f'<path d="M-90,-120 L90,-120 L68,0 L-68,0 Z" fill="{c}" stroke="{t}"/>',
         f'<path d="M-104,-148 L104,-148 L104,-120 L-104,-120 Z" fill="{c}" stroke="{t}"/>']
    hoja = lambda hx, hy, dx, dy: (f'<path d="M{hx},{hy} q{dx*.3},{dy-34} {dx},{dy} q{-dx*.45},{40} {-dx},{-dy} Z" '
                                   f'fill="{relleno(fondo)}" stroke="{t}"/>')
    if estado == "marchita":  # tallo vencido y hojas colgando
        cae = lambda hx, hy, lado: (f'<path d="M{hx},{hy} q{lado*46},8 {lado*34},88 q{-lado*48},-30 {-lado*34},-88 Z" '
                                    f'fill="{relleno(fondo)}" stroke="{t}"/>')
        p += [f'<path d="M0,-148 C-4,-300 80,-340 122,-236" stroke="{t}"/>', cae(122, -236, 1), cae(3, -218, -1), cae(52, -300, 1)]
    else:
        alto = 330 if estado == "grande" else 170
        p += [f'<path d="M0,-148 q10,{-alto/2} 0,{-alto}" stroke="{t}"/>', hoja(2, -200, -92, -46), hoja(4, -232, 92, -46)]
        if estado == "grande":
            p += [hoja(4, -310, -96, -40), hoja(4, -360, 96, -40)]
            p += [f'<circle cx="{34*math.cos(math.radians(a)):.0f}" cy="{-500+34*math.sin(math.radians(a)):.0f}" r="24" '
                  f'fill="{c}" stroke="{t}" stroke-width="5"/>' for a in range(-90, 270, 60)]
            p.append(f'<circle cx="0" cy="-500" r="20" fill="{relleno(fondo)}" stroke="{t}" stroke-width="5"/>')
    return grupo("".join(p), x, y, escala)


def globo(fondo, x, y, escala=1.0):
    """Globo de diálogo con tres puntos: invita a comentar. (x, y) es el centro."""
    t, c = tinta(fondo), acento(fondo)
    forma = f'<path d="M-150,-95 L150,-95 Q175,-95 175,-70 L175,55 Q175,80 150,80 L-30,80 L-95,140 L-85,80 L-150,80 Q-175,80 -175,55 L-175,-70 Q-175,-95 -150,-95 Z" fill="{c}" stroke="{t}"/>'
    puntos = "".join(f'<circle cx="{d}" cy="-8" r="18" fill="{relleno(fondo)}" stroke="none"/>' for d in (-70, 0, 70))
    return grupo(forma + puntos, x, y, escala)


def vaso(fondo, x, y=PISO, escala=1.0, nivel=0.2):
    """Vaso que se llena: metáfora de algo que se acumula. nivel: 0 a 1; mayor que 1 rebalsa."""
    t, c = tinta(fondo), acento(fondo)
    n = max(0.0, min(1.0, nivel))
    borde = lambda h: 85 + 40 * h  # medio ancho del vaso a la altura h (0 a 1)
    p = []
    if n:
        p.append(f'<path d="M{-borde(n):.0f},{-290 * n:.0f} L{borde(n):.0f},{-290 * n:.0f} L85,0 L-85,0 Z" fill="{c}" stroke="{t}" stroke-width="4"/>')
    p.append(f'<path d="M-125,-290 L-85,0 L85,0 L125,-290" stroke="{t}"/>')
    if nivel > 1:  # chorros por los costados y charco
        for s in (-1, 1):
            p.append(f'<path d="M{120 * s},-290 q{55 * s},10 {48 * s},120 q{-4 * s},80 {10 * s},160" stroke="{c}" stroke-width="14"/>')
        p.append(f'<path d="M-215,-4 q40,-22 90,-4 M125,-6 q45,-20 95,0" stroke="{c}" stroke-width="12"/>')
    return grupo("".join(p), x, y, escala)


def despertador(fondo, x, y, escala=1.0, sonando=False):
    """Despertador de dos campanas, en violeta. (x, y) = centro de la esfera (radio 130)."""
    t, c, f = tinta(fondo), acento(fondo), relleno(fondo)
    campana = lambda s: f'<path d="M{s*135},-75 Q{s*170},-170 {s*70},-165 Z" fill="{c}" stroke="{t}"/>'
    p = [campana(-1), campana(1),
         f'<path d="M0,-130 L0,-172 M-22,-174 L22,-174 M-82,105 L-112,160 M82,105 L112,160" stroke="{t}" stroke-width="10"/>',
         f'<circle cx="0" cy="0" r="130" fill="{c}" stroke="{t}"/>',
         f'<circle cx="0" cy="0" r="96" fill="{f}" stroke="{t}" stroke-width="5"/>',
         f'<path d="M0,-58 L0,0 L46,26" stroke="{t}" stroke-width="10"/>']
    if sonando:
        p.append(enfasis(0, -60, 165, [-180, -155, -25, 0], 45, ACENTO, 9))
    return grupo("".join(p), x, y, escala)


def sobre(fondo, x, y, escala=1.0):
    """Sobre con un corazón: algo que se comparte con cariño. (x, y) = centro."""
    t, c, f = tinta(fondo), acento(fondo), relleno(fondo)
    return grupo(f'<rect x="-95" y="-62" width="190" height="124" rx="10" fill="{f}" stroke="{t}"/>'
                 f'<path d="M-95,-55 L0,15 L95,-55" stroke="{t}"/>'
                 f'<path d="M0,52 C-60,14 -34,-30 0,0 C34,-30 60,14 0,52 Z" fill="{c}" stroke="{t}" stroke-width="5"/>',
                 x, y, escala)


def libro(fondo, x, y, escala=1.0, marca=None, pasando=False):
    """Libro abierto visto de frente, tapa violeta. (x, y) = centro; mide 560 x 340.
    marca (en la página derecha): "borron", "brote", "sol" o None. pasando: hoja a medio pasar."""
    t, c, f = tinta(fondo), acento(fondo), relleno(fondo)
    p = [f'<path d="M-280,-145 L-280,175 Q-140,145 0,185 Q140,145 280,175 L280,-145 Z" fill="{c}" stroke="{t}"/>',
         f'<path d="M0,-135 Q-125,-185 -255,-160 L-255,140 Q-125,115 0,160 Z" fill="{f}" stroke="{t}"/>',
         f'<path d="M0,-135 Q125,-185 255,-160 L255,140 Q125,115 0,160 Z" fill="{f}" stroke="{t}"/>']
    p += [f'<path d="M-220,{h} Q-135,{h - 16} -40,{h + 8}" stroke="{t}" stroke-width="5"/>' for h in (-100, -50, 0, 50)]
    if marca == "borron":
        p.append(f'<path d="M80,-55 q35,-50 70,-10 q55,-15 45,35 q35,30 -15,50 q-10,45 -55,20 q-45,30 -55,-20 q-40,-30 0,-45 Z" fill="{t}" stroke="none"/>')
    elif marca == "brote":
        p.append(f'<path d="M135,75 q8,-60 0,-115" stroke="{t}"/>'
                 f'<path d="M135,-25 q-70,6 -78,-50 q62,-10 78,50 Z M135,-40 q68,4 80,-56 q-66,-6 -80,56 Z" fill="{c}" stroke="{t}" stroke-width="5"/>')
    elif marca == "sol":
        p.append(f'<circle cx="130" cy="-15" r="45" fill="{c}" stroke="{t}" stroke-width="5"/>'
                 + enfasis(130, -15, 60, range(0, 360, 45), 26, ACENTO, 8))
    if pasando:
        p.append(f'<path d="M0,-135 Q40,-270 140,-250 Q95,-120 130,70 Q60,95 0,160 Z" fill="{f}" stroke="{t}"/>')
    return grupo("".join(p), x, y, escala)


def paraguas(fondo, x, y, escala=1.0, abierto=True):
    """Paraguas violeta. (x, y) = la mano que lo sostiene; abierto mide 340 de ancho y sube 390."""
    t, c = tinta(fondo), acento(fondo)
    mango = f'<path d="M0,-260 L0,22 q0,26 -24,24 q-18,-2 -18,-20" stroke="{t}" stroke-width="9"/>'
    if abierto:
        tela = (f'<path d="M-170,-250 Q-160,-390 0,-390 Q160,-390 170,-250 q-28,-30 -57,0 q-28,-30 -56,0 '
                f'q-28,-30 -57,0 q-28,-30 -57,0 q-28,-30 -56,0 q-28,-30 -57,0 Z" fill="{c}" stroke="{t}"/>')
    else:
        tela = f'<path d="M0,-300 L34,-70 Q0,-92 -34,-70 Z" fill="{c}" stroke="{t}"/>'
    return grupo(mango + tela, x, y, escala)


def nube(fondo, x, y, escala=1.0):
    """Nube. (x, y) = centro; mide unos 300 x 160."""
    return grupo(f'<path d="M-110,60 C-180,60 -180,-35 -100,-30 C-100,-105 20,-125 50,-60 C105,-100 175,-35 130,0 '
                 f'C185,15 165,65 110,60 Z" fill="{relleno(fondo)}" stroke="{tinta(fondo)}"/>', x, y, escala)


def lluvia(fondo, puntos, color=None, largo=44):
    """Gotas como rayas inclinadas en violeta; puntos = [(x, y), ...]."""
    c = color or acento(fondo)
    return "".join(f'<line x1="{x}" y1="{y}" x2="{x - largo * 0.3:.0f}" y2="{y + largo}" stroke="{c}" stroke-width="9"/>'
                   for x, y in puntos)


def mano(fondo, x, y, escala=1.0, cerrada=False, arena=True, corazon=False):
    """Mano con arena violeta. Abierta: palma ahuecada que la sostiene. Cerrada: puño que la deja escapar.
    (x, y) = centro de la mano; mide unos 440 de ancho. El puño deja caer granos hasta y+330."""
    t, c, f = tinta(fondo), acento(fondo), relleno(fondo)
    p = []
    if cerrada:
        p.append(f'<path d="M-280,-35 L-95,-55 L-95,70 L-280,85" fill="{f}" stroke="{t}"/>')
        p.append(f'<path d="M-100,-55 Q-80,-105 0,-100 L90,-95 Q135,-90 130,-55 Q160,-35 135,-10 Q165,15 132,38 '
                 f'Q155,70 115,90 Q40,120 -40,100 L-100,70 Z" fill="{f}" stroke="{t}"/>')
        p.append(f'<path d="M135,-10 L45,-12 M132,38 L45,36 M130,-55 L45,-57 M-55,-20 Q20,-35 50,15 Q60,55 10,50" stroke="{t}" stroke-width="6"/>')
        if arena:
            granos = [(30, 140), (48, 170), (22, 195), (44, 225), (28, 258), (55, 275), (8, 300), (40, 310), (70, 318), (-20, 322)]
            p += [f'<circle cx="{gx}" cy="{gy}" r="10" fill="{c}" stroke="none"/>' for gx, gy in granos]
    else:
        if arena:
            p.append(f'<path d="M-95,35 Q-40,-20 0,-45 Q50,-70 95,-25 L150,30 Q30,85 -95,35 Z" fill="{c}" stroke="{t}" stroke-width="5"/>')
        p.append(f'<path d="M-260,95 L-120,20 Q-40,85 70,60 L180,5 Q225,-10 222,30 Q170,125 50,145 Q-50,155 -110,120 L-225,195" fill="{f}" stroke="{t}"/>')
        p.append(f'<path d="M-105,30 Q-40,35 -20,75" stroke="{t}" stroke-width="6"/>')
        if corazon:
            p.append(f'<path d="M10,-85 C-55,-125 -30,-175 10,-140 C50,-175 75,-125 10,-85 Z" fill="{c}" stroke="{t}" stroke-width="5"/>')
    return grupo("".join(p), x, y, escala)


def bateria(fondo, x, y, escala=1.0, nivel=1.0):
    """Batería vertical con carga violeta. (x, y) = centro; mide 240 x 420. nivel: 0 a 1, en franjas de un cuarto."""
    t, c, f = tinta(fondo), acento(fondo), relleno(fondo)
    p = [f'<rect x="-45" y="-232" width="90" height="34" rx="8" fill="{f}" stroke="{t}"/>',
         f'<rect x="-120" y="-200" width="240" height="410" rx="34" fill="{f}" stroke="{t}" stroke-width="10"/>']
    franjas = 0 if nivel <= 0 else max(1, round(min(nivel, 1.0) * 4))
    p += [f'<rect x="-90" y="{112 - i * 96}" width="180" height="70" rx="12" fill="{c}" stroke="{t}" stroke-width="4"/>'
          for i in range(franjas)]
    return grupo("".join(p), x, y, escala)


def pasto(fondo, x1, x2, y=PISO, alto=110, paso=46):
    """Franja de pasto alto entre x1 y x2: un campo sin camino."""
    t = tinta(fondo)
    p = []
    for i, x in enumerate(range(int(x1), int(x2) + 1, paso)):
        h = alto * (1.0, 0.72, 0.88)[i % 3]
        p.append(f'<path d="M{x - 16},{y} q-4,{-h * 0.5:.0f} -16,{-h * 0.75:.0f} M{x},{y} q6,{-h * 0.6:.0f} -2,{-h:.0f} '
                 f'M{x + 16},{y} q4,{-h * 0.45:.0f} 18,{-h * 0.68:.0f}" stroke="{t}" stroke-width="5"/>')
    return "".join(p)


def huella(fondo, x, y, escala=1.0, rot=0, color=None):
    """Huella de un pie en violeta. (x, y) = centro; apunta hacia arriba (rot=90: hacia la derecha)."""
    c = color or acento(fondo)
    return grupo(f'<ellipse cx="0" cy="-8" rx="20" ry="30" fill="{c}" stroke="none"/>'
                 f'<ellipse cx="0" cy="38" rx="14" ry="13" fill="{c}" stroke="none"/>', x, y, escala, rot)


def bandera(fondo, x, y=PISO, escala=1.0):
    """Bandera violeta en un mástil: la meta. (x, y) = pie del mástil; sube 300."""
    t, c = tinta(fondo), acento(fondo)
    return grupo(f'<path d="M0,0 L0,-300" stroke="{t}" stroke-width="9"/>'
                 f'<path d="M0,-300 Q60,-325 110,-285 Q140,-262 165,-275 L165,-180 Q135,-162 100,-190 Q55,-225 0,-200 Z" '
                 f'fill="{c}" stroke="{t}"/>', x, y, escala)


def puerta(fondo, x, y=PISO, escala=1.0, estado="cerrada"):
    """Puerta violeta: un límite que se abre cuando uno decide. (x, y) = centro de la base; mide 260 x 470.
    estado: cerrada, entornada o abierta."""
    t, c, f = tinta(fondo), acento(fondo), relleno(fondo)
    marco = f'<path d="M-130,0 L-130,-470 L130,-470 L130,0" stroke="{t}" stroke-width="10"/>'
    if estado == "cerrada":
        hoja = (f'<rect x="-112" y="-452" width="224" height="452" fill="{c}" stroke="{t}"/>'
                f'<circle cx="70" cy="-215" r="17" fill="{f}" stroke="{t}" stroke-width="5"/>')
    else:
        a = 130 if estado == "entornada" else 40  # ancho visible de la hoja al girar sobre la bisagra izquierda
        hoja = (f'<path d="M-112,-452 L{-112 + a},-418 L{-112 + a},34 L-112,0 Z" fill="{c}" stroke="{t}"/>'
                f'<circle cx="{-112 + a * 0.8:.0f}" cy="-205" r="{12 if a > 60 else 7}" fill="{f}" stroke="{t}" stroke-width="5"/>')
    return grupo(marco + hoja, x, y, escala)


def muro(fondo, x, y=PISO, filas=8, columnas=4):
    """Muro de ladrillos. (x, y) = centro de la base; cada ladrillo mide 100 x 50."""
    t, f = tinta(fondo), relleno(fondo)
    p, x0, x1 = [], x - columnas * 50, x + columnas * 50
    for i in range(filas):
        a = x0 - (50 if i % 2 else 0)
        while a < x1:
            izq, der = max(a, x0), min(a + 100, x1)
            p.append(f'<rect x="{izq}" y="{y - (i + 1) * 50}" width="{der - izq}" height="50" fill="{f}" stroke="{t}" stroke-width="6"/>')
            a += 100
    return "".join(p)


def rueda(fondo, x, y, r=250, girando=False):
    """Rueda de hámster violeta: dar vueltas sin avanzar. (x, y) = centro; el soporte baja hasta y+r+40."""
    t, c = tinta(fondo), acento(fondo)
    base = y + r + 40
    # patas solo por debajo de la rueda: el interior queda libre para el monigote
    p = [f'<path d="M{x - r * 0.6:.0f},{base} L{x - r * 0.4:.0f},{y + r * 0.92:.0f} M{x + r * 0.6:.0f},{base} L{x + r * 0.4:.0f},{y + r * 0.92:.0f}" stroke="{t}" stroke-width="9"/>',
         f'<circle cx="{x}" cy="{y}" r="{r}" stroke="{c}" stroke-width="18"/>',
         f'<circle cx="{x}" cy="{y}" r="{r - 34}" stroke="{c}" stroke-width="7"/>']
    for a in range(0, 360, 30):
        cs, sn = math.cos(math.radians(a)), math.sin(math.radians(a))
        p.append(_raya(x + (r - 34) * cs, y + (r - 34) * sn, x + r * cs, y + r * sn, c, 7))
    if girando:
        p.append(enfasis(x, y, r + 30, [-160, -140, -40, -20], 55, t, 8))
    return "".join(p)


def enredo(fondo, x, y, escala=1.0):
    """Ovillo de líneas: pensamientos enredados. (x, y) = centro; mide unos 220 x 150."""
    return grupo(f'<path d="M-100,10 C-90,-80 60,-90 80,-20 C100,55 -40,80 -70,20 C-95,-35 10,-70 60,-40 C120,0 70,70 0,55 '
                 f'C-60,42 -50,-30 10,-35 C70,-40 80,30 25,30 C-25,30 -20,-10 20,-8 C60,-6 75,45 110,35" '
                 f'stroke="{acento(fondo)}" stroke-width="8"/>', x, y, escala)


def escalera(fondo, x, y=PISO, escalones=4, ancho=120, alto=90, color=None):
    """Escalera violeta que sube hacia la derecha: avanzar de a un paso. (x, y) = pie izquierdo.
    El escalón k (desde 1) se pisa en y - k*alto, con centro en x + (k - 0.5)*ancho."""
    d = f"M{x},{y}" + "".join(f" v{-alto} h{ancho}" for _ in range(escalones)) + f" v{escalones * alto} Z"
    return f'<path d="{d}" fill="{color or acento(fondo)}" stroke="{tinta(fondo)}"/>'


def piedra(fondo, x, y, escala=1.0):
    """Piedra: algo que pesa. (x, y) = centro; mide unos 130 x 90."""
    return grupo(f'<path d="M-65,20 L-48,-28 L-8,-45 L42,-34 L65,5 L38,42 L-30,45 Z" fill="{relleno(fondo)}" stroke="{tinta(fondo)}"/>'
                 f'<path d="M-28,-10 L-6,-22 M20,14 L36,4" stroke="{tinta(fondo)}" stroke-width="5"/>', x, y, escala)


def mochila(fondo, x, y, escala=1.0):
    """Mochila violeta cargada de piedras. (x, y) = centro de la base; mide unos 240 x 320."""
    t, c = tinta(fondo), acento(fondo)
    piedras = piedra(fondo, -52, -262, 0.8) + piedra(fondo, 50, -270, 0.75) + piedra(fondo, 2, -305, 0.7)
    cuerpo = (f'<path d="M-105,0 Q-130,-130 -90,-235 Q0,-275 90,-235 Q130,-130 105,0 Z" fill="{c}" stroke="{t}"/>'
              f'<path d="M-62,-105 h124 v70 q0,18 -18,18 h-88 q-18,0 -18,-18 Z" fill="{relleno(fondo)}" stroke="{t}" stroke-width="5"/>')
    return grupo(piedras + cuerpo, x, y, escala)
