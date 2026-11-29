"""Imagenes cuadradas (1080x1080) para las publicaciones del canal.

  python youtube/publicaciones/preparar.py

Recorta imagenes limpias de cada video. La publicacion 1 lleva titulo y autoria (youtube/cover.py);
las opciones de la encuesta van sin texto porque YouTube pone el titulo debajo de cada una.
"""
import sys
from pathlib import Path
from PIL import Image

AQUI = Path(__file__).resolve().parent
YT = AQUI.parent
sys.path.insert(0, str(YT))
import cover  # noqa: E402

LADO = 1080


def cuadrada(ruta, cx):
    """Recorte cuadrado centrado en la fraccion horizontal cx."""
    im = Image.open(YT / ruta).convert("RGB")
    w, h = im.size
    lado = min(w, h)
    x = min(max(int(w * cx - lado / 2), 0), w - lado)
    y = (h - lado) // 2
    return im.crop((x, y, x + lado, y + lado)).resize((LADO, LADO), Image.LANCZOS)


p1 = AQUI / "01-origen-canto-de-sirena"
p2 = AQUI / "02-encuesta-canciones"
p1.mkdir(exist_ok=True)
p2.mkdir(exist_ok=True)

base = cuadrada("canto-de-sirena/miniatura_opciones/1_atardecer/base.png", .50)
base.save(p1 / "imagen_sin_texto.jpg", quality=93)
cover.compose(base, "Canto de sirena", W=LADO, H=LADO, ytitle=.70, wmax=.80).save(
    p1 / "imagen_con_titulo.jpg", quality=93)

OPCIONES = [
    ("1-canto-de-sirena", "canto-de-sirena/miniatura_opciones/2_kraken/base.png", .56),
    ("2-mentira-que-te-menti", "mentira-que-te-menti/v_narrativa/imgs/11_escepticismo.png", .60),
    ("3-yo-siento-amor-infinito", "yo-siento-amor-infinito/imgs/04_arbol_amanecer.png", .60),
    ("4-trae-contigo-la-lluvia", "trae-contigo-la-lluvia/imgs/09_ella_regresa.png", .58),
]
for nombre, ruta, cx in OPCIONES:
    cuadrada(ruta, cx).save(p2 / f"{nombre}.jpg", quality=93)
print("listo")
