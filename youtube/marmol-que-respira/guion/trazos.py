"""Dibuja trazos áureos sobre algunas tomas del montaje ya renderizado.

Uso (desde la carpeta del video): python guion/trazos.py
Entrada: entrega/*_sin_letra.mp4. Salida: entrega/marmol_que_respira_final.mp4.
"""
import json
import math
import shutil
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw

RAIZ = Path(__file__).resolve().parent.parent
W, H, FPS, S = 1920, 1080, 24, 2
ORO = (240, 190, 80)
PHI = (1 + 5 ** 0.5) / 2


def p(x, y):
    return (x * W, y * H)


def linea(a, b, n=80):
    a, b = p(*a), p(*b)
    return [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n + 1)]


def arco(c, r, a0, a1, n=120):
    cx, cy = p(*c)
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
             cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def espiral(c, rmax, giro=0.0, vueltas=2.25, n=400):
    cx, cy = p(*c)
    pts = []
    for i in range(n + 1):
        a = vueltas * 2 * math.pi * i / n
        r = rmax * PHI ** ((a - vueltas * 2 * math.pi) / (math.pi / 2) * 0.6)
        pts.append((cx + r * math.cos(a + giro), cy + r * math.sin(a + giro)))
    return pts


def rect(x0, y0, x1, y1):
    return linea((x0, y0), (x1, y0)) + linea((x1, y0), (x1, y1)) + linea((x1, y1), (x0, y1)) + linea((x0, y1), (x0, y0))


TRAZOS = {
    # pilares: ejes de las columnas y las dos secciones áureas
    "10": [linea((x, 0.96), (x, 0.04)) for x in (0.13, 0.27, 0.73, 0.85)]
          + [linea((0.03, 0.382), (0.33, 0.382)), linea((0.67, 0.382), (0.97, 0.382)),
             linea((0.03, 0.618), (0.33, 0.618)), linea((0.67, 0.618), (0.97, 0.618))],
    # espiral alrededor del giro, centrada en la cintura
    "18": [espiral((0.50, 0.58), 320, math.pi * 0.2)],
    # geometría sobre el cuaderno
    "22": [rect(0.22, 0.63, 0.22 + 0.30 * 1.0, 0.63 + 0.30 * W / H / PHI * 0.62),
           arco((0.34, 0.77), 120, -90, 270), arco((0.43, 0.77), 74, 90, 450),
           linea((0.22, 0.63), (0.52, 0.95)), espiral((0.66, 0.74), 190)],
    # círculos que enmarcan la cabeza, sin pasar por ojos ni boca
    "34": [arco((0.455, 0.31), 300, 100, 460), arco((0.455, 0.31), 300 / PHI * 1.35, 150, 300),
           espiral((0.22, 0.34), 210)],
    # correspondencia entre el busto y su perfil: frente, nariz y mentón
    "45": [linea((0.465, y), (0.545, y)) for y in (0.255, 0.322, 0.395)]
          + [arco((0.40, 0.27), 215, -90, 270), arco((0.62, 0.31), 150, -90, 270)],
}


def dibuja(trazos, avance, alfa, zoom):
    capa = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    for k, t in enumerate(trazos):
        parte = min(1.0, max(0.0, avance * 1.4 - 0.4 * k / max(1, len(trazos) - 1)))
        n = int(len(t) * parte)
        if n < 2:
            continue
        pts = [((W / 2 + (x - W / 2) * zoom) * S, (H / 2 + (y - H / 2) * zoom) * S) for x, y in t[:n]]
        d.line(pts, fill=(70, 45, 8, int(alfa * 0.7)), width=7 * S, joint="curve")
        d.line(pts, fill=ORO + (int(alfa),), width=4 * S, joint="curve")
    return capa.resize((W, H), Image.LANCZOS)


def main():
    m = json.loads((RAIZ / "guion" / "montaje.json").read_text(encoding="utf-8"))
    tomas = m["tomas"]
    base = next((RAIZ / "entrega").glob("*_sin_letra.mp4"))
    temporal = RAIZ / "_trabajo" / "trazos"
    entradas, filtros, ultimo = [], [], "0:v"
    n = 1
    for i, toma in enumerate(tomas):
        ident = toma["id"]
        if ident not in TRAZOS:
            continue
        ini = toma["t"] + 0.3
        fin = tomas[i + 1]["t"] if i + 1 < len(tomas) else m["tarjeta_desde"]
        dur = fin - ini
        carpeta = temporal / ident
        carpeta.mkdir(parents=True, exist_ok=True)
        cuadros = int(dur * FPS)
        z0, z1 = toma.get("zoom", [1.0, 1.0])
        for f in range(cuadros):
            s = f / FPS
            avance = min(1.0, s / (dur * 0.7))
            alfa = 250 * min(1.0, s / 0.6, max(0.0, (dur - s) / 0.7))
            zoom = z0 + (z1 - z0) * f / max(1, cuadros - 1)
            dibuja(TRAZOS[ident], avance, alfa, zoom).save(carpeta / f"{f:04d}.png")
        entradas += ["-framerate", str(FPS), "-itsoffset", f"{ini:.3f}", "-i", str(carpeta / "%04d.png")]
        filtros.append(f"[{ultimo}][{n}:v]overlay=eof_action=pass:enable='between(t,{ini:.3f},{fin:.3f})'[v{n}]")
        ultimo = f"v{n}"
        n += 1
    salida = RAIZ / "entrega" / f"{m['nombre']}_final.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(base), *entradas, "-filter_complex", ";".join(filtros),
                    "-map", f"[{ultimo}]", "-map", "0:a", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                    "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", str(salida)], check=True)
    shutil.rmtree(temporal)
    print(salida, n - 1, "tomas con trazos")


if __name__ == "__main__":
    main()
