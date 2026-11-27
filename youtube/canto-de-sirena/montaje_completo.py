"""Borrador completo (62 tomas) con la cancion, sin portada, tarjeta final ni subtitulos.

Uso:  python montaje_completo.py   -> vista_previa_completa.mp4
Reanudable: cada plano se guarda en _segmentos/ y solo se rehace si cambia su receta.
"""
import hashlib
import json
import subprocess
from pathlib import Path

import vista_previa_bravura as bravura

AQUI = Path(__file__).parent
MEDIA = AQUI / "media"
SEG = AQUI / "_segmentos"
AUDIO = r"P:\Canciones\audio\mp3\canto de sirena.mp3"
SALIDA = AQUI / "vista_previa_completa.mp4"
FPS, FIN = 24, 233.40
DISOLVENCIA = 1.0

# tomas animadas de la parte central; valor = segundo del clip donde empieza
CENTRO_CLIPS = {17: 0, 19: 0, 21: 0, 23: 0, 26: 0, 35: 0, 39: 0, 40: 0,
                43: 1.5,  # al principio una mano se deforma
                45: 0, 46: 0, 48: 0, 52: 0, 54: 0}

# cortes corregidos contra la transcripcion del audio (verifica_tiempos.py)
AJUSTES = {22: 76.32, 38: 136.64, 50: 184.46, 51: 189.58, 52: 193.29}


def planos():
    lista = [(t, ini, fuente, modo) for t, ini, fuente, modo in bravura.TOMAS]
    guion = json.loads((AQUI / "guion_v4.json").read_text(encoding="utf-8"))
    for i, g in enumerate(x for x in guion if 17 <= int(x["id"]) <= 54):
        n = int(g["id"])
        ini = AJUSTES.get(n, g["t"])
        if n in CENTRO_CLIPS:
            lista.append((n, ini, f"t{n}.mp4", ("clip", CENTRO_CLIPS[n])))
        else:
            zoom = ("zoom", 1.00, 1.09) if i % 2 == 0 else ("zoom", 1.09, 1.00)
            lista.append((n, ini, f"t{n}.jpg", zoom))
    lista += [
        (55, 205.52, "t55.mp4", ("clip",)),
        (56, 209.92, "t56.mp4", ("clip",)),
        (57, 211.02, "t57.jpg", ("zoom", 1.00, 1.08)),
        (58, 213.16, "t58.mp4", ("clip",)),
        (59, 218.06, "t59.mp4", ("clip",)),
        (60, 219.83, "t60.mp4", ("clip",)),
        (61, 221.27, "t61.mp4", ("clip",)),
        (61, 221.27 + 121 / 24, "t61_final.png", ("zoom", 1.00, 1.05)),
        (62, 229.60, "t62.jpg", ("zoom", 1.10, 1.00)),
    ]
    return lista


def filtro(modo, n):
    base = "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,setsar=1"
    if modo[0] == "clip":
        desde = modo[1] if len(modo) > 1 else 0
        return (f"trim=start={desde},setpts=PTS-STARTPTS,fps={FPS},{base},"
                f"tpad=stop_mode=clone:stop={n},trim=end_frame={n}")
    if modo[0] == "tramo":
        factor = (n / FPS) / modo[1]
        return (f"{base},trim=duration={modo[1]},setpts={factor:.5f}*(PTS-STARTPTS),"
                f"fps={FPS},tpad=stop_mode=clone:stop=3,trim=end_frame={n}")
    _, a, b = modo
    return (f"scale=5760:3240:force_original_aspect_ratio=increase,crop=5760:3240,"
            f"zoompan=z='{a}+({b}-{a})*on/{max(n - 1, 1)}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':"
            f"d={n}:s=1920x1080:fps={FPS},setsar=1")


def ffmpeg(*args):
    subprocess.run(["ffmpeg", "-y", "-v", "error", *args], check=True)


def codificar(destino, entradas, grafo):
    temporal = destino.with_suffix(".tmp.mp4")
    args = []
    for e in entradas:
        args += ["-i", str(e)]
    ffmpeg(*args, "-filter_complex", grafo, "-map", "[v]", "-an", "-c:v", "libx264",
           "-preset", "medium", "-crf", "19", "-r", str(FPS), str(temporal))
    temporal.replace(destino)


def main():
    SEG.mkdir(exist_ok=True)
    ffmpeg("-i", str(MEDIA / "t06.mp4"), "-frames:v", "1", "-update", "1", str(MEDIA / "t06_inicio.png"))
    ffmpeg("-sseof", "-0.2", "-i", str(MEDIA / "t61.mp4"), "-update", "1", str(MEDIA / "t61_final.png"))
    lista = planos()
    cortes = [round(p[1] * FPS) for p in lista] + [round(FIN * FPS)]
    assert all(b > a for a, b in zip(cortes, cortes[1:])), "tiempos fuera de orden"
    segmentos = []
    penultimo = len(lista) - 2
    for i, (toma, _, fuente, modo) in enumerate(lista[:-1]):
        n = cortes[i + 1] - cortes[i]
        if i == penultimo:  # el cuadro sostenido se funde con el cierre
            m = cortes[i + 2] - cortes[i + 1]
            d = round(DISOLVENCIA * FPS)
            toma2, _, fuente2, modo2 = lista[i + 1]
            grafo = (f"[0:v]{filtro(modo, n + d)},format=yuv420p,fps={FPS},settb=AVTB[a];"
                     f"[1:v]{filtro(modo2, m)},format=yuv420p,fps={FPS},settb=AVTB[b];"
                     f"[a][b]xfade=transition=fade:duration={DISOLVENCIA}:offset={n / FPS},"
                     f"fade=t=out:st={(n + m) / FPS - 1.2}:d=1.2,format=yuv420p[v]")
            entradas = [MEDIA / fuente, MEDIA / fuente2]
        else:
            extra = ",fade=t=in:d=0.8" if i == 0 else ""
            grafo = f"[0:v]{filtro(modo, n)}{extra},format=yuv420p[v]"
            entradas = [MEDIA / fuente]
        firma = hashlib.sha1((grafo + "".join(f"{e.name}{e.stat().st_size}" for e in entradas)).encode()).hexdigest()[:10]
        destino = SEG / f"{i:02d}_t{toma:02d}_{firma}.mp4"
        if not destino.exists():
            codificar(destino, entradas, grafo)
            print("plano", toma, flush=True)
        segmentos.append(destino)
    indice = SEG / "lista.txt"
    indice.write_text("".join(f"file '{s.name}'\n" for s in segmentos), encoding="utf-8")
    ffmpeg("-f", "concat", "-safe", "0", "-i", str(indice), "-i", AUDIO, "-map", "0:v", "-map", "1:a",
           "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", str(FIN), "-movflags", "+faststart", str(SALIDA))
    print("LISTO", SALIDA.name)


if __name__ == "__main__":
    main()
