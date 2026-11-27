"""Video final segun el estandar del canal: portada como primer cuadro y tarjeta final.

Uso:  python montaje_final.py [a|b|c]   (portada elegida, por defecto a) -> canto_de_sirena_final.mp4
Reanudable: reutiliza los planos de _segmentos/ que no cambian.
"""
import hashlib
import shutil
import sys

import montaje_completo as m

PORTADA_DUR = 3.5
TARJETA_ENTRA = 231.0   # la tarjeta funde sobre el plano de cierre
FIN = 245.0             # ~14 s de tarjeta: la pantalla final de YouTube admite de 5 a 20 s
D = 1.0
SALIDA = m.AQUI / "canto_de_sirena_sin_letra.mp4"  # la letra la integra letra_en_video.py


def segmento(nombre, grafo, entradas):
    firma = hashlib.sha1((grafo + "".join(f"{e.name}{e.stat().st_size}" for e in entradas)).encode()).hexdigest()[:10]
    destino = m.SEG / f"{nombre}_{firma}.mp4"
    if not destino.exists():
        m.codificar(destino, entradas, grafo)
        print(nombre, flush=True)
    return destino


def main(opcion="a"):
    F = m.FPS
    m.SEG.mkdir(exist_ok=True)
    portada = m.MEDIA / "portada.png"
    shutil.copyfile(m.AQUI / "portada_opciones" / opcion / "portada_1920x1080.png", portada)
    tarjeta = m.MEDIA / "tarjeta_final.png"
    shutil.copyfile(m.AQUI / "tarjeta_final.png", tarjeta)
    m.ffmpeg("-i", str(m.MEDIA / "t06.mp4"), "-frames:v", "1", "-update", "1", str(m.MEDIA / "t06_inicio.png"))
    m.ffmpeg("-sseof", "-0.2", "-i", str(m.MEDIA / "t61.mp4"), "-update", "1", str(m.MEDIA / "t61_final.png"))

    lista = m.planos()
    toma1, _, fuente1, modo1 = lista[0]
    lista[0] = (toma1, PORTADA_DUR, fuente1, modo1)
    sosten, cierre = lista[-2], lista[-1]
    cuerpo = lista[:-2]

    cortes = [round(p[1] * F) for p in cuerpo] + [round(sosten[1] * F)]
    quieto = f"[0:v]loop=loop=-1:size=1,fps={F},scale=1920:1080,setsar=1,trim=end_frame={cortes[0]},format=yuv420p[v]"
    segmentos = [segmento("f_portada", quieto, [portada])]
    for i, (toma, _, fuente, modo) in enumerate(cuerpo):
        n = cortes[i + 1] - cortes[i]
        grafo = f"[0:v]{m.filtro(modo, n)},format=yuv420p[v]"
        segmentos.append(segmento(f"f{i:02d}_t{toma:02d}", grafo, [m.MEDIA / fuente]))

    # cola: cuadro sostenido -> cierre -> tarjeta, con dos disolvencias
    a0, b0, c0, fin = (round(x * F) for x in (sosten[1], cierre[1], TARJETA_ENTRA, FIN))
    d = round(D * F)
    na, nb, nc = b0 - a0 + d, c0 - b0 + d, fin - c0
    norm = f"format=yuv420p,fps={F},settb=AVTB"
    grafo = (f"[0:v]{m.filtro(sosten[3], na)},{norm}[a];"
             f"[1:v]{m.filtro(cierre[3], nb)},{norm}[b];"
             f"[2:v]loop=loop=-1:size=1,scale=1920:1080,setsar=1,fps={F},trim=end_frame={nc},{norm}[c];"
             f"[a][b]xfade=transition=fade:duration={D}:offset={(b0 - a0) / F}[ab];"
             f"[ab][c]xfade=transition=fade:duration={D}:offset={(c0 - a0) / F},"
             f"fade=t=out:st={(fin - a0) / F - 1.0}:d=1.0,format=yuv420p[v]")
    segmentos.append(segmento("f_cola", grafo, [m.MEDIA / sosten[2], m.MEDIA / cierre[2], tarjeta]))

    indice = m.SEG / "lista_final.txt"
    indice.write_text("".join(f"file '{s.name}'\n" for s in segmentos), encoding="utf-8")
    m.ffmpeg("-f", "concat", "-safe", "0", "-i", str(indice), "-i", m.AUDIO, "-map", "0:v", "-map", "1:a",
             "-c:v", "copy", "-af", "apad", "-c:a", "aac", "-b:a", "192k", "-t", str(FIN),
             "-movflags", "+faststart", str(SALIDA))
    print("LISTO", SALIDA.name)


if __name__ == "__main__":
    main(*sys.argv[1:2])
