"""Miniatura del video del album completo, con la letra de las portadas. Uso: python miniatura_album.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from PIL import Image, ImageFont
import cover

R = Path("P:/Canciones/video/metales-raros")
img = Image.open(R / "fotogramas/resto/niobium.png").convert("RGBA").resize((1920, 1080), Image.LANCZOS)
def texto(img, t, tam, y, derecha=False, trk=6):
    f = ImageFont.truetype(cover.FONT, tam)
    w = cover.width(f, t, trk)
    return cover.draw_text(img, t, (1920 - 80 - w / 2) if derecha else 80 + w / 2, y, f, trk)
img = texto(img, "METALES RAROS", 151, 850)
img = texto(img, "Melodía por Juan Pablo Marichal", 75, 990)
img = texto(img, "Álbum completo", 72, 90, True, 3)
img = texto(img, "Música para la relajación y el estudio", 42, 174, True, 3)
img.convert("RGB").resize((1280, 720), Image.LANCZOS).save(R / "subida/00 - miniatura album.jpg", quality=92)
