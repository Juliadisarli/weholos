"""Verifica que cada fila del listado de reels exista en su .srt con el mismo tiempo y texto.

Uso: python3 verificar_listado.py <listado.md> <carpeta_srt>
Sale con código 1 si hay filas que no coinciden.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from srt_a_tiempos import bloques  # noqa: E402

FILA = re.compile(r"^\|\s*\d+\s*\|\s*([\w-]+)\s*\|\s*(\d{2}:\d{2}:\d{2},\d{3})\s*\|\s*(\d{2}:\d{2}:\d{2},\d{3})\s*\|[^|]*\|\s*(.+?)\s*\|\s*$")


def main():
    listado, carpeta = Path(sys.argv[1]), Path(sys.argv[2])
    malas, total = 0, 0
    cache = {}
    for linea in listado.read_text(encoding="utf-8").splitlines():
        m = FILA.match(linea)
        if not m:
            continue
        total += 1
        ep, ini, fin, texto = m.groups()
        if ep not in cache:
            cache[ep] = bloques(carpeta / f"{ep}.srt")
        ok = False
        bl = cache[ep]
        for i, b in enumerate(bl):
            if b["inicio"] != ini:
                continue
            for j in range(i, len(bl)):
                if bl[j]["fin"] == fin:
                    ok = " ".join(x["texto"] for x in bl[i:j + 1]) == texto
                    break
            if ok:
                break
        if not ok:
            malas += 1
            print(f"NO COINCIDE: {ep} {ini} → {fin}")
    print(f"{total - malas}/{total} filas verificadas")
    sys.exit(1 if malas else 0)


if __name__ == "__main__":
    main()
