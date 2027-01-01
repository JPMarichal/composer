"""Respalda las fuentes y el video final de un proyecto, verificando cada copia por SHA-256.

Uso:  python respaldar.py <carpeta-del-video>/proyecto.json | <carpeta-del-video> [--destino DIR] [--ensayo]
Sin proyecto.json (videos montados con script propio) se pasa la carpeta: se respaldan todos los mp4 salvo
intermedios (_partes) y versiones ligeras, y no se anota audio ni se comprueban planos.

Solo copia (nunca borra ni mueve). Quedan fuera los intermedios: _trabajo/, _segmentos/, vistas previas,
videos sin letra, versiones ligeras y registros. El audio maestro no se duplica si ya vive en el mismo
disco que el destino: se anota su ruta y su huella en respaldo.json.
"""
import argparse
import datetime
import hashlib
import json
import shutil
from pathlib import Path

DESTINO = Path(r"P:\Canciones\video")
INTERMEDIOS = {"_trabajo", "_segmentos", "_partes", "__pycache__"}
SIN_PROYECTO = False  # carpeta sin proyecto.json: se respaldan todos los mp4 salvo intermedios y versiones ligeras


def huella(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        while bloque := f.read(1 << 20):
            h.update(bloque)
    return h.hexdigest()


def es_fuente(rel):
    nombre = rel.name.lower()
    if INTERMEDIOS & set(rel.parts):
        return False
    if nombre.startswith("vista_previa") or nombre.endswith((".log", ".tmp", ".tmp.mp4")):
        return False
    if nombre.endswith(".mp4"):
        if SIN_PROYECTO:
            return not nombre.endswith("_ligero.mp4")
        if rel.parts[0] == "media":
            return True
        return nombre.endswith("_final.mp4")
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("proyecto", type=Path)
    ap.add_argument("--destino", type=Path, default=DESTINO)
    ap.add_argument("--ensayo", action="store_true", help="solo lista lo que copiaria")
    args = ap.parse_args()

    global SIN_PROYECTO
    if args.proyecto.is_dir():
        SIN_PROYECTO = True
        raiz = args.proyecto.resolve()
        proyecto = {"planos": []}
    else:
        raiz = args.proyecto.resolve().parent
        proyecto = json.loads(args.proyecto.read_text(encoding="utf-8"))
    destino = args.destino / raiz.name
    archivos = sorted(p for p in raiz.rglob("*") if p.is_file() and es_fuente(p.relative_to(raiz)))
    faltan = [p["fuente"] for p in proyecto["planos"]
              if raiz / p["fuente"] not in archivos]
    assert not faltan, f"fuentes del montaje que no entrarian al respaldo: {faltan}"
    total = sum(p.stat().st_size for p in archivos)
    print(f"{len(archivos)} archivos, {total / 1e6:.1f} MB -> {destino}")
    if args.ensayo:
        for p in archivos:
            print(" ", p.relative_to(raiz))
        return

    registro, copiados = [], 0
    for p in archivos:
        rel = p.relative_to(raiz)
        copia = destino / rel
        original = huella(p)
        if not (copia.is_file() and huella(copia) == original):
            copia.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(p, copia)
            copiados += 1
            assert huella(copia) == original, f"la copia no coincide: {rel}"
        registro.append({"archivo": rel.as_posix(), "bytes": p.stat().st_size, "sha256": original})

    info_audio = {}
    audio = None
    if "audio" in proyecto:
        audio = Path(proyecto["audio"])
        audio = audio if audio.is_absolute() else raiz / audio
        info_audio = {"ruta": str(audio), "sha256": huella(audio)}
    if audio and audio.drive.lower() != destino.drive.lower():
        copia = destino / "audio" / audio.name
        copia.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(audio, copia)
        assert huella(copia) == info_audio["sha256"], "la copia del audio no coincide"
        info_audio["copia"] = copia.relative_to(destino).as_posix()

    (destino / "respaldo.json").write_text(json.dumps(
        {"fecha": datetime.datetime.now().isoformat(timespec="seconds"), "origen": str(raiz),
         "audio": info_audio, "archivos": registro}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"RESPALDO VERIFICADO: {len(registro)} archivos ({copiados} copiados ahora)")


if __name__ == "__main__":
    main()
