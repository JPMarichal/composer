"""Tomas compuestas con codigo: ondas en el agua, anillos de luz, cambios de color y camafeos flotantes.

  python codigo.py            genera media/t10.mp4, t21.mp4, t29.mp4 y t31.mp4 a partir de los clips ya descargados
"""
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

RAIZ = Path(__file__).resolve().parent.parent
MEDIA = RAIZ / "media"
W, H, FPS = 1920, 1080, 24
Y, X = np.mgrid[0:H, 0:W].astype(np.float32)


def cargar(toma, ancho=W, alto=H):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(MEDIA / f"{toma}.mp4"), "-vf", f"scale={ancho}:{alto}",
                        "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], check=True, capture_output=True)
    return np.frombuffer(r.stdout, np.uint8).reshape(-1, alto, ancho, 3)


def en(clip, segundo):
    """Cuadro interpolado: permite reproducir despacio sin saltos."""
    p = min(max(segundo * FPS, 0), len(clip) - 1.001)
    i = int(p)
    a = p - i
    return clip[i].astype(np.float32) * (1 - a) + clip[i + 1].astype(np.float32) * a


def remuestrear(img, xs, ys):
    xs = np.clip(xs, 0, img.shape[1] - 1.001)
    ys = np.clip(ys, 0, img.shape[0] - 1.001)
    x0, y0 = xs.astype(np.int32), ys.astype(np.int32)
    fx, fy = (xs - x0)[..., None], (ys - y0)[..., None]
    arriba = img[y0, x0] * (1 - fx) + img[y0, x0 + 1] * fx
    abajo = img[y0 + 1, x0] * (1 - fx) + img[y0 + 1, x0 + 1] * fx
    return arriba * (1 - fy) + abajo * fy


def suave(a):
    a = min(max(a, 0.0), 1.0)
    return a * a * (3 - 2 * a)


def escribir(nombre, segundos, cuadro):
    n = int(round(segundos * FPS))
    destino = MEDIA / f"{nombre}.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "16",
                          "-pix_fmt", "yuv420p", str(destino.with_suffix(".tmp.mp4"))], stdin=subprocess.PIPE)
    for k in range(n):
        p.stdin.write(np.clip(cuadro(k / FPS, k / max(n - 1, 1)), 0, 255).astype(np.uint8).tobytes())
    p.stdin.close()
    assert p.wait() == 0
    destino.with_suffix(".tmp.mp4").replace(destino)
    print(nombre, n, "cuadros", flush=True)


def ondas(img, t, cx, cy, desde, fuerza, aplasta=3.2):
    """Ondas concentricas en perspectiva sobre la zona de agua (de la altura `desde` hacia abajo)."""
    dx, dy = X - cx, (Y - cy) * aplasta
    r = np.sqrt(dx * dx + dy * dy) + 1.0
    fase = r / 34.0 - t * 3.0
    amp = fuerza * np.exp(-r / 1100.0) * np.clip((Y - desde) / 140.0, 0, 1)
    d = np.sin(fase) * amp
    return remuestrear(img, X + d * dx / r, Y + d * dy / r), np.cos(fase) * amp


def toma10(duracion):
    """Puente: las ondas recorren el reflejo del estanque y el color pasa del lila al oro."""
    base = cargar("t06")
    lila, oro = np.array([0.97, 0.95, 1.07], np.float32), np.array([1.16, 1.02, 0.80], np.float32)

    def cuadro(t, u):
        img, brillo = ondas(en(base, 0.4 + t * 0.7), t, W * 0.5, H * 0.80, H * 0.54, 11.0)
        zoom = 1.02 + 0.07 * u
        img = remuestrear(img, (X - W / 2) / zoom + W / 2, (Y - H * 0.52) / zoom + H * 0.52)
        brillo = remuestrear(brillo[..., None], (X - W / 2) / zoom + W / 2, (Y - H * 0.52) / zoom + H * 0.52)
        return img * (lila + (oro - lila) * suave(u)) + brillo * 1.5

    escribir("t10", duracion, cuadro)


def toma29(duracion):
    """Interludio: anillos de luz nacen bajo sus pies y el cielo cambia de azul a violeta."""
    base = cargar("t30")
    cx, cy = W * 0.50, H * 0.865
    r = np.sqrt((X - cx) ** 2 + ((Y - cy) * 3.6) ** 2)
    agua = np.clip((Y - H * 0.60) / 120.0, 0, 1)
    azul, violeta = np.array([0.94, 1.00, 1.10], np.float32), np.array([1.12, 0.96, 1.10], np.float32)

    def cuadro(t, u):
        img, _ = ondas(en(base, t * 0.75), t, cx, cy, H * 0.62, 6.0, 3.6)
        luz = np.zeros((H, W), np.float32)
        for k in range(5):
            edad = t - k * 1.1
            if edad > 0:
                radio = 60 + edad * 210
                luz += np.exp(-((r - radio) / (10 + edad * 5)) ** 2) * max(0.0, 1 - edad / 5.0)
        img = img * (azul + (violeta - azul) * suave(u))
        return img + (luz * agua)[..., None] * np.array([78, 90, 122], np.float32)

    escribir("t29", duracion, cuadro)


