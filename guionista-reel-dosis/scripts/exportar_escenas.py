"""Convierte un guion de Dosis (.md) en escenas.json para producción.

Uso:
  python exportar_escenas.py <guion.md> <carpeta_produccion>

Lee la tabla "Guion cuadro por cuadro", la "Tarjeta final" y el campo "Artículo fuente"
(<título> · <link>), con el que agrega al final la escena de cierre con la URL del artículo. Solo exporta guiones
con estado "Aprobado" (pasar --forzar para un borrador de prueba).

escenas.json:
{
  "slug": "...", "titulo": "...", "tarjeta": "...",
  "escenas": [
    {"n": 1, "voz": "...", "texto": [{"p": "Dejarlo", "clave": false}, ...],
     "subrayado": true, "ilustracion": "...", "fondo": "blanco"},
    {"n": 21, "tipo": "cierre", "voz": "Encuentra el artículo completo en weholos punto com.",
     "invita": "...", "articulo": "<título>", "url": "weholos.com/<slug>", ...}
  ]
}
"""
import json
import os
import re
import sys

FONDOS = {"blanco", "aguamarina"}  # solo dos fondos (decisión del 26/12/2026)


INVITA = "Encuentra el artículo completo"  # no usar "Lee": la voz lo dice como "Leé" (voseo)


def _cierre(md, n):
    """Pantalla del artículo: siempre igual, con el título y la URL del campo 'Artículo fuente'."""
    m = re.search(r"\|\s*Artículo fuente\s*\|\s*(.+?)\s*·\s*https?://(\S+?)/?\s*\|", md)
    if not m:
        sys.exit("Falta el campo 'Artículo fuente' con el formato '<título> · <link>': el reel cierra con esa URL.")
    voz = f"{INVITA} en weholos punto com."
    return {"n": n, "tipo": "cierre", "voz": voz, "texto": [{"p": p, "clave": p == "weholos"} for p in voz.split()],
            "subrayado": False, "ilustracion": "Ficha del artículo y su URL (la arma el editor)", "fondo": "aguamarina",
            "articulo": m.group(1), "url": m.group(2), "invita": INVITA}


def _celdas(linea):
    return [c.strip() for c in linea.strip().strip("|").split("|")]


def _tokens(texto):
    """'Hoy **pesa.** Mañana' -> [{'p':'Hoy','clave':False}, {'p':'pesa.','clave':True}, ...]"""
    out, clave = [], False
    for parte in re.split(r"(\*\*)", texto):
        if parte == "**":
            clave = not clave
            continue
        for p in parte.split():
            out.append({"p": p.replace("*", ""), "clave": clave})
    return out


def exportar(md_path, carpeta, forzar=False):
    md = open(md_path, encoding="utf-8").read()
    estado = re.search(r"\|\s*Estado\s*\|\s*([^|]+)\|", md)
    estado = estado.group(1).replace("*", "").strip() if estado else ""
    if not estado.lower().startswith("aprobado") and not forzar:
        sys.exit(f"El guion está en estado '{estado}'. Solo se producen guiones aprobados (o usar --forzar).")

    titulo = re.search(r"^# (.+)$", md, re.M).group(1).replace("Dosis · ", "").strip()
    bloque = md.split("## Guion cuadro por cuadro", 1)[1].split("\n## ", 1)[0]
    escenas = []
    for linea in bloque.splitlines():
        if not re.match(r"^\|\s*\d+\s*\|", linea):
            continue
        n, _tiempo, voz, texto, ilus, fondo = _celdas(linea)[:6]
        subrayado = "(subrayado a mano)" in texto
        texto = texto.replace("(subrayado a mano)", "").strip()
        fondo = fondo.lower().strip()
        if fondo not in FONDOS:
            sys.exit(f"Cuadro {n}: fondo '{fondo}' fuera de la paleta {sorted(FONDOS)}")
        escenas.append({"n": int(n), "voz": voz.replace("*", ""), "texto": _tokens(texto),
                        "subrayado": subrayado, "ilustracion": ilus, "fondo": fondo})

    escenas.append(_cierre(md, max(e["n"] for e in escenas) + 1))
    tarjeta = re.search(r"## Tarjeta final\s+\"([^\"]+)\"", md)
    slug = os.path.splitext(os.path.basename(md_path))[0]
    datos = {"slug": slug, "titulo": titulo, "estado": estado,
             "tarjeta": tarjeta.group(1) if tarjeta else "Dosis, una idea a la vez", "escenas": escenas}
    os.makedirs(carpeta, exist_ok=True)
    destino = os.path.join(carpeta, "escenas.json")
    json.dump(datos, open(destino, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"{len(escenas)} escenas -> {destino}")


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--forzar"]
    if len(args) != 2:
        sys.exit(__doc__)
    exportar(args[0], args[1], "--forzar" in sys.argv)
