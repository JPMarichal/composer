"""Limpieza de cierre de un video: mueve lo pesado a P: y borra solo lo duplicado o regenerable.

Uso:  python limpiar.py <cancion>            # ensayo: solo lista, no toca nada
      python limpiar.py <cancion> --borrar   # ejecuta lo listado

Se borra:
  - en _trabajo*/: lo que tiene copia identica fuera de _trabajo*, los segmentos del montaje, hojas de revision y registros
  - en entrega*/: vistas previas y videos identicos al *_final.mp4
  - sueltos en la carpeta del video: registros, filtros y hojas de contacto
  - en Descargas: zips media-library-* cuyo contenido completo ya esta en la carpeta del video (los demas solo se listan)
Nunca se borra un archivo versionado en git. Lo demas se conserva y se informa.
"""
import hashlib
import io
import re
import subprocess
import sys
import zipfile
from pathlib import Path

import repositorio
from respaldar import DESTINO, huella

REPO = repositorio.REPO
DESCARGAS = Path.home() / "Downloads"
SEGMENTO = re.compile(r"(base|cuerpo|trans)?\d{3}_[0-9a-f]{10}\.mp4$")
HOJAS = ("hoja_", "comparacion_", "revision_", "rev_hoja_", "seleccion", "esquinas")


def versionados(video):
    r = subprocess.run(["git", "ls-files", "-z", "--", str(video)], cwd=REPO, check=True, capture_output=True)
    return {(REPO / x).resolve() for x in r.stdout.decode("utf-8").split("\0") if x}


def archivos(carpeta):
    # rglob no entra en los enlaces de carpeta: se recorre cada subcarpeta por su nombre
    for hijo in carpeta.iterdir():
        if hijo.is_dir() and hijo.name != "__pycache__":
            yield from archivos(hijo)
        elif hijo.is_file():
            yield hijo


def es_intermedio(rel):
    return len(rel.parts) > 1 and rel.parts[0].startswith("_trabajo")


def plan(video):
    todos = list(archivos(video))
    huellas = {p: huella(p) for p in todos}
    firmes = {h for p, h in huellas.items() if not es_intermedio(p.relative_to(video))}
    finales = {h for p, h in huellas.items() if p.name.endswith("_final.mp4")}
    seguros = versionados(video)
    borrar, conservar = [], []
    for p in todos:
        rel = p.relative_to(video)
        nombre = p.name.lower()
        hoja = p.suffix.lower() == ".jpg" and nombre.startswith(HOJAS)
        registro = p.suffix.lower() in (".log", ".filter")
        if es_intermedio(rel):
            motivo = ("copia en otra carpeta" if huellas[p] in firmes else
                      "segmento del montaje" if SEGMENTO.match(nombre) else
                      "hoja o registro" if hoja or registro else None)
            if not motivo:
                conservar.append(p)
        elif rel.parts[0].startswith("entrega") and p.suffix.lower() == ".mp4" and not nombre.endswith("_final.mp4"):
            motivo = ("vista previa" if nombre.startswith("vista") else
                      "igual al video final" if huellas[p] in finales else None)
        elif len(rel.parts) == 1 and (hoja or registro):
            motivo = "hoja o registro"
        else:
            motivo = None
        if motivo and p.resolve() not in seguros and (video / rel) not in seguros:
            borrar.append((p, motivo))
    return borrar, conservar, set(huellas.values())


def zips(tengo):
    completos, otros = [], []
    for z in sorted(DESCARGAS.glob("media-library-*.zip")):
        with zipfile.ZipFile(z) as zf:
            dentro = [hashlib.sha256(zf.read(i)).hexdigest() for i in zf.infolist() if not i.is_dir()]
        (completos if dentro and all(h in tengo for h in dentro) else otros).append(z)
    return completos, otros


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    argumentos = [a for a in sys.argv[1:] if a != "--borrar"]
    ejecutar = "--borrar" in sys.argv
    if len(argumentos) != 1:
        sys.exit(__doc__)
    video = REPO / "youtube" / argumentos[0]
    if Path(argumentos[0]).name != argumentos[0] or not video.is_dir():
        sys.exit(f"no existe youtube/{argumentos[0]}")
    if not DESTINO.is_dir():
        sys.exit(f"no esta montada {DESTINO}: sin ella no se limpia nada")

    locales = [c for c in repositorio.candidatas() if c.parent == video and not repositorio.es_enlace(c)]
    borrar, conservar, tengo = plan(video)
    completos, otros = zips(tengo)

    print(("LIMPIEZA" if ejecutar else "ENSAYO (no se toca nada)") + f" — {video.name}")
    for c in locales:
        print("  mover a P:", c.name)
    for p, motivo in borrar:
        print(f"  borrar  {p.relative_to(video).as_posix()}  ({motivo})")
    for z in completos:
        print(f"  borrar  Descargas/{z.name}  (todo su contenido esta en el video)")
    mb = (sum(p.stat().st_size for p, _ in borrar) + sum(z.stat().st_size for z in completos)) / 1e6
    print(f"Total: {len(borrar) + len(completos)} archivos, {mb:.0f} MB; {len(locales)} carpetas por mover")
    if conservar:
        print(f"Se conservan {len(conservar)} intermedios sin copia, p. ej.:",
              [p.relative_to(video).as_posix() for p in conservar[:3]])
    if otros:
        print("Zips que NO se borran (algo de su contenido no esta en este video):", [z.name for z in otros])
    if not ejecutar:
        print("Para ejecutarlo: agregar --borrar")
        return

    for p, _ in borrar:
        p.unlink()
    for z in completos:
        z.unlink()
    for c in locales:
        if any(f.is_file() for f in c.rglob("*")):
            repositorio.enlazar_carpeta(c)
    print("Hecho. Falta respaldar y verificar: just video-respaldar " + video.name)


if __name__ == "__main__":
    main()
