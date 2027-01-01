"""Miniaturas en ingles y portugues (25 piezas y album). Uso: python miniaturas_idiomas.py"""
import csv, json, sys
from pathlib import Path
AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent))
from PIL import Image, ImageFont
import cover

R = Path("P:/Canciones/video/metales-raros")
S = R / "subida/idiomas"
S.mkdir(exist_ok=True)
T = {"en": ("Melody by Juan Pablo Marichal", "Rare Metals Collection", "Music for relaxation and study", "RARE METALS", "Full album"),
     "pt": ("Melodia por Juan Pablo Marichal", "Coleção Metais Raros", "Música para relaxar e estudar", "METAIS RAROS", "Álbum completo")}


def texto(img, t, tam, y, derecha=False, trk=6):
    f = ImageFont.truetype(cover.FONT, tam)
    w = cover.width(f, t, trk)
    return cover.draw_text(img, t, (1920 - 80 - w / 2) if derecha else 80 + w / 2, y, f, trk)


def guardar(fondo, titulo, autor, arriba, uso, dst):
    img = Image.open(fondo).convert("RGBA").resize((1920, 1080), Image.LANCZOS)
    img = texto(img, titulo, 151, 850)
    img = texto(img, autor, 75, 990)
    img = texto(img, arriba, 72, 90, True, 3)
    img = texto(img, uso, 42, 174, True, 3)
    img.convert("RGB").resize((1280, 720), Image.LANCZOS).save(dst, quality=92)


filas = list(csv.DictReader(open(AQUI / "fichas.csv", encoding="utf-8-sig")))
for l, (autor, col, uso, album, completo) in T.items():
    guardar(R / "fotogramas/resto/niobium.png", album, autor, completo, uso, S / f"00_{l}.jpg")
    for f in filas:
        n = int(f["numero"])
        if n:
            ident = f["archivo_mp4"].split("_")[0]
            guardar(R / f"clips/capas/{ident}_v1_fondo.png", ident.upper(), autor, f"{col} - {n}", uso, S / f"{n:02d}_{l}.jpg")
print(len(list(S.glob("*.jpg"))), "miniaturas")
