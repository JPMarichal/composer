"""Ciclo animado sin corte de una cámara de "Metales raros" a partir de su imagen fija.

  python animar.py imagen.png salida.mp4 [--cuadro 0.0 foto.png]

Todo movimiento usa un número entero de vueltas por ciclo, así el final empalma con el inicio.
Las coordenadas de gotas y de la luz a borrar son las de la imagen de Galio (1920x1080).
"""
import subprocess, sys
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageFilter

W, H, FPS, DUR = 1920, 1080, 30, 16
N = FPS * DUR
TAU = 2 * np.pi
ORB = (989, 558)
AGUA = 700
# (x, y de la punta, y donde toca el agua, desfase, gotas por ciclo)
GOTAS = [(778, 545, 868, 0.05, 2), (997, 402, 815, 0.55, 2), (1346, 326, 842, 0.30, 1), (607, 250, 850, 0.75, 1)]

yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)


def blur(a, r):
    im = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))
    return np.asarray(im.filter(ImageFilter.GaussianBlur(r)), np.float32) / 255


def rellenar(img, mask, vueltas=600):
    """Borra una zona difundiendo el color de sus bordes."""
    ys, xs = np.nonzero(mask)
    y0, y1, x0, x1 = ys.min() - 2, ys.max() + 3, xs.min() - 2, xs.max() + 3
    z, m = img[y0:y1, x0:x1].copy(), mask[y0:y1, x0:x1]
    z[m] = z[~m].mean(0)
    for _ in range(vueltas):
        p = (np.roll(z, 1, 0) + np.roll(z, -1, 0) + np.roll(z, 1, 1) + np.roll(z, -1, 1)) / 4
        z[m] = p[m]
    grano = np.random.default_rng(7).normal(0, 0.006, z.shape[:2])[..., None]
    z[m] = np.clip(z + grano, 0, 1)[m]
    img[y0:y1, x0:x1] = z


def preparar(ruta):
    img = np.asarray(Image.open(ruta).convert("RGB"), np.float32) / 255
    img = img.copy()
    rellenar(img, (xx - ORB[0]) ** 2 + (yy - ORB[1]) ** 2 < 90 ** 2)          # luz fija y su halo
    lum = img.mean(2)
    reflejo = (np.abs(xx - 990) < 42) & (yy > 800) & (yy < 1012) & (lum > blur(lum, 14) + 0.06)
    reflejo = blur(reflejo.astype(np.float32), 3) > 0.08                       # su reflejo
    if reflejo.any():
        rellenar(img, reflejo)
    sat = img.max(2) - img.min(2)
    vetas = blur(np.clip((sat - 0.28) * 2.5, 0, 1) * (yy < AGUA), 6)
    plata = blur(np.clip((img.mean(2) - 0.55) * 2.5, 0, 1) * (yy < 450), 2)
    return img, vetas[..., None], plata


def mancha(cx, cy, rx, ry):
    return np.exp(-(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2))


def muestrear(img, x, y):
    x = np.clip(x, 0, W - 1.001); y = np.clip(y, 0, H - 1.001)
    x0, y0 = x.astype(np.int32), y.astype(np.int32)
    fx, fy = (x - x0)[..., None], (y - y0)[..., None]
    a = img[y0, x0] * (1 - fx) + img[y0, x0 + 1] * fx
    b = img[y0 + 1, x0] * (1 - fx) + img[y0 + 1, x0 + 1] * fx
    return a * (1 - fy) + b * fy


def luz(f, cx, cy, r, color, fuerza):
    """Suma un punto de luz suave, calculado solo en su recuadro."""
    m = int(r * 4) + 1
    x0, x1 = max(int(cx) - m, 0), min(int(cx) + m, W)
    y0, y1 = max(int(cy) - m, 0), min(int(cy) + m, H)
    if x0 >= x1 or y0 >= y1:
        return
    d2 = (xx[y0:y1, x0:x1] - cx) ** 2 + (yy[y0:y1, x0:x1] - cy) ** 2
    g = np.exp(-d2 / r ** 2) + 0.25 * np.exp(-d2 / (2.2 * r) ** 2)
    f[y0:y1, x0:x1] += (g * fuerza)[..., None] * np.array(color, np.float32)


rng = np.random.default_rng(11)
POLVO = rng.random((110, 5))


