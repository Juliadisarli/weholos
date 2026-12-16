"""Lee subtítulos .srt y devuelve bloques con inicio, fin y texto.

Uso: python3 srt_a_tiempos.py <carpeta_srt> [episodio]
Sin episodio imprime un resumen por archivo. Con episodio (ej. 01-Fio-Vitelli) imprime sus bloques.
"""
import re
import sys
from pathlib import Path

TC = re.compile(r"(\d{2}:\d{2}:\d{2},\d{3})\s*-->\s*(\d{2}:\d{2}:\d{2},\d{3})")


def bloques(path: Path):
    raw = path.read_text(encoding="utf-8-sig", errors="replace")
    out = []
    for b in re.split(r"\n\s*\n", raw.strip()):
        lineas = [l.strip() for l in b.splitlines() if l.strip()]
        i = next((k for k, l in enumerate(lineas) if TC.search(l)), None)
        if i is None:
            continue
        inicio, fin = TC.search(lineas[i]).groups()
        texto = " ".join(lineas[i + 1:]).strip()
        if texto:
            out.append({"inicio": inicio, "fin": fin, "texto": texto})
    return out


def main():
    carpeta = Path(sys.argv[1])
    if len(sys.argv) > 2:
        archivo = carpeta / f"{sys.argv[2]}.srt"
        for b in bloques(archivo):
            print(f"{b['inicio']} → {b['fin']} | {b['texto']}")
    else:
        for srt in sorted(carpeta.glob("*.srt")):
            print(f"{srt.stem}: {len(bloques(srt))} bloques")


if __name__ == "__main__":
    main()
