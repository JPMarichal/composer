"""Vuelve mate y pictórico el lienzo del final, para que no compita con ella. Genera *_mate.jpg."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

OUT = Path(__file__).resolve().parent.parent / "pruebas" / "tomas_v3"
# esquinas del lienzo en píxeles de la imagen (1376x768)
LIENZOS = {
    "r2_42_mira": [(563, 79), (1345, 29), (1325, 738), (532, 690)],
    "r2_43_camara": [(580, 103), (1346, 68), (1318, 708), (621, 634)],
}

for nombre, esquinas in LIENZOS.items():
    im = Image.open(OUT / f"{nombre}.jpg").convert("RGB")
    mate = im.filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.SMOOTH)  # aplana detalle, como pincelada
    mate = ImageEnhance.Contrast(mate).enhance(0.93)
    mate = ImageEnhance.Color(mate).enhance(0.92)
    mate = ImageEnhance.Brightness(mate).enhance(0.84)
    mate = Image.blend(mate, Image.new("RGB", im.size, (150, 112, 66)), 0.08)  # barniz cálido y opaco
    grano = Image.effect_noise((im.width // 2, im.height // 2), 38).resize(im.size).convert("RGB")
    mate = Image.blend(mate, grano, 0.05)  # trama de tela
    mascara = Image.new("L", im.size, 0)
    ImageDraw.Draw(mascara).polygon(esquinas, fill=255)
    Image.composite(mate, im, mascara.filter(ImageFilter.GaussianBlur(1))).save(OUT / f"{nombre}_mate.jpg", quality=95)
    print(nombre)
