"""Copia a media/t<id>.jpg la version elegida de cada toma y arma la hoja de la seleccion completa."""
import shutil
from pathlib import Path

from PIL import Image, ImageDraw

RAIZ = Path(__file__).resolve().parent.parent
ORIGEN = RAIZ / "_trabajo" / "imagenes"
MEDIA = RAIZ / "media"

# toma -> version elegida (las que no aparecen usan la primera generacion)
VERSION = {"i2": "09z", "01": "01c", "02": "02z", "09": "09x", "15": "15z", "22": "22v", "24": "24w",
           "25": "25y", "26": "26y", "27": "27y", "32": "32x", "33": "33v", "i5": "i5x"}
PRIMERAS = ["i1", "i3", "i4", "i6", "03", "05", "06", "10", "11", "12", "13", "14", "16", "17", "18", "19", "20",
            "21", "23", "28", "29", "30", "31", "34", "36", "r1", "r2", "r3", "r4"]
ORDEN = ("i1 i2 i3 01 02 03 04 05 06 07 08 09 10 i4 i5 i6 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 "
         "30 31 32 33 34 r1 31b r2 r3 r4 35 36").split()


def main():
    MEDIA.mkdir(exist_ok=True)
    for toma in PRIMERAS:
        shutil.copyfile(ORIGEN / f"{toma}.jpg", MEDIA / f"t{toma}.jpg")
    for toma, version in VERSION.items():
        shutil.copyfile(ORIGEN / f"{version}.jpg", MEDIA / f"t{toma}.jpg")
    shutil.copyfile(ORIGEN / "00.jpg", RAIZ / "portada" / "base.jpg")
    faltan = [t for t in ORDEN if not (MEDIA / f"t{t}.jpg").is_file()]
    assert not faltan, faltan
    w, a, columnas = 384, 219, 6
    filas = -(-len(ORDEN) // columnas)
    hoja = Image.new("RGB", (w * columnas, a * filas), "black")
    d = ImageDraw.Draw(hoja)
    for k, toma in enumerate(ORDEN):
        x, y = (k % columnas) * w, (k // columnas) * a
        hoja.paste(Image.open(MEDIA / f"t{toma}.jpg").resize((w, a), Image.LANCZOS), (x, y))
        d.rectangle([x, y, x + 34, y + 17], fill="black")
        d.text((x + 4, y + 3), toma, fill="yellow")
    hoja.save(RAIZ / "_trabajo" / "seleccion.jpg", quality=88)
    # esquinas inferiores a tamano real, para localizar firmas falsas
    esquinas = Image.new("RGB", (672 * 4, 130 * -(-len(ORDEN) // 4)), "black")
    d = ImageDraw.Draw(esquinas)
    for k, toma in enumerate(ORDEN):
        im = Image.open(MEDIA / f"t{toma}.jpg").convert("RGB")
        W, H = im.size
        x, y = (k % 4) * 672, (k // 4) * 130
        esquinas.paste(im.crop((0, H - 130, 336, H)), (x, y))
        esquinas.paste(im.crop((W - 336, H - 130, W, H)), (x + 336, y))
        d.rectangle([x, y, x + 30, y + 15], fill="black")
        d.text((x + 3, y + 2), toma, fill="yellow")
        d.line([x + 336, y, x + 336, y + 130], fill="white")
    esquinas.save(RAIZ / "_trabajo" / "esquinas.jpg", quality=90)
    print(len(ORDEN), "tomas")


if __name__ == "__main__":
    main()
