"""Cicatriz antigua en anillo: banda irregular de piel mas clara, con pliegues, que sigue la luz original."""
import sys
import numpy as np
from PIL import Image, ImageFilter

origen, destino, recorte = sys.argv[1:4]
im = Image.open(origen).convert("RGB")
W, H = im.size
base = np.asarray(im, np.float32)
rng = np.random.default_rng(5)
Y, X = np.mgrid[0:H, 0:W].astype(np.float32)

def ruido(celda, sem):
    r = np.random.default_rng(sem).random((H // celda + 2, W // celda + 2))
    g = Image.fromarray((r * 255).astype(np.uint8)).resize(((W // celda + 2) * celda, (H // celda + 2) * celda), Image.BICUBIC)
    return np.asarray(g, np.float32)[:H, :W] / 255.0

eje = np.array([(864, 306), (873, 322), (881, 350), (886, 385), (887, 420), (892, 455), (899, 485), (910, 515)], float)
cx = np.interp(Y, eje[:, 1], eje[:, 0])
# deformacion para bordes quebrados
dx = (X - cx) + (ruido(14, 1) - .5) * 16 + (ruido(5, 2) - .5) * 7
medio = 8 + 9 * ruido(26, 3)
banda = np.clip((medio - np.abs(dx)) / 6.0 + .35, 0, 1)
extremos = np.clip((Y - 308) / 25, 0, 1) * np.clip((512 - Y) / 30, 0, 1)
mancha = np.clip(.35 + 1.25 * (ruido(9, 4) - .2), .15, 1)
a = banda * extremos * mancha
# pliegues cruzados
pl = np.clip(np.sin(Y / 3.4 + 5 * ruido(11, 5) + dx / 7) , 0, 1) ** 3
a = np.asarray(Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.8)), np.float32) / 255
a = a[..., None]
# aclarar la piel conservando su textura
detalle = base - np.asarray(im.filter(ImageFilter.GaussianBlur(3)), np.float32)
suave = np.asarray(im.filter(ImageFilter.GaussianBlur(3)), np.float32)
claro = suave * np.array([1.62, 1.55, 1.52], np.float32) + np.array([16, 9, 8], np.float32) + detalle * 1.5
out = base * (1 - a * .85) + claro * (a * .85)
out *= 1 - (a[..., 0] * pl * .22)[..., None]
filo = np.clip(np.roll(a[..., 0], 4, axis=1) - a[..., 0], 0, 1)[..., None]
out *= 1 - filo * .30
borde = np.clip(np.roll(a[..., 0], -3, axis=1) - a[..., 0], 0, 1)[..., None]
out += borde * np.array([28, 19, 16], np.float32)
res = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))
res.save(destino, quality=95)
res.crop((660, 260, 1060, 580)).resize((1200, 960), Image.BICUBIC).save(recorte)
