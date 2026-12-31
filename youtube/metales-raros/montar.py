"""Monta una pieza de «Metales raros»: ciclo repetido + rótulo fijo + tarjeta final + pista.

  python montar.py ciclo.mp4 pista.wav "Galio" 7 salida.mp4      (7 = lugar de la pieza en la colección)

El primer cuadro es la portada con la letra grande (sirve de miniatura y se guarda también como
miniaturas/<salida>.jpg). La salida va en clips/videos/. A los 3,5 s pasa a un rótulo pequeño: título y autoría abajo a la izquierda,
colección y uso arriba a la derecha. En los últimos 12 s entra la tarjeta final del canal (endcard.py).
"""
import os, subprocess, sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image, ImageFont
import cover, endcard  # noqa: E402

W, H = 1920, 1080
AUTOR = "Melodía por Juan Pablo Marichal"
COLECCION = "Colección Metales Raros"
USO = "Música para la relajación y el estudio"
TARJETA = 12.0      # segundos de la tarjeta final
FUNDIDO = 1.0
PORTADA = 3.5       # segundos con la letra grande
X = 80              # margen izquierdo del rótulo

ciclo, pista, titulo, numero, salida = sys.argv[1:6]
# Los videos van en clips/videos; miniatura y capas se guardan en las carpetas hermanas.
nombre, clips = Path(salida).stem, Path(salida).parent.parent
(clips / "capas").mkdir(exist_ok=True)
(clips / "miniaturas").mkdir(exist_ok=True)
base = clips / "capas" / nombre


def izquierda(img, texto, tam, y, tracking=3):
    f = ImageFont.truetype(cover.FONT, tam)
    return cover.draw_text(img, texto, X + cover.width(f, texto, tracking) / 2, y, f, tracking)


def esquina(img, tam, tam_uso, y0, paso):
    """Arriba a la derecha: la colección, más grande, y debajo el uso, más discreto."""
    for texto, t, y in ((f"{COLECCION} - {numero}" if numero else COLECCION, tam, y0), (USO, tam_uso, y0 + paso)):
        f = ImageFont.truetype(cover.FONT, t)
        img = cover.draw_text(img, texto, W - X - cover.width(f, texto, 3) / 2, y, f, 3)
    return img


def rotulo():
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    img = izquierda(img, titulo.upper(), 66, 938)
    img = izquierda(img, AUTOR, 34, 1006)
    return esquina(img, 42, 28, 66, 50)


def portada():
    """Letra grande, con las medidas de la tarjeta final: título y autoría abajo a la izquierda."""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    img = izquierda(img, titulo.upper(), 151, 850, 6)
    img = izquierda(img, AUTOR, 75, 990, 6)
    return esquina(img, 72, 42, 90, 84)


def duracion(archivo):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "csv=p=0", archivo], text=True).strip())


total = duracion(pista)
corte = total - TARJETA
png_rotulo, png_fondo, png_tarjeta = f"{base}_rotulo.png", f"{base}_fondo.png", f"{base}_tarjeta.png"
png_portada = f"{base}_portada.png"
rotulo().save(png_rotulo)
portada().save(png_portada)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", ciclo, "-frames:v", "1", png_fondo], check=True)
endcard.card(Image.open(png_fondo), titulo, AUTOR).save(png_tarjeta)
mini = Image.alpha_composite(Image.open(png_fondo).convert("RGBA"), Image.open(png_portada))
mini.convert("RGB").resize((1280, 720), Image.LANCZOS).save(clips / "miniaturas" / f"{nombre}.jpg", quality=92)

# La tarjeta entra como capa que aparece (no con xfade) y el audio se une después: en una sola pasada
# con xfade, ffmpeg se quedaba detenido sin terminar.
filtro = (f"[1:v]format=rgba,fade=t=in:st={PORTADA}:d={FUNDIDO}:alpha=1[r];"
          f"[3:v]format=rgba,fade=t=out:st={PORTADA}:d={FUNDIDO}:alpha=1[p];"
          f"[2:v]format=rgba,fade=t=in:st={corte:.3f}:d={FUNDIDO}:alpha=1[t];"
          f"[0:v]fps=24,format=rgba[v];[v][r]overlay=format=auto[x];[x][p]overlay=format=auto[y];"
          f"[y][t]overlay=format=auto,format=yuv420p[out]")
mudo = f"{base}_mudo.mp4"
entradas = ["-stream_loop", "-1", "-t", f"{total:.3f}", "-i", ciclo]
for png in (png_rotulo, png_tarjeta, png_portada):
    entradas += ["-loop", "1", "-framerate", "24", "-t", f"{total:.3f}", "-i", png]
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *entradas, "-filter_complex", filtro, "-map", "[out]",
                "-t", f"{total:.3f}", "-c:v", "libx264", "-preset", "medium", "-crf", "19",
                "-pix_fmt", "yuv420p", mudo], check=True)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mudo, "-i", pista, "-map", "0:v", "-map", "1:a",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-t", f"{total:.3f}",
                "-movflags", "+faststart", salida], check=True)
os.remove(mudo)
print(f"ok {salida} ({total:.2f} s, tarjeta desde {corte:.2f} s)")
