"""Arma un artículo del blog de Weholos con la estructura fija y la valida.

Uso:
  python armar_articulo.py articulo.json

Escribe, en la misma carpeta que el JSON:
  articulo.wp.html   bloques de WordPress para pegar en el editor de código
  vista-previa.html  cómo se ve el artículo
  ficha.md           título, categorías e imágenes a subir

Si la estructura no se cumple, lista los errores y no escribe nada.
"""
import html
import json
import os
import re
import sys
from pathlib import Path
from urllib.parse import quote

CATEGORIAS = ["CUERPO", "MENTE", "ESPIRITU"]
IMAGENES = {
    "destacada": ("Imagen destacada", "cuadrada, 2000 × 2000 px"),
    "explicativa": ("Imagen 1: explicativa", "cuadrada, mínimo 1000 × 1000 px"),
    "inspiracional": ("Imagen 2: inspiracional", "horizontal 3:2, mínimo 1200 × 800 px"),
}
BENEFICIOS = "Resultados Esperados & Beneficios"
PALABRAS = (550, 900)


def _lleno(valor):
    return isinstance(valor, str) and bool(valor.strip())


def _items(lista, campo, minimo, maximo, errores):
    if not isinstance(lista, list) or not minimo <= len(lista) <= maximo:
        errores.append(f"'{campo}' necesita entre {minimo} y {maximo} ítems")
        return
    for i, item in enumerate(lista, 1):
        if not (isinstance(item, dict) and _lleno(item.get("nombre")) and _lleno(item.get("texto"))):
            errores.append(f"'{campo}' ítem {i}: faltan 'nombre' o 'texto'")


def _textos(a):
    """Todo el texto visible del artículo, sin las fuentes."""
    partes = [a["titulo_que_es"], a["que_es"], a["por_que_importa"], a["origenes"],
              a["titulo_como"], BENEFICIOS, a["cierre"]]
    partes += [f"{i['nombre']} {i['texto']}" for i in a["pasos"] + a["beneficios"]]
    test = a.get("test")
    if test:
        partes += [test["titulo"], test["intro"], *test["preguntas"], *test["resultados"]]
    return " ".join(partes)


def validar(a):
    errores = []
    for campo in ("titulo", "slug", "tema", "titulo_que_es", "que_es", "por_que_importa",
                  "origenes", "titulo_como", "cierre"):
        if not _lleno(a.get(campo)):
            errores.append(f"falta '{campo}'")
    cats = a.get("categorias")
    if not cats or any(c not in CATEGORIAS for c in cats):
        errores.append(f"'categorias': una o más de {', '.join(CATEGORIAS)}")
    if _lleno(a.get("titulo_que_es")) and not a["titulo_que_es"].endswith("¿Qué es?"):
        errores.append("'titulo_que_es' debe terminar en '¿Qué es?'")
    if _lleno(a.get("titulo_como")) and not re.fullmatch(r"¿Cómo .+\?", a["titulo_como"]):
        errores.append("'titulo_como' debe tener la forma '¿Cómo ...?'")
    if _lleno(a.get("slug")) and not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", a["slug"]):
        errores.append("'slug': solo minúsculas sin acentos, números y guiones")
    _items(a.get("pasos"), "pasos", 5, 6, errores)
    _items(a.get("beneficios"), "beneficios", 5, 7, errores)

    imagenes = a.get("imagenes") or {}
    for clave in IMAGENES:
        img = imagenes.get(clave) or {}
        for campo in ("que_mostrar", "alt"):
            if not _lleno(img.get(campo)):
                errores.append(f"'imagenes.{clave}': falta '{campo}'")

    fuentes = a.get("fuentes")
    if not fuentes:
        errores.append("'fuentes': hace falta al menos una")
    elif any(not (_lleno(f.get("titulo")) and str(f.get("url", "")).startswith("http")) for f in fuentes):
        errores.append("'fuentes': cada una necesita 'titulo' y 'url' (http...)")

    test = a.get("test")
    if test and not (all(_lleno(test.get(c)) for c in ("titulo", "intro"))
                     and test.get("preguntas") and test.get("resultados")):
        errores.append("'test' necesita 'titulo', 'intro', 'preguntas' y 'resultados'")

    if not errores:
        n = len(_textos(a).split())
        if not PALABRAS[0] <= n <= PALABRAS[1]:
            errores.append(f"el artículo tiene {n} palabras; debe tener entre {PALABRAS[0]} y {PALABRAS[1]}")
    return errores


def _e(texto):
    return html.escape(texto.strip(), quote=False)


def _bloque(nombre, contenido, attrs=None):
    datos = " " + json.dumps(attrs, ensure_ascii=False, separators=(",", ":")) if attrs else ""
    return f"<!-- wp:{nombre}{datos} -->\n{contenido}\n<!-- /wp:{nombre} -->"


def _titulo(texto, nivel):
    attrs = {"textAlign": "center"}
    if nivel != 2:
        attrs["level"] = nivel
    return _bloque("heading", f'<h{nivel} class="wp-block-heading has-text-align-center">{_e(texto)}</h{nivel}>', attrs)


def _lista(items, numerada=False):
    """items: fragmentos de HTML ya escapados."""
    attrs = {"ordered": True} if numerada else {}
    attrs.update({"style": {"typography": {"fontStyle": "normal", "fontWeight": "300"}}, "fontSize": "medium"})
    etiqueta = "ol" if numerada else "ul"
    lis = "\n\n".join(_bloque("list-item", f"<li>{i}</li>") for i in items)
    return _bloque("list", f'<{etiqueta} style="font-style:normal;font-weight:300" '
                           f'class="wp-block-list has-medium-font-size">{lis}</{etiqueta}>', attrs)


