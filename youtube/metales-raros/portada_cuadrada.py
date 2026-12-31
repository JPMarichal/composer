"""Portada cuadrada para publicaciones del canal. Uso: python portada_cuadrada.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from PIL import Image, ImageFont
import cover

R = Path("P:/Canciones/video/metales-raros")
img = Image.open(R / "fotogramas/resto/iridium.png").convert("RGBA").resize((1920, 1080), Image.LANCZOS).crop((420, 0, 1500, 1080))
def texto(img, t, tam, y, trk=3):
    f = ImageFont.truetype(cover.FONT, tam)
    while cover.width(f, t, trk) > 1000:
        tam -= 2; f = ImageFont.truetype(cover.FONT, tam)
    return cover.draw_text(img, t, 540, y, f, trk)
img = texto(img, "Colección de 25 piezas", 66, 80)
img = texto(img, "Música para la relajación y el estudio", 44, 160)
img = texto(img, "METALES RAROS", 124, 890, 5)
img = texto(img, "Melodía por Juan Pablo Marichal", 58, 1005)
img.convert("RGB").save(R / "subida/00 - portada cuadrada.jpg", quality=92)
