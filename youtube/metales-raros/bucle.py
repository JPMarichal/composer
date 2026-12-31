"""Convierte un clip generado en un ciclo sin corte y le añade la chispa guía.

  python bucle.py clip.mp4 ciclo.mp4 [repeticiones=3] [--vaiven]

Con --vaiven el clip va y regresa, sin fundido: para los clips donde la cámara avanza.

El final del clip se funde con su principio (1 s). La chispa da una vuelta por cada ciclo completo,
así que el archivo resultante se puede repetir sin salto.
"""
import subprocess, sys
import numpy as np
from animar import W, H, FPS as _, ORB, TAU, luz

FUNDIDO = 1.0

clip, salida = sys.argv[1], sys.argv[2]
vaiven = "--vaiven" in sys.argv
veces = int(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[3].isdigit() else 3


def sonda(campo):
    return subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                    campo, "-of", "csv=p=0", clip], text=True).strip().strip(",")


num, den = map(int, sonda("stream=r_frame_rate").split("/"))
fps = num / den
crudo = subprocess.check_output(["ffmpeg", "-loglevel", "error", "-i", clip, "-vf", f"scale={W}:{H}",
                                 "-f", "rawvideo", "-pix_fmt", "rgb24", "-"])
cuadros = np.frombuffer(crudo, np.uint8).reshape(-1, H, W, 3)
if vaiven:
    ciclo = list(cuadros) + list(cuadros[-2:0:-1])
else:
    k = int(round(FUNDIDO * fps))
    ciclo = list(cuadros[k:-k])
    for i in range(k):                              # cola del clip -> su comienzo
        p = (i + 1) / (k + 1)
        p = p * p * (3 - 2 * p)
        ciclo.append((cuadros[len(cuadros) - k + i] * (1 - p) + cuadros[i] * p + 0.5).astype(np.uint8))


def chispa(f, t):
    a = TAU * t

    def pos(b):
        return (ORB[0] + 70 * np.sin(b) + 14 * np.sin(5 * b), ORB[1] + 34 * np.sin(2 * b) + 8 * np.cos(7 * b))

    gx, gy = pos(a)
    late = 0.85 + 0.15 * np.sin(6 * a)
    luz(f, gx, gy, 6, (1.0, 0.97, 0.90), late)
    luz(f, gx, gy, 30, (0.60, 0.75, 1.0), 0.16 * late)
    for j in range(1, 7):
        x, y = pos(TAU * (t - j * 0.006))
        luz(f, x, y, 3.5, (0.8, 0.9, 1.0), 0.3 * (1 - j / 7))
    ry = 815 + (ORB[1] + 70 - gy) * 0.6
    for j in range(6):
        luz(f, gx + 3 * np.sin(8 * a + j), ry + j * 17, 3.5, (0.8, 0.85, 1.0), 0.28 * late * (1 - j / 7))


total = len(ciclo) * veces
p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                      "-s", f"{W}x{H}", "-r", f"{num}/{den}", "-i", "-", "-c:v", "libx264", "-preset", "medium",
                      "-crf", "19", "-pix_fmt", "yuv420p", "-movflags", "+faststart", salida],
                     stdin=subprocess.PIPE)
for n in range(total):
    f = ciclo[n % len(ciclo)].astype(np.float32) / 255
    chispa(f, n / total)
    p.stdin.write((np.clip(f, 0, 1) * 255 + 0.5).astype(np.uint8).tobytes())
p.stdin.close()
codigo = p.wait()
print(f"ciclo de {total / fps:.2f} s ({total} cuadros a {fps:.2f})")
sys.exit(codigo)
