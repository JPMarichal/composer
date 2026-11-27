"""Vista previa del tramo final (borrador, sin portada ni tarjeta) con el audio de la cancion.

Uso:  python vista_previa.py   -> vista_previa_tramo_final.mp4
Los clips e imagenes se esperan en media/ como tNN.mp4 / tNN.jpg.
"""
import subprocess
from pathlib import Path

AQUI = Path(__file__).parent
AUDIO = r"P:\Canciones\audio\mp3\canto de sirena.mp3"
FPS = 24
INICIO, FIN = 205.52, 233.40
SALIDA = AQUI / "vista_previa_tramo_final_v2.mp4"
DISOLVENCIA = 1.0  # segundos entre el cuadro sostenido y el cierre

# (toma, entra, fuente, modo)  modo: "clip" | ("zoom", desde, hasta)
# La 61 corre completa y se sostiene su ultimo cuadro (el contacto visual), con un acercamiento leve.
TOMAS = [
    (55, 205.52, "t55.mp4", "clip"),
    (56, 209.92, "t56.mp4", "clip"),
    (57, 211.02, "t57.jpg", ("zoom", 1.00, 1.08)),
    (58, 213.76, "t58.mp4", "clip"),
    (59, 217.53, "t59.mp4", "clip"),
    (60, 219.83, "t60.mp4", "clip"),
    (61, 221.27, "t61.mp4", "clip"),
    (61, 221.27 + 121 / 24, "t61_final.png", ("zoom", 1.00, 1.05)),
    (62, 229.60, "t62.jpg", ("zoom", 1.10, 1.00)),
]


def main():
    # ultimo cuadro del clip 61, para sostenerlo
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-sseof", "-0.2", "-i", str(AQUI / "media" / "t61.mp4"),
                    "-update", "1", str(AQUI / "media" / "t61_final.png")], check=True)
    cortes = [round((t[1] - INICIO) * FPS) for t in TOMAS] + [round((FIN - INICIO) * FPS)]
    entradas, cadenas = [], []
    for i, (toma, _, fuente, modo) in enumerate(TOMAS):
        n = cortes[i + 1] - cortes[i]
        if i == len(TOMAS) - 2:
            n += round(DISOLVENCIA * FPS)  # material extra que se funde con el cierre
        ruta = AQUI / "media" / fuente
        entradas += ["-i", str(ruta)]
        base = "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,setsar=1"
        if modo == "clip":
            cadena = f"fps={FPS},{base},trim=end_frame={n}"
        else:
            _, a, b = modo
            # se amplia antes de zoompan para que el movimiento no tiemble
            cadena = (f"scale=5760:3240:force_original_aspect_ratio=increase,crop=5760:3240,"
                      f"zoompan=z='{a}+({b}-{a})*on/{n - 1}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':"
                      f"d={n}:s=1920x1080:fps={FPS},setsar=1")
        cadenas.append(f"[{i}:v]{cadena},setpts=PTS-STARTPTS,format=yuv420p[v{i}]")
    total = cortes[-1] / FPS
    union = "".join(f"[v{i}]" for i in range(len(TOMAS) - 1))
    ultimo = len(TOMAS) - 1
    cadenas.append(f"{union}concat=n={ultimo}:v=1:a=0,fps={FPS},settb=AVTB[prev];"
                   f"[v{ultimo}]fps={FPS},settb=AVTB[cierre];"
                   f"[prev][cierre]xfade=transition=fade:duration={DISOLVENCIA}:offset={cortes[ultimo] / FPS},"
                   f"fade=t=in:d=0.4,fade=t=out:st={total - 1.2}:d=1.2[v]")
    k = len(TOMAS)
    cadenas.append(f"[{k}:a]atrim={INICIO}:{INICIO + total},asetpts=PTS-STARTPTS,afade=t=in:d=0.3[a]")
    subprocess.run(["ffmpeg", "-y", "-v", "error", *entradas, "-i", AUDIO,
                    "-filter_complex", ";".join(cadenas), "-map", "[v]", "-map", "[a]",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "20",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(SALIDA)], check=True)
    print(f"{SALIDA.name}: {total:.2f} s, cortes en cuadros {cortes}")


if __name__ == "__main__":
    main()