def _parrafo(texto):
    return _lista([_e(texto)])


def _nombrados(items):
    return [f"<strong>{_e(i['nombre']).rstrip(':')}:</strong> {_e(i['texto'])}" for i in items]


def _imagen(img, epigrafe=""):
    url = img.get("url", "")
    src = f' src="{html.escape(url)}"' if url else ""
    pie = f'<figcaption class="wp-element-caption">{_e(epigrafe)}</figcaption>' if epigrafe else ""
    return _bloque("image", f'<figure class="wp-block-image aligncenter size-full">'
                            f'<img{src} alt="{html.escape(img["alt"])}"/>{pie}</figure>',
                   {"align": "center", "sizeSlug": "full", "linkDestination": "none"})


def epigrafe(a):
    return f"Descubre {a['tema'].strip()} – ¡tu mejor versión comienza hoy!"


def bloques(a):
    """El orden de esta lista es la estructura del artículo. No cambiarlo."""
    imgs = a["imagenes"]
    b = [_titulo(a["titulo_que_es"], 2), _parrafo(a["que_es"]),
         _imagen(imgs["explicativa"]), _parrafo(a["por_que_importa"]),
         _titulo("Orígenes", 3), _parrafo(a["origenes"])]
    test = a.get("test")
    if test:
        b += [_titulo(test["titulo"], 3), _parrafo(test["intro"]),
              _lista([_e(p) for p in test["preguntas"]]),
              _lista([_e(r) for r in test["resultados"]])]
    b += [_titulo(a["titulo_como"], 3), _lista(_nombrados(a["pasos"]), numerada=True),
          _titulo(BENEFICIOS, 3), _lista(_nombrados(a["beneficios"])),
          _imagen(imgs["inspiracional"], epigrafe(a)), _parrafo(a["cierre"]),
          _titulo("Fuentes", 3),
          _lista([f'<a href="{html.escape(f["url"])}" target="_blank" rel="noreferrer noopener">{_e(f["titulo"])}</a>'
                  for f in a["fuentes"]])]
    return "\n\n".join(b) + "\n"


def vista_previa(a, cuerpo, carpeta):
    """Muestra los archivos locales de imagen, o un recuadro donde falta la imagen."""
    def figura(m, claves=iter(("explicativa", "inspiracional"))):
        clave = next(claves)
        img = a["imagenes"][clave]
        archivo = img.get("archivo")
        if archivo and (carpeta / archivo).exists():
            foto = f'<img src="{quote(os.path.normpath(archivo))}" alt="{html.escape(img["alt"])}">'
        elif img.get("url"):
            foto = f'<img src="{html.escape(img["url"])}" alt="{html.escape(img["alt"])}">'
        else:
            nombre, medida = IMAGENES[clave]
            foto = f'<div class="hueco"><b>{nombre}</b><br>{medida}<br>{_e(img["que_mostrar"])}</div>'
        return f"<figure>{foto}{m.group(1) or ''}</figure>"

    cuerpo = re.sub(r"<!--.*?-->\n?", "", cuerpo)
    cuerpo = re.sub(r"(?s)<figure[^>]*><img[^>]*>(<figcaption.*?</figcaption>)?</figure>", figura, cuerpo)
    return f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{_e(a["titulo"])}</title><style>
body{{max-width:640px;margin:40px auto;padding:0 20px;font:300 19px/1.75 Roboto,system-ui,sans-serif;color:#3a4f66}}
h2,h3{{text-align:center;color:#4a12d9;line-height:1.3}} h2{{font-size:2em}} strong{{font-weight:700}}
figure{{margin:28px 0;text-align:center}} img{{max-width:100%}} figcaption{{font-size:.7em}}
.hueco{{border:2px dashed #4a12d9;padding:60px 24px}} a{{color:#4a12d9}}
</style></head><body>
{cuerpo}</body></html>
"""


def ficha(a):
    lineas = [f"# {a['titulo']}", "", f"- **Slug:** {a['slug']}",
              f"- **Categorías:** {', '.join(a['categorias'])}",
              f"- **Palabras:** {len(_textos(a).split())}", "", "## Imágenes que necesito (3)"]
    for clave, (nombre, medida) in IMAGENES.items():
        img = a["imagenes"][clave]
        lineas += ["", f"### {nombre} ({medida})", f"- **Qué mostrar:** {img['que_mostrar']}",
                   f"- **Texto alternativo:** {img['alt']}"]
        if clave == "inspiracional":
            lineas.append(f"- **Epígrafe:** {epigrafe(a)}")
    lineas += ["", "## Para publicar",
               "1. Nueva entrada en WordPress: pegar el título y marcar las categorías.",
               "2. Editor de código (⋮ → Editor de código): pegar `articulo.wp.html`.",
               "3. Volver al editor visual y subir la imagen 1 y la 2 en sus bloques.",
               "4. Cargar la imagen destacada en la barra lateral.",
               "5. Vista previa, revisión y publicar."]
    return "\n".join(lineas) + "\n"


def main(ruta):
    ruta = Path(ruta)
    a = json.loads(ruta.read_text(encoding="utf-8"))
    errores = validar(a)
    if errores:
        sys.exit("El artículo no respeta la estructura:\n- " + "\n- ".join(errores))
    carpeta = ruta.parent
    cuerpo = bloques(a)
    (carpeta / "articulo.wp.html").write_text(cuerpo, encoding="utf-8")
    (carpeta / "vista-previa.html").write_text(vista_previa(a, cuerpo, carpeta), encoding="utf-8")
    (carpeta / "ficha.md").write_text(ficha(a), encoding="utf-8")
    print(f"OK: {len(_textos(a).split())} palabras. Archivos en {carpeta}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
