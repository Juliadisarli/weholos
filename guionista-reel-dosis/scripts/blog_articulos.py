"""Lee los artículos publicados del blog de Weholos (WordPress REST API).

Uso:
  python blog_articulos.py listar                 -> tabla con fecha, slug y título
  python blog_articulos.py leer <slug> [salida]   -> texto limpio del artículo (Markdown simple)

No necesita claves: usa la API pública de https://weholos.com/wp-json/wp/v2/posts.
"""
import html
import json
import re
import sys
import urllib.request

API = "https://weholos.com/wp-json/wp/v2/posts"
UA = "Mozilla/5.0 (compatible; WeholosGuionista/1.0)"


def _get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode("utf-8"))


def _texto(s):
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s))).strip()


def _a_markdown(cuerpo):
    """Conserva títulos, listas y citas; descarta el resto del HTML."""
    cuerpo = re.sub(r"(?is)<(script|style|figure)[^>]*>.*?</\1>", " ", cuerpo)
    cuerpo = re.sub(r"(?is)<h([1-6])[^>]*>(.*?)</h\1>",
                    lambda m: "\n\n" + "#" * int(m.group(1)) + " " + _texto(m.group(2)) + "\n\n", cuerpo)
    cuerpo = re.sub(r"(?is)<li[^>]*>(.*?)</li>", lambda m: "\n- " + _texto(m.group(1)), cuerpo)
    cuerpo = re.sub(r"(?is)<blockquote[^>]*>(.*?)</blockquote>",
                    lambda m: "\n\n> " + _texto(m.group(1)) + "\n\n", cuerpo)
    cuerpo = re.sub(r"(?is)<a [^>]*href=\"([^\"]+)\"[^>]*>(.*?)</a>",
                    lambda m: f"{_texto(m.group(2))} ({m.group(1)})", cuerpo)
    cuerpo = re.sub(r"(?is)</p>|<br\s*/?>", "\n\n", cuerpo)
    lineas = [_texto(l) if not l.lstrip().startswith(("#", "-", ">")) else l.strip()
              for l in re.sub(r"<[^>]+>", " ", cuerpo).split("\n")]
    return re.sub(r"\n{3,}", "\n\n", "\n".join(html.unescape(l) for l in lineas)).strip()


def listar():
    posts = _get(f"{API}?per_page=100&_fields=date,slug,link,title")
    print("| Fecha | Slug | Título |\n|---|---|---|")
    for p in posts:
        print(f"| {p['date'][:10]} | {p['slug']} | {_texto(p['title']['rendered'])} |")
    print(f"\n{len(posts)} artículos")


def leer(slug, salida=None):
    posts = _get(f"{API}?slug={slug}&_fields=date,slug,link,title,content")
    if not posts:
        sys.exit(f"No existe un artículo publicado con el slug '{slug}'. Corré 'listar'.")
    p = posts[0]
    md = (f"# {_texto(p['title']['rendered'])}\n\n"
          f"Fuente: {p['link']} · publicado {p['date'][:10]}\n\n"
          f"{_a_markdown(p['content']['rendered'])}\n")
    if salida:
        with open(salida, "w", encoding="utf-8") as f:
            f.write(md)
        print(f"Guardado en {salida} ({len(md.split())} palabras)")
    else:
        sys.stdout.reconfigure(encoding="utf-8")
        print(md)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) >= 2 and sys.argv[1] == "listar":
        listar()
    elif len(sys.argv) >= 3 and sys.argv[1] == "leer":
        leer(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
    else:
        sys.exit(__doc__)