def cuadro(t, base):
    img, vetas, plata = base
    a = TAU * t                                                                # fase 0..2pi

    # Agua: ondulación lenta y anillos donde cae cada gota
    agua = np.clip((yy - AGUA) / 90, 0, 1)
    dx = agua * (2.2 * np.sin(yy / 13 - 6 * a) + 1.2 * np.sin(yy / 5.5 + xx / 140 - 9 * a))
    dy = agua * 1.4 * np.sin(xx / 47 + yy / 19 - 5 * a)
    brillo = np.zeros((H, W), np.float32)
    for x, y0, y1, fase, veces in GOTAS:
        u = (t * veces + fase) % 1.0
        if u > 0.3:                                                            # impacto en u = 0.3
            e = (u - 0.3) / 0.7
            d = np.sqrt((xx - x) ** 2 + ((yy - y1) * 3.2) ** 2)
            s = d - (12 + 330 * e)
            onda = np.exp(-(s / 26) ** 2) * np.sin(s / 7) * (1 - e) ** 1.6 * agua
            dx += onda * 5 * (xx - x) / (d + 1)
            dy += onda * 7 * (yy - y1) * 3.2 / (d + 1)
            brillo += np.clip(onda, 0, 1) * 0.12
    f = muestrear(img, xx + dx, yy + dy)
    f += (brillo[..., None] * np.array((0.6, 0.9, 1.0), np.float32))

    # Oscuridad viva: verde y morado muy suaves que derivan
    sombra = np.clip(1 - f.mean(2) * 2.2, 0, 1) ** 1.5
    verde = (mancha(330 + 130 * np.sin(a), 330 + 70 * np.cos(a), 560, 430)
             + 0.8 * mancha(1250 - 160 * np.sin(a), 760, 620, 300)
             + 0.5 * mancha(960, 520 + 40 * np.sin(2 * a), 260, 210))
    morado = (mancha(1620 - 110 * np.cos(a), 300 + 90 * np.sin(a), 560, 440)
              + 0.8 * mancha(520 + 180 * np.cos(a), 880, 640, 300)
              + 0.6 * mancha(960 + 90 * np.sin(a), 130, 700, 260))
    pulso = 1 + 0.12 * np.sin(a)
    f += (sombra * verde * pulso)[..., None] * np.array((0.016, 0.135, 0.075), np.float32)
    f += (sombra * morado / pulso)[..., None] * np.array((0.125, 0.028, 0.195), np.float32)

    # Claridad: sombras abiertas, luz que llega del fondo y agua que la devuelve
    f = np.clip(f, 0, 1) ** 0.74
    fondo = mancha(1010, 560, 300, 230) + 0.45 * mancha(1010, 620, 700, 420)
    hueco = np.clip(1 - f.mean(2) * 1.5, 0, 1)
    f += (fondo * hueco * (1 + 0.08 * np.sin(a)))[..., None] * np.array((0.16, 0.34, 0.33), np.float32)
    f += (mancha(990, 850, 520, 130) * agua)[..., None] * np.array((0.05, 0.17, 0.17), np.float32)

    # Vetas que respiran y destellos que bajan por el metal
    f *= 1 + vetas * (0.16 * np.sin(2 * a - yy / 260))[..., None]
    f += (plata * 0.16 * np.exp(-((((yy + xx * 0.25) / 700 - t * 2) % 1.0 - 0.5) / 0.07) ** 2))[..., None]

    # Gotas que caen
    for x, y0, y1, fase, veces in GOTAS:
        u = (t * veces + fase) % 1.0
        if u <= 0.3:
            crece = min(u / 0.14, 1)
            cae = max((u - 0.14) / 0.16, 0) ** 2
            y = y0 + (y1 - y0) * cae
            for k in range(4):                                                 # cabeza y estela
                luz(f, x, y - k * 7 * min(cae * 3, 1), 4.6 - k, (0.85, 0.92, 1.0), crece * (0.8 - k * 0.18))

    # Polvo en suspensión
    for px, py, r, fa, v in POLVO:
        x = px * W + 24 * np.sin(a + TAU * fa)
        y = (py * AGUA - t * AGUA * (1 if v > 0.75 else 0)) % AGUA
        borde = min(y / 60, (AGUA - y) / 60, 1)
        luz(f, x, y, 1.1 + 1.3 * r, (0.55, 0.95, 0.85) if v < 0.5 else (0.80, 0.65, 1.0),
            borde * 0.22 * (0.6 + 0.4 * np.sin(3 * a + TAU * fa)))

    # Chispa guía y su reflejo
    gx = ORB[0] + 70 * np.sin(a) + 14 * np.sin(5 * a)
    gy = ORB[1] + 34 * np.sin(2 * a) + 8 * np.cos(7 * a)
    late = 0.85 + 0.15 * np.sin(6 * a)
    luz(f, gx, gy, 6, (1.0, 0.97, 0.90), late)
    luz(f, gx, gy, 30, (0.60, 0.75, 1.0), 0.14 * late)
    for k in range(1, 7):                                                      # cola tenue
        b = TAU * (t - k * 0.006)
        luz(f, ORB[0] + 70 * np.sin(b) + 14 * np.sin(5 * b), ORB[1] + 34 * np.sin(2 * b) + 8 * np.cos(7 * b),
            3.5, (0.8, 0.9, 1.0), 0.3 * (1 - k / 7))
    ry = 815 + (ORB[1] + 70 - gy) * 0.6
    for k in range(6):
        luz(f, gx + 3 * np.sin(8 * a + k), ry + k * 17, 3.5, (0.8, 0.85, 1.0), 0.28 * late * (1 - k / 7))

    return (np.clip(f, 0, 1) * 255 + 0.5).astype(np.uint8)


def iniciar(ruta):
    global BASE
    BASE = preparar(ruta)


def uno(n):
    return cuadro(n / N, BASE).tobytes()


if __name__ == "__main__":
    base = preparar(sys.argv[1]) if "--cuadro" in sys.argv else None
    if "--cuadro" in sys.argv:
        i = sys.argv.index("--cuadro")
        Image.fromarray(cuadro(float(sys.argv[i + 1]), base)).save(sys.argv[i + 2])
        sys.exit()
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "slow",
                          "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart", sys.argv[2]],
                         stdin=subprocess.PIPE)
    with Pool(6, iniciar, (sys.argv[1],)) as pool:
        for n, datos in enumerate(pool.imap(uno, range(N))):
            p.stdin.write(datos)
            if n % 60 == 0:
                print(f"cuadro {n}/{N}", flush=True)
    p.stdin.close()
    sys.exit(p.wait())
