"""Tapa con textura vecina las firmas falsas que el generador pinta en algunas esquinas (media/t<id>.jpg y .mp4 no)."""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

RAIZ = Path(__file__).resolve().parent.parent
# toma: (caja de la firma, desplazamiento de donde se toma la textura)
FIRMAS = {
    "05": ((110, 722, 275, 764), (200, 0)),
    "10": ((1140, 672, 1315, 732), (-210, 0)),
    "i4": ((1140, 695, 1315, 745), (-210, 0)),
    "20": ((1180, 702, 1325, 748), (-180, 0)),
    "21": ((1200, 708, 1342, 755), None),
    "22": ((35, 712, 145, 755), (150, 0)),
    "30": ((1160, 686, 1335, 733), (-210, 0)),
}


def rellenar(im, caja):
    x0, y0, x1, y1 = caja
    zona = np.asarray(im.crop((x0 - 2, y0 - 2, x1 + 2, y1 + 2)), np.float32).copy()
    zona[2:-2, 2:-2] = zona[1:2, 2:-2].mean(axis=1, keepdims=True)
    for _ in range(1500):
        zona[1:-1, 1:-1] = (zona[:-2, 1:-1] + zona[2:, 1:-1] + zona[1:-1, :-2] + zona[1:-1, 2:]) / 4
    zona += np.random.default_rng(3).normal(0, 3.5, zona.shape[:2])[..., None]
    capa = im.copy()
    capa.paste(Image.fromarray(np.clip(zona, 0, 255).astype(np.uint8)), (x0 - 2, y0 - 2))
    return capa


def main():
    hoja = Image.new("RGB", (600 * 2, 220 * len(FIRMAS)), "black")
    for k, (toma, (caja, mueve)) in enumerate(FIRMAS.items()):
        ruta = RAIZ / "media" / f"t{toma}.jpg"
        im = Image.open(RAIZ / "_trabajo" / "imagenes" / f"{ {'22': '22v'}.get(toma, toma) }.jpg").convert("RGB")
        capa = im.copy()
        if mueve:
            dx, dy = mueve
            capa.paste(im.crop((caja[0] + dx, caja[1] + dy, caja[2] + dx, caja[3] + dy)), caja[:2])
        else:  # zona lisa: se rellena difundiendo el color de los bordes y se le devuelve grano
            capa = rellenar(im, caja)
        mascara = Image.new("L", im.size, 0)
        ImageDraw.Draw(mascara).rounded_rectangle(caja, 14, fill=255)
        limpia = Image.composite(capa, im, mascara.filter(ImageFilter.GaussianBlur(4)))
        limpia.save(ruta, quality=95)
        marco = (max(caja[0] - 60, 0), 768 - 150, max(caja[0] - 60, 0) + 300, 768)
        for j, v in enumerate((im, limpia)):
            hoja.paste(v.crop(marco).resize((600, 300)).crop((0, 80, 600, 300)), (j * 600, k * 220))
        ImageDraw.Draw(hoja).text((6, k * 220 + 6), toma, fill="yellow")
    hoja.save(RAIZ / "_trabajo" / "firmas.jpg", quality=90)
    print(len(FIRMAS), "firmas")


if __name__ == "__main__":
    main()
