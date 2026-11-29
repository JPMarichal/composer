"""Hojas de revision: cinco cuadros de cada clip en una fila. Salida en _trabajo/revision_<n>.jpg."""
import io
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw

RAIZ = Path(__file__).resolve().parent.parent
TIEMPOS = [0, 1.3, 2.6, 3.9, 4.95]
W, H, FILAS = 384, 216, 7


def cuadro(clip, t):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", str(clip), "-frames:v", "1", "-vf",
                        f"scale={W}:{H}", "-f", "image2pipe", "-c:v", "png", "-"], check=True, capture_output=True)
    return Image.open(io.BytesIO(r.stdout))


def main():
    clips = sorted((RAIZ / "media").glob("t*.mp4"))
    (RAIZ / "_trabajo").mkdir(exist_ok=True)
    for n in range(0, len(clips), FILAS):
        hoja = Image.new("RGB", (W * len(TIEMPOS), H * FILAS), "black")
        d = ImageDraw.Draw(hoja)
        for f, clip in enumerate(clips[n:n + FILAS]):
            for c, t in enumerate(TIEMPOS):
                hoja.paste(cuadro(clip, t), (c * W, f * H))
            d.rectangle([0, f * H, 46, f * H + 18], fill="black")
            d.text((4, f * H + 3), clip.stem, fill="yellow")
        hoja.save(RAIZ / "_trabajo" / f"revision_{n // FILAS}.jpg", quality=86)
    print(len(clips))


if __name__ == "__main__":
    main()