def mascara_ovalo(w, h):
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).ellipse([16, 16, w - 17, h - 17], fill=255)
    m = np.asarray(m.filter(ImageFilter.GaussianBlur(9)), np.float32) / 255.0
    aro = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(aro)
    d.ellipse([14, 14, w - 15, h - 15], outline=255, width=4)
    fino = np.asarray(aro.filter(ImageFilter.GaussianBlur(1)), np.float32) / 255.0
    halo = np.asarray(aro.filter(ImageFilter.GaussianBlur(14)), np.float32) / 255.0
    return m[..., None], fino[..., None], halo[..., None]


def camafeos(nombre, duracion, fondo, piezas):
    """Ovalos con borde dorado que flotan sobre un fondo difuso; cada uno reproduce un recuerdo en movimiento.

    piezas: (clip, centro_x, centro_y, ancho, alto, aparece_en_segundos, encuadre_x)
    """
    base = cargar(fondo, W // 4, H // 4)
    clips = [cargar(p[0], 960, 540) for p in piezas]
    mascaras = [mascara_ovalo(p[3], p[4]) for p in piezas]
    rng = np.random.default_rng(7)
    motas = rng.uniform([0, 0, 1.5, 0], [W, H, 4.5, 6.28], size=(70, 4))
    oro = np.array([255, 220, 160], np.float32)

    def cuadro(t, u):
        peq = Image.fromarray(en(base, t * 0.6).astype(np.uint8)).filter(ImageFilter.GaussianBlur(7))
        zoom = 1.08 + 0.10 * u
        ancho, alto = W // 4 / zoom, H // 4 / zoom
        caja = ((W // 4 - ancho) / 2, (H // 4 - alto) / 2, (W // 4 + ancho) / 2, (H // 4 + alto) / 2)
        lienzo = np.asarray(peq.resize((W, H), Image.BICUBIC, box=caja), np.float32) * 0.78

        capa = Image.new("L", (W, H), 0)
        d = ImageDraw.Draw(capa)
        for x, y, rad, fase in motas:
            yy = (y - t * (9 + rad * 5)) % H
            xx = x + 22 * np.sin(t * 0.7 + fase)
            d.ellipse([xx - rad, yy - rad, xx + rad, yy + rad], fill=int(120 + 100 * np.sin(t * 1.6 + fase)))
        lienzo += np.asarray(capa.filter(ImageFilter.GaussianBlur(2.2)), np.float32)[..., None] / 255.0 * oro * 0.8

        for i, ((_, cx, cy, w, h, aparece, ex), clip, (m, fino, halo)) in enumerate(zip(piezas, clips, mascaras)):
            alfa = suave((t - aparece) / 1.3)
            if alfa <= 0:
                continue
            vida = max(t - aparece, 0)
            fy = cy + 26 * np.sin(t * 0.85 + i * 2.1) + 60 * (1 - suave(vida / 2.4)) - 8 * vida
            fx = cx + 14 * np.sin(t * 0.55 + i * 1.3)
            cuadro_clip = Image.fromarray(en(clip, vida * 0.65).astype(np.uint8))
            escala = max(w / 960, h / 540) * (1.03 + 0.03 * min(vida / 5, 1))
            vw, vh = w / escala, h / escala
            izq = min(max(960 * ex - vw / 2, 0), 960 - vw)
            arr = (540 - vh) / 2
            pieza = np.asarray(cuadro_clip.resize((w, h), Image.BICUBIC, box=(izq, arr, izq + vw, arr + vh)), np.float32)
            x0, y0 = fx - w / 2, fy - h / 2
            ix, iy = int(np.floor(x0)), int(np.floor(y0))
            dx, dy = x0 - ix, y0 - iy
            # posicion fraccionaria: sin saltos de un pixel al flotar despacio
            yy, xx = np.mgrid[0:h + 1, 0:w + 1].astype(np.float32)
            todo = np.concatenate([pieza, m * 255, fino * 255, halo * 255], axis=2)
            todo = np.pad(todo, ((1, 2), (1, 2), (0, 0)), mode="constant")
            movido = remuestrear(todo, xx - dx + 1, yy - dy + 1)
            ya, yb = max(iy, 0), min(iy + h + 1, H)
            xa, xb = max(ix, 0), min(ix + w + 1, W)
            trozo = movido[ya - iy:yb - iy, xa - ix:xb - ix]
            mm = trozo[..., 3:4] / 255 * alfa
            destino = lienzo[ya:yb, xa:xb]
            destino = destino * (1 - mm) + trozo[..., :3] * mm
            destino += trozo[..., 4:5] / 255 * alfa * oro * 0.55 + trozo[..., 5:6] / 255 * alfa * oro * 0.75
            lienzo[ya:yb, xa:xb] = destino
        return lienzo

    escribir(nombre, duracion, cuadro)


def main():
    toma10(5.8)
    toma29(6.8)
    camafeos("t21", 7.6, "t19", [("t06", 430, 470, 640, 450, 0.2, 0.50), ("t12", 1010, 620, 520, 380, 1.5, 0.42),
                                 ("t18", 1520, 430, 580, 440, 2.8, 0.55)])
    camafeos("t31", 7.0, "t44", [("t07", 450, 590, 600, 430, 0.2, 0.55), ("t26", 970, 400, 520, 400, 1.4, 0.54),
                                 ("t24", 1500, 600, 580, 420, 2.6, 0.50)])


if __name__ == "__main__":
    main()
