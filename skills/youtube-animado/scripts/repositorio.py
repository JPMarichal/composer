"""Repositorio unico de videos en P:\\Canciones\\video: los archivos pesados viven alli y en el repositorio queda un
enlace de carpeta (union de Windows), de modo que las rutas de siempre siguen funcionando.

Uso:  python repositorio.py copiar     # copia a P: lo que aun es local y verifica por SHA-256 (no borra nada)
      python repositorio.py enlazar    # vuelve a verificar, sustituye cada carpeta local por su enlace y la borra
      python repositorio.py estado     # que queda local y que enlaces estan rotos

Si una version distinta ya existe en P:, se conserva como <nombre>__anterior_<fecha>. Es reanudable.
"""
import datetime
import os
import shutil
import subprocess
import sys
from pathlib import Path

from respaldar import DESTINO, huella

REPO = Path(__file__).resolve().parents[3]
PESADOS = {".mp4", ".mov", ".wav", ".mp3", ".m4a", ".flac", ".png", ".jpg", ".jpeg", ".webp", ".gif", ".bin",
           ".zip"}
COMPARTIDAS = {"banner", "miniaturas", "publicaciones"}


def es_enlace(p):
    return os.path.isjunction(p)


def destino_de(carpeta):
    rel = carpeta.relative_to(REPO).parts
    if rel[0] == "youtube":
        base = DESTINO / "_canal" if rel[1] in COMPARTIDAS else DESTINO
        return base.joinpath(*rel[1:])
    if rel[0] == "canvas":
        return DESTINO.joinpath("_canvas", *rel[1:])
    assert rel == ("canciones", "canvas"), rel
    return DESTINO / "_canvas" / "canciones"


def candidatas():
    """Carpetas que se enlazan: subcarpetas de cada video y de canvas/ que tengan archivos pesados."""
    padres = [p for p in (REPO / "youtube").iterdir() if p.is_dir()] + [REPO / "canvas"]
    carpetas = [c for p in padres for c in p.iterdir() if c.is_dir()] + [REPO / "canciones" / "canvas"]
    for c in sorted(carpetas):
        if c.name == "__pycache__" or not c.is_dir():
            continue
        if es_enlace(c) or any(f.suffix.lower() in PESADOS for f in c.rglob("*") if f.is_file()):
            yield c


def archivos(c):
    return [f for f in c.rglob("*") if f.is_file() and "__pycache__" not in f.parts]


def crear(video, nombres):
    """Carpetas pesadas de un video nuevo: nacen en P: con su enlace. Sin P: montada no se crea nada."""
    if not DESTINO.is_dir():
        raise SystemExit(f"no esta montada {DESTINO}: los archivos pesados de un video viven alli")
    for nombre in nombres:
        local = video / nombre
        destino = destino_de(local)
        destino.mkdir(parents=True, exist_ok=True)
        unir(local, destino)


def copiar_carpeta(c):
    destino = destino_de(c)
    copiados = 0
    for f in archivos(c):
        copia = destino / f.relative_to(c)
        original = huella(f)
        if copia.is_file():
            if huella(copia) == original:
                continue
            marca = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            copia.rename(copia.with_name(f"{copia.stem}__anterior_{marca}{copia.suffix}"))
        copia.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(f, copia)
        assert huella(copia) == original, f"la copia no coincide: {f}"
        copiados += 1
    return copiados


def unir(enlace, destino):
    subprocess.run(["cmd", "/c", "mklink", "/J", str(enlace), str(destino)], check=True, capture_output=True)


def enlazar_carpeta(c):
    copiar_carpeta(c)  # repite la verificacion justo antes de retirar el original
    destino = destino_de(c)
    aparte = c.with_name(c.name + ".__local")
    assert not aparte.exists(), f"resto de un intento anterior: {aparte}"
    c.rename(aparte)
    try:
        unir(c, destino)
        for f in archivos(aparte):
            visto = c / f.relative_to(aparte)
            assert visto.is_file() and visto.stat().st_size == f.stat().st_size, f"no se ve por el enlace: {visto}"
    except BaseException:
        if es_enlace(c):
            os.rmdir(c)
        aparte.rename(c)
        raise
    shutil.rmtree(aparte)


def main():
    accion = sys.argv[1] if len(sys.argv) > 1 else "estado"
    assert accion in ("copiar", "enlazar", "estado"), accion
    assert DESTINO.is_dir(), f"no esta montada {DESTINO}"
    locales = rotos = enlazadas = 0
    for c in candidatas():
        rel = c.relative_to(REPO).as_posix()
        if es_enlace(c):
            enlazadas += 1
            if not c.is_dir():
                rotos += 1
                print("ENLACE ROTO:", rel)
            continue
        fs = archivos(c)
        mb = sum(f.stat().st_size for f in fs) / 1e6
        locales += 1
        if accion == "estado":
            print(f"local: {rel} ({len(fs)} archivos, {mb:.0f} MB)")
        elif accion == "copiar":
            print(f"{rel}: {copiar_carpeta(c)}/{len(fs)} copiados, {mb:.0f} MB verificados", flush=True)
        else:
            enlazar_carpeta(c)
            print(f"{rel} -> {destino_de(c)}", flush=True)
    print(f"listo: {locales} carpetas locales tratadas, {enlazadas} ya enlazadas, {rotos} rotas")


if __name__ == "__main__":
    main()
