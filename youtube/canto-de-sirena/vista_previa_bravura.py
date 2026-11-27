"""Vista previa de la bravura (tomas 1-16, de 0:00 a 0:59.7), borrador sin portada, con el audio.

Uso:  python vista_previa_bravura.py   -> vista_previa_bravura.mp4
"""
import subprocess
from pathlib import Path

AQUI = Path(__file__).parent
MEDIA = AQUI / "media"
AUDIO = r"P:\Canciones\audio\mp3\canto de sirena.mp3"
FPS = 24
INICIO, FIN = 0.0, 59.68
SALIDA = AQUI / "vista_previa_bravura.mp4"

# (toma, entra, fuente, modo)
#   ("clip",)             tal cual
#   ("tramo", segundos)   usa solo esos primeros segundos, estirados a lo que dura la toma
#                         (se descarta lo que el video deformo despues)
#   ("zoom", desde, hasta) imagen fija con movimiento
TOMAS = [
    (1, 0.00, "t01.jpg", ("zoom", 1.00, 1.10)),
    (2, 7.84, "t02.jpg", ("zoom", 1.12, 1.00)),
    (3, 12.18, "t03.jpg", ("zoom", 1.00, 1.10)),
    (4, 16.52, "t04.jpg", ("zoom", 1.00, 1.10)),
    (5, 20.08, "t05.mp4", ("clip",)),
    (6, 24.04, "t06_inicio.png", ("zoom", 1.00, 1.12)),  # el clip pierde al capitan tras 1 s
    (7, 27.12, "t07.mp4", ("clip",)),
    (8, 29.00, "t08.jpg", ("zoom", 1.00, 1.10)),
    (9, 31.84, "t09.jpg", ("zoom", 1.12, 1.00)),
    (10, 35.96, "t10.jpg", ("zoom", 1.00, 1.14)),
    (11, 39.80, "t11.mp4", ("tramo", 2.50)),  # despues se pierden el sable y la serpiente
    (12, 43.08, "t12.mp4", ("tramo", 1.50)),  # despues los tentaculos se vuelven aros
    (13, 45.12, "t13.mp4", ("clip",)),
    (14, 48.12, "t14.jpg", ("zoom", 1.00, 1.10)),
    (15, 52.38, "t15.mp4", ("clip",)),
    (16, 57.08, "t16.mp4", ("clip",)),
]


def main():
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(MEDIA / "t06.mp4"), "-frames:v", "1",
                    "-update", "1", str(MEDIA / "t06_inicio.png")], check=True)
    cortes = [round((t[1] - INICIO) * FPS) for t in TOMAS] + [round((FIN - INICIO) * FPS)]
    entradas, cadenas = [], []
    for i, (toma, _, fuente, modo) in enumerate(TOMAS):
        n = cortes[i + 1] - cortes[i]
        entradas += ["-i", str(MEDIA / fuente)]
        base = "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,setsar=1"
        if modo[0] == "clip":
            assert n <= 121, f"la toma {toma} dura mas que el clip"
            cadena = f"fps={FPS},{base},trim=end_frame={n}"
        elif modo[0] == "tramo":
            factor = (n / FPS) / modo[1]
            cadena = (f"{base},trim=duration={modo[1]},setpts={factor:.5f}*(PTS-STARTPTS),"
                      f"fps={FPS},tpad=stop_mode=clone:stop=3,trim=end_frame={n}")
        else:
            _, a, b = modo
            cadena = (f"scale=5760:3240:force_original_aspect_ratio=increase,crop=5760:3240,"
                      f"zoompan=z='{a}+({b}-{a})*on/{n - 1}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':"
                      f"d={n}:s=1920x1080:fps={FPS},setsar=1")
        cadenas.append(f"[{i}:v]{cadena},setpts=PTS-STARTPTS,format=yuv420p[v{i}]")
    total = cortes[-1] / FPS
    union = "".join(f"[v{i}]" for i in range(len(TOMAS)))
    cadenas.append(f"{union}concat=n={len(TOMAS)}:v=1:a=0,fade=t=in:d=0.8,fade=t=out:st={total - 0.5}:d=0.5[v]")
    k = len(TOMAS)
    cadenas.append(f"[{k}:a]atrim={INICIO}:{INICIO + total},asetpts=PTS-STARTPTS,afade=t=out:st={total - 0.8}:d=0.8[a]")
    subprocess.run(["ffmpeg", "-y", "-v", "error", *entradas, "-i", AUDIO,
                    "-filter_complex", ";".join(cadenas), "-map", "[v]", "-map", "[a]",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "20",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(SALIDA)], check=True)
    print(f"{SALIDA.name}: {total:.2f} s")


if __name__ == "__main__":
    main()
