"""Informe de solo lectura: duplicados exactos y sobrantes de generacion. No borra nada.

Uso:  python auditar.py <carpeta> [<carpeta> ...] [--min-kb 100]
"""
import argparse
import hashlib
from collections import defaultdict
from pathlib import Path

OMITIR = {"node_modules", ".git", ".chroma", ".venv", ".trunk", ".ok"}
SOBRANTES = (".tmp", ".log", ".bin", ".err", ".whl", "~lock~")
INTERMEDIOS = {"_trabajo", "_segmentos", "__pycache__"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("carpetas", type=Path, nargs="+")
    ap.add_argument("--min-kb", type=int, default=100)
    args = ap.parse_args()

    archivos = [p for c in args.carpetas for p in c.rglob("*")
                if p.is_file() and not OMITIR & set(p.parts)]
    por_tamano = defaultdict(list)
    for p in archivos:
        if p.stat().st_size >= args.min_kb * 1024:
            por_tamano[p.stat().st_size].append(p)
    grupos = defaultdict(list)
    for tamano, lista in por_tamano.items():
        if len(lista) > 1:
            for p in lista:
                grupos[(tamano, hashlib.sha1(p.read_bytes()).hexdigest())].append(p)
    repetidos = sorted(((t * (len(g) - 1), g) for (t, _), g in grupos.items() if len(g) > 1),
                       key=lambda x: -x[0])
    print(f"# Duplicados exactos: {len(repetidos)} grupos, {sum(s for s, _ in repetidos) / 1e6:.1f} MB de mas")
    for sobra, g in repetidos:
        print(f"{sobra / 1e6:8.1f} MB  " + "  ==  ".join(p.as_posix() for p in g))

    intermedios = defaultdict(int)
    sueltos = []
    for p in archivos:
        carpeta = next((i for i, parte in enumerate(p.parts) if parte in INTERMEDIOS), None)
        if carpeta is not None:
            intermedios[Path(*p.parts[:carpeta + 1]).as_posix()] += p.stat().st_size
        elif p.name.endswith(SOBRANTES):
            sueltos.append(p)
    print("\n# Carpetas intermedias (se pueden regenerar)")
    for c, s in sorted(intermedios.items(), key=lambda x: -x[1]):
        print(f"{s / 1e6:8.1f} MB  {c}")
    print(f"\n# Temporales, registros y binarios de trabajo: {len(sueltos)} archivos, "
          f"{sum(p.stat().st_size for p in sueltos) / 1e6:.1f} MB")
    for p in sorted(sueltos, key=lambda p: -p.stat().st_size):
        print(f"{p.stat().st_size / 1e6:8.2f} MB  {p.as_posix()}")


if __name__ == "__main__":
    main()
