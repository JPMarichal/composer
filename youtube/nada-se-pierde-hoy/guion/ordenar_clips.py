"""Extrae el paquete de clips descargado y renombra cada uno segun la toma, comparando su primer cuadro.

  python -I ordenar_clips.py <paquete.zip> <carpeta-de-extraccion-vacia>
"""
import io
import json
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

import numpy as np
from PIL import Image

RAIZ = Path(__file__).resolve().parent.parent


def huella(im):
    return np.asarray(im.convert("RGB").resize((48, 27), Image.LANCZOS), dtype=float)


def main():
    paquete, carpeta = Path(sys.argv[1]), Path(sys.argv[2])
    carpeta.mkdir(parents=True, exist_ok=False)
    imagenes = {p.stem[1:]: huella(Image.open(p)) for p in sorted((RAIZ / "media").glob("t*.jpg"))}
    registro = {}
    with zipfile.ZipFile(paquete) as z:
        for n, info in enumerate(z.infolist()):
            assert info.filename.lower().endswith(".mp4"), info.filename
            destino = carpeta / f"c{n:02d}.mp4"  # nombre propio: no se usa el del paquete
            with z.open(info) as origen, open(destino, "wb") as salida:
                shutil.copyfileobj(origen, salida)
            r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(destino), "-frames:v", "1", "-f", "image2pipe",
                                "-c:v", "png", "-"], check=True, capture_output=True)
            h = huella(Image.open(io.BytesIO(r.stdout)))
            errores = sorted((float(np.abs(h - v).mean()), k) for k, v in imagenes.items())
            registro[destino.name] = {"toma": errores[0][1], "error": round(errores[0][0], 2),
                                      "segundo": [errores[1][1], round(errores[1][0], 2)],
                                      "mtime": list(info.date_time), "bytes": info.file_size}
    por_toma = {}
    for nombre, d in registro.items():
        por_toma.setdefault(d["toma"], []).append(nombre)
    faltan = sorted(set(imagenes) - set(por_toma))
    for toma, nombres in sorted(por_toma.items()):
        shutil.copyfile(carpeta / nombres[0], RAIZ / "media" / f"t{toma}.mp4")
        for extra in nombres[1:]:
            destino = RAIZ / "media" / "descartadas" / f"t{toma}_{extra}"
            destino.parent.mkdir(exist_ok=True)
            shutil.copyfile(carpeta / extra, destino)
    (RAIZ / "guion" / "clips.json").write_text(json.dumps(registro, indent=1), encoding="utf-8")
    dudosos = {n: d for n, d in registro.items() if d["error"] > 12 or d["error"] > d["segundo"][1] * 0.7}
    print(len(registro), "clips;", len(por_toma), "tomas; faltan", faltan)
    print("repetidas", {k: v for k, v in por_toma.items() if len(v) > 1})
    print("dudosos", dudosos)


if __name__ == "__main__":
    main()
