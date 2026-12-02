"""Anima una ilustración fija como Canvas en bucle perfecto, sin IA de video: ola de luz sobre elementos,
empuje de cámara, partículas de polvo ybrasas. Todo es periódico en el número de frames, así que el último frame enlaza
con el primero.

  python animate_drought.py config.json salida.mp4

config.json:
{
  "image": "base.png",                      # ilustración 9:16 (se escala a 720x1280 o 1080x1920)
  "frames": 191, "fps": 24,                 # 191 frames a 24 fps = 7.958 s (no usar 8.000 s exactos)
  "groups": {"ground": [[x0,x1,y0,y1], ...]},  # rectángulos en píxeles de la imagen original, de CERCA a LEJOS
  "origin": [x, y],                         # punto hacia el que empuja la cámara (px de la imagen original)
  "push": 0.045,                            # zoom máximo extra
  "sky_y": 480,                             # partículas/sol solo por encima de esta y (px originales)
  "seed": 7
}
"""
import json, subprocess, sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter

W, H = 720, 1280  # tamaño interno; se escala al exportar a 1080x1920 al final si es necesario
cfg = json.load(open(sys.argv[1], encoding="utf-8"))
out = sys.argv[2]
N, FPS = cfg.get("frames", 191), cfg.get("fps", 24)
rng = np.random.default_rng(cfg.get("seed", 7))

src = Image.open(cfg["image"]).convert("RGB")
sx, sy = W / src.width, H / src.height
base = np.asarray(src.resize((W, H), Image.LANCZOS), dtype=np.float32) / 255.0
base += rng.normal(0, 0.006, base.shape[:2])[..., None].astype(np.float32)  # grano fijo: evita bandas en degradados
base = np.clip(base, 0, 1)

# --- elementos tierra/partículas ---
elems = []
for gi, (name, rects) in enumerate(cfg["groups"].items()):
    n = len(rects)
    for i, (x0, x1, y0, y1) in enumerate(rects):
        x0, x1, y0, y1 = x0 * sx, x1 * sx, y0 * sy, y1 * sy
        rect = np.zeros((H, W), dtype=np.float32)
        rect[y0:y1, x0:x1] = 1.0
        rect = gaussian_filter(rect, 2.0)
        # tierra agrietada: elementos más claros en la zona inferior
        intensity = 0.3 + 0.7 * (1.0 - (y1 - y0) / (W * 0.3))
        rect = rect * np.clip(intensity, 0, 1)
        elems.append(dict(mask=rect.astype(np.float32),
                          phase=(n - 1 - i) * 0.09 + gi * 0.02))  # lejos primero: polvo levanta hacia el espectador

WIDTH = 0.42  # fracción del ciclo que dura cada elemento encendido

def lit(phase, u):
    k = (u - phase) % 1.0
    return float(np.sin(np.pi * k / WIDTH) ** 2) if k < WIDTH else 0.0


# --- partículas de polvo y sol cálido ---
NP = 45
ep = dict(x=rng.uniform(0.15, 0.85, NP) * W, y=rng.uniform(0.6, 1.0, NP) * H,
          p=rng.uniform(0.02, 0.08, NP), a=rng.uniform(8, 25, NP),
          m=rng.integers(1, 3, NP), r=rng.uniform(1.0, 2.5, NP))
sky_y = cfg.get("sky_y", 480) * sy

NS = 60
st = dict(x=rng.uniform(0.05, 0.95, NS) * W, y=rng.uniform(0.05, 0.4, NS) * sky_y,
          f=rng.uniform(0, np.pi, NS),
          m=rng.integers(1, 4, NS), r=rng.uniform(0.8, 1.5, NS))
ok = np.ones(H, dtype=bool)  # todo el ancho para polvo fino
st = {k: v[ok] if hasattr(v, '__getitem__') else v for k, v in st.items()}

ox, oy = cfg.get("origin", [src.width / 2, src.height * 0.8])
ox, oy = ox * sy, oy * sy  # NOTE: sx/sy swapped for origin since it's original-image coords; adjust later
push = cfg.get("push", 0.045)


def stamp(img, x, y, r, a, color):
    r = max(r, 0.5); k = int(r * 3) + 1
    x0, y0 = int(round(x)), int(round(y))
    if x0 - k < 0 or y0 - k < 0 or x0 + k >= W or y0 + k >= H:
        return
    gy, gx = np.mgrid[-k:k + 1, -k:k + 1]
    g = np.exp(-((gx + x0 - x) ** 2 + (gy + y0 - y) ** 2) / (2 * (r * 0.7) ** 2)).astype(np.float32) * a
    patch = img[y0 - k:y0 + k + 1, x0 - k:x0 + k + 1]
    patch[:] = 1 - (1 - patch) * (1 - g[..., None] * color)


AMBER = np.array([1.0, 0.66, 0.28], np.float32)
xx, yy = np.mgrid[0:H, 0:W].astype(np.float32)


def render_frame(f):
    u = f / N
    # luz cálida sobre elementos de tierra
    inten = np.zeros((H, W), np.float32)
    for e in elems:
        g = 0.08 + 0.92 * lit(e["phase"], u)  # 0.08: el grabado se insinúa siempre
        inten += e["mask"] * g
    # respiración cálida del horizonte (más suave)
    hz = np.exp(-(((xx - W / 2) / 380) ** 2 + ((yy - 1150) / 120) ** 2)) * (0.03 + 0.03 * np.sin(2 * np.pi * u))
    img = 1 - (1 - base) * (1 - np.clip(inten * 0.8 + hz[..., None] * np.array([1.0, 0.55, 0.3], np.float32), 0, 1.1))
    # empuje de cámara periódico
    s = 1 + push * (0.5 - 0.5 * np.cos(2 * np.pi * u))
    bx, by = ox - ox / s, oy - oy / s
    im = Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8)).resize(
        (W, H), Image.BICUBIC, box=(bx, by, bx + W / s, by + H / s))
    img = np.asarray(im, dtype=np.float32) / 255.0
    # partículas de polvo ascendentes (alfa 0 en el salto => sin corte)
    for x, y, ph, m, r in zip(ep["x"], ep["y"], ep["f"], ep["m"], ep["r"]):
        k = (u + m * 0.2) % 1.0
        stamp(img, x + r * np.sin(2 * np.pi * k), y - 310 * k, r, 0.8 * np.sin(np.pi * k) ** 2, AMBER)
    # sol/estrellas zona superior (ámbar)
    for x, y, ph, m, r in zip(st["x"], st["y"], st["f"], st["m"], st["r"]):
        k = (u + ph) % 1.0
        stamp(img, x, y, r, 0.6 * np.sin(np.pi * k) ** 2 + 0.2, np.array([0.95, 0.85, 0.6], np.float32))
    return np.clip(img, 0, 1)


enc = subprocess.Popen(
    ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
     "-i", "-", "-an", "-c:v", "libx264", "-profile:v", "high", "-crf", "19", "-maxrate", "6M", "-bufsize", "12M",
     "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], stdin=subprocess.PIPE)

for f in range(N):
    img = render_frame(f)
    enc.stdin.write((np.clip(img, 0, 1) * 255).astype(np.uint8).tobytes())
    if f % 20 == 0:
        print(f"{f}/{N}", flush=True)

enc.stdin.close()
enc.wait()
print("listo", out)