"""Miniatura y tarjeta final con la toma a cámara junto a la pintura (3:52). Uso: python guion/portada_final.py"""
import sys
from pathlib import Path

from PIL import Image

R = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(R.parent))
import cover
import endcard

OUT = R / "portada_v3b"
OUT.mkdir(exist_ok=True)
foto = Image.open(R / "media" / "v3" / "miniatura_base.jpg")

mini = cover.compose(foto, "Mármol que respira", ytitle=.73, wmax=.86)
mini.resize((1280, 720), Image.LANCZOS).save(OUT / "miniatura_1280x720.png")

# Tarjeta: el rostro queda libre; título sobre el caballete y huecos abajo, a los lados.
# En Studio hay que colocar los elementos en estas mismas posiciones.
endcard.SUB, endcard.VIDEO = (300, 790, 296), (1440, 730, 619, 349)
base = Image.blend(foto.convert("RGB"), Image.new("RGB", foto.size, (14, 10, 10)), .22).convert("RGBA")
base, _ = cover.title_block(base, "MÁRMOL QUE RESPIRA", cover.AUTHOR, .735, .115, .44, .09, .11)
base = endcard.huecos(base)
f = cover.ImageFont.truetype(cover.FONT, 52)
for texto, cx, cy in (("Suscríbete al canal", 300, 1015), ("Sigue escuchando", 1440, 975)):
    base = cover.draw_text(base, texto, cx, cy, f, 2)
base.convert("RGB").save(OUT / "tarjeta_final.png")
endcard.guia(base.convert("RGB")).save(OUT / "guia.png")
