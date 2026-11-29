"""Montaje directo de un video musical (clips + cuadros fijos) con ffmpeg, a partir de proyecto.json.

Uso:  python montar.py <carpeta-del-video>/proyecto.json [--salida DIR] [--trabajo DIR] [--sin-letra]

Genera <salida>/<nombre>_sin_letra.mp4 y <salida>/<nombre>_final.mp4 (letra integrada).
Es reanudable: cada plano queda en <trabajo>/ y solo se rehace si cambia su receta o su fuente.
Formato de proyecto.json: references/proyecto.md
"""
import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

BASE = "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,setsar=1"


def ffmpeg(*args, cwd=None):
    subprocess.run(["ffmpeg", "-y", "-v", "error", *map(str, args)], check=True, cwd=cwd)


def duracion(ruta):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(ruta)],
                       check=True, capture_output=True, text=True)
    return float(r.stdout.strip())


def filtro(plano, n, fps):
    """Cadena de ffmpeg que convierte la fuente del plano en exactamente n cuadros."""
    if "zoom" in plano:
        a, b = plano["zoom"]
        # se amplia antes de zoompan para que el movimiento no tiemble
        return (f"scale=5760:3240:force_original_aspect_ratio=increase,crop=5760:3240,"
                f"zoompan=z='{a}+({b}-{a})*on/{max(n - 1, 1)}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':"
                f"d={n}:s=1920x1080:fps={fps},setsar=1")
    if plano.get("fijo"):
        return f"loop=loop=-1:size=1,fps={fps},{BASE},trim=end_frame={n}"
    if "estirar" in plano:  # usa solo los primeros segundos del clip, estirados a lo que dura el plano
        usa = plano["estirar"]
        factor = (n / fps) / usa
        if plano.get("suave"):  # camara lenta con cuadros intermedios calculados, sin tirones
            ritmo = (f"minterpolate=fps={fps}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,"
                     f"tpad=stop_mode=clone:stop={fps}")
        else:
            ritmo = f"fps={fps},tpad=stop_mode=clone:stop=3"
        return (f"{BASE},trim=duration={usa},setpts={factor:.5f}*(PTS-STARTPTS),"
                f"{ritmo},trim=end_frame={n}")
    desde = plano.get("desde", 0)
    return (f"trim=start={desde},setpts=PTS-STARTPTS,fps={fps},{BASE},"
            f"tpad=stop_mode=clone:stop={n},trim=end_frame={n}")


def codificar(destino, entradas, grafo, fps):
    temporal = destino.with_suffix(".tmp.mp4")
    args = []
    for e in entradas:
        args += ["-i", e]
    ffmpeg(*args, "-filter_complex", grafo, "-map", "[v]", "-an", "-c:v", "libx264",
           "-preset", "medium", "-crf", "19", "-r", fps, temporal)
    temporal.replace(destino)


def agrupar(planos):
    """Los planos unidos por un fundido se codifican juntos; el resto, de uno en uno."""
    grupos = []
    for p in planos:
        if p.get("fundido") and grupos:
            grupos[-1].append(p)
        else:
            grupos.append([p])
    return grupos


def segmentos_de(proyecto, raiz, trabajo):
    fps = proyecto.get("fps", 24)
    planos = proyecto["planos"]
    fin = proyecto["fin"]
    tiempos = [p["t"] for p in planos] + [fin]
    assert tiempos[0] == 0, "el primer plano debe empezar en 0"
    assert all(b > a for a, b in zip(tiempos, tiempos[1:])), "tiempos fuera de orden"
    faltan = [p["fuente"] for p in planos if not (raiz / p["fuente"]).is_file()]
    assert not faltan, f"faltan fuentes: {faltan}"
    cuadros = [round(t * fps) for t in tiempos]

    resultado, i = [], 0
    for numero, grupo in enumerate(agrupar(planos)):
        a0 = cuadros[i]
        entradas = [raiz / p["fuente"] for p in grupo]
        partes, largos = [], []
        for k, p in enumerate(grupo):
            n = cuadros[i + k + 1] - cuadros[i + k]
            if k + 1 < len(grupo):
                n += round(grupo[k + 1]["fundido"] * fps)  # material extra para fundir con el siguiente
            largos.append(n)
            es_clip = "zoom" not in p and not p.get("fijo")
            if es_clip and "estirar" not in p:
                disponible = duracion(entradas[k]) - p.get("desde", 0)
                if n / fps > disponible + 0.1:
                    print(f"aviso: {p['fuente']} dura {disponible:.2f} s y el plano {n / fps:.2f} s; "
                          "se sostiene el ultimo cuadro")
        ultimo = i + len(grupo) == len(planos)
        salida_fundido = proyecto.get("fundido_salida", 1.0) if ultimo else 0
        entrada_fundido = proyecto.get("fundido_entrada", 0) if i == 0 else 0
        total = (cuadros[i + len(grupo)] - a0) / fps
        for k, p in enumerate(grupo):
            cadena = f"[{k}:v]{filtro(p, largos[k], fps)}"
            if len(grupo) > 1:
                cadena += f",format=yuv420p,fps={fps},settb=AVTB[s{k}]"
                partes.append(cadena)
        if len(grupo) > 1:
            previo = "s0"
            for k in range(1, len(grupo)):
                corte = (cuadros[i + k] - a0) / fps
                partes.append(f"[{previo}][s{k}]xfade=transition=fade:duration={grupo[k]['fundido']}:"
                              f"offset={corte}[x{k}]")
                previo = f"x{k}"
            cierre = f"[{previo}]"
        else:
            cierre = f"[0:v]{filtro(grupo[0], largos[0], fps)},"
        efectos = []
        if entrada_fundido:
            efectos.append(f"fade=t=in:d={entrada_fundido}")
        if salida_fundido:
            efectos.append(f"fade=t=out:st={total - salida_fundido}:d={salida_fundido}")
        efectos.append("format=yuv420p")
        grafo = ";".join(partes + [cierre + ",".join(efectos) + "[v]"])
        h = hashlib.sha1(f"{fps}|{grafo}".encode())
        for e in entradas:
            h.update(e.read_bytes())
        destino = trabajo / f"{numero:03d}_{h.hexdigest()[:10]}.mp4"
        if not destino.exists():
            codificar(destino, entradas, grafo, fps)
            print("plano", numero, grupo[0]["fuente"], flush=True)
        resultado.append(destino)
        i += len(grupo)
    return resultado


def segmentos_por_pares(proyecto, raiz, trabajo):
    """Disolvencia entre TODAS las tomas con poca memoria: cada plano se codifica solo y cada fundido, de dos en dos.

    Se activa con "transiciones": "pares". La disolvencia empieza en el segundo `t` del plano que entra.
    """
    fps = proyecto.get("fps", 24)
    planos = proyecto["planos"]
    fin = proyecto["fin"]
    tiempos = [p["t"] for p in planos] + [fin]
    assert tiempos[0] == 0, "el primer plano debe empezar en 0"
    assert all(b > a for a, b in zip(tiempos, tiempos[1:])), "tiempos fuera de orden"
    faltan = [p["fuente"] for p in planos if not (raiz / p["fuente"]).is_file()]
    assert not faltan, f"faltan fuentes: {faltan}"
    cuadros = [round(t * fps) for t in tiempos]
    entrada = [round(p.get("fundido", 0) * fps) if i else 0 for i, p in enumerate(planos)]

    def clave(texto, *archivos):
        h = hashlib.sha1(texto.encode())
        for a in archivos:
            h.update(a.read_bytes())
        return h.hexdigest()[:10]

    bases = []
    for i, p in enumerate(planos):
        n = cuadros[i + 1] - cuadros[i]
        assert entrada[i] < n, f"fundido mas largo que el plano: {p['fuente']}"
        largo = n + (entrada[i + 1] if i + 1 < len(planos) else 0)
        fuente = raiz / p["fuente"]
        cadena = f"[0:v]{filtro(p, largo, fps)},format=yuv420p[v]"
        destino = trabajo / f"base{i:03d}_{clave(f'{fps}|{cadena}', fuente)}.mp4"
        if not destino.exists():
            temporal = destino.with_suffix(".tmp.mp4")
            ffmpeg("-i", fuente, "-filter_complex", cadena, "-map", "[v]", "-an", "-c:v", "libx264",
                   "-preset", "fast", "-crf", "12", "-r", fps, temporal)
            temporal.replace(destino)
            print("toma", i, p["fuente"], flush=True)
        bases.append(destino)

    resultado = []
    for i, p in enumerate(planos):
        n = cuadros[i + 1] - cuadros[i]
        if entrada[i]:
            previo = cuadros[i] - cuadros[i - 1]
            f = entrada[i]
            grafo = (f"[0:v]trim=start_frame={previo}:end_frame={previo + f},setpts=PTS-STARTPTS,settb=AVTB[a];"
                     f"[1:v]trim=end_frame={f},setpts=PTS-STARTPTS,settb=AVTB[b];"
                     f"[a][b]xfade=transition=fade:duration={f / fps}:offset=0,trim=end_frame={f},format=yuv420p[v]")
            # el ultimo cuadro de xfade puede faltar: se completa con el plano que entra
            grafo = grafo.replace(f",trim=end_frame={f},format", f",tpad=stop_mode=clone:stop=2,trim=end_frame={f},format")
            destino = trabajo / f"trans{i:03d}_{clave(grafo, bases[i - 1], bases[i])}.mp4"
            if not destino.exists():
                codificar(destino, [bases[i - 1], bases[i]], grafo, fps)
            resultado.append(destino)
        efectos = [f"trim=start_frame={entrada[i]}:end_frame={n}", "setpts=PTS-STARTPTS"]
        if i == len(planos) - 1 and proyecto.get("fundido_salida", 1.0):
            salida = proyecto.get("fundido_salida", 1.0)
            efectos.append(f"fade=t=out:st={(n - entrada[i]) / fps - salida}:d={salida}")
        grafo = f"[0:v]{','.join(efectos)},format=yuv420p[v]"
        destino = trabajo / f"cuerpo{i:03d}_{clave(grafo, bases[i])}.mp4"
        if not destino.exists():
            codificar(destino, [bases[i]], grafo, fps)
        resultado.append(destino)
    return resultado


def leer_srt(ruta):
    def segundos(marca):
        h, m, s = marca.replace(",", ".").split(":")
        return int(h) * 3600 + int(m) * 60 + float(s)

    lineas = []
    for bloque in re.split(r"\n\s*\n", ruta.read_text(encoding="utf-8-sig").strip()):
        renglones = bloque.strip().splitlines()
        k = next(i for i, r in enumerate(renglones) if "-->" in r)
        a, b = (segundos(x.strip()) for x in renglones[k].split("-->"))
        texto = r"\N".join(renglones[k + 1:]).strip()
        if texto:
            lineas.append((a, b, texto))
    for (a, b, t), (c, _, _) in zip(lineas, lineas[1:] + [(float("inf"), 0, "")]):
        assert a < b <= c + 1e-9, f"traslape o tiempo invalido en: {t!r}"
    return lineas


def reloj(t):
    cs = round(t * 100)
    h, cs = divmod(cs, 360000)
    m, cs = divmod(cs, 6000)
    s, cs = divmod(cs, 100)
    return f"{h}:{m:02d}:{s:02d}.{cs:02d}"


def escribir_ass(lineas, destino, estilo):
    """Mismo aspecto que los titulos de Resolve: blanca, negrita, sombra, 38 % bajo el centro."""
    fuente = estilo.get("fuente", "Arial")
    tamano = estilo.get("tamano", 68)
    y = estilo.get("y", 950)
    cabecera = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Letra,{fuente},{tamano},&H00FFFFFF,&H00FFFFFF,&H00000000,&H33000000,-1,0,0,0,100,100,0,0,1,0,3,5,60,60,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    # el punto final y las comas de cierre no se muestran en pantalla
    eventos = [f"Dialogue: 0,{reloj(a)},{reloj(b)},Letra,,0,0,0,,{{\\pos(960,{y})}}{t.rstrip(',.')}"
               for a, b, t in lineas]
    destino.write_text(cabecera + "\n".join(eventos) + "\n", encoding="utf-8-sig")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("proyecto", type=Path)
    ap.add_argument("--salida", type=Path, help="carpeta de los videos (por defecto, entrega/)")
    ap.add_argument("--trabajo", type=Path, help="carpeta de planos intermedios (por defecto, _trabajo/)")
    ap.add_argument("--sin-letra", action="store_true", help="solo el montaje, sin integrar la letra")
    args = ap.parse_args()

    ruta = args.proyecto.resolve()
    raiz = ruta.parent
    proyecto = json.loads(ruta.read_text(encoding="utf-8"))
    nombre = proyecto["nombre"]
    salida = (args.salida or raiz / proyecto.get("salida", "entrega")).resolve()
    trabajo = (args.trabajo or raiz / proyecto.get("trabajo", "_trabajo")).resolve()
    salida.mkdir(parents=True, exist_ok=True)
    trabajo.mkdir(parents=True, exist_ok=True)
    audio = Path(proyecto["audio"])
    audio = audio if audio.is_absolute() else raiz / audio
    assert audio.is_file(), f"no esta el audio: {audio}"
    letra = None
    if not args.sin_letra:
        assert proyecto.get("letra"), "falta 'letra' en el proyecto (es estandar del canal); o usa --sin-letra"
        letra = leer_srt(raiz / proyecto["letra"])  # se valida antes de codificar
        assert letra[-1][1] <= proyecto["fin"], "la letra termina despues del video"

    # cuadros que salen de un clip (p. ej. sostener el ultimo)
    for c in proyecto.get("cuadros", []):
        origen, destino = raiz / c["de"], raiz / c["archivo"]
        if destino.exists():
            continue
        if c["donde"] == "inicio":
            ffmpeg("-i", origen, "-frames:v", "1", "-update", "1", destino)
        else:
            ffmpeg("-sseof", "-0.2", "-i", origen, "-update", "1", destino)

    armar = segmentos_por_pares if proyecto.get("transiciones") == "pares" else segmentos_de
    segmentos = armar(proyecto, raiz, trabajo)
    indice = trabajo / "lista.txt"
    indice.write_text("".join(f"file '{s.name}'\n" for s in segmentos), encoding="utf-8")
    sin_letra = salida / f"{nombre}_sin_letra.mp4"
    ffmpeg("-f", "concat", "-safe", "0", "-i", indice, "-i", audio, "-map", "0:v", "-map", "1:a",
           "-c:v", "copy", "-af", "apad", "-c:a", "aac", "-b:a", "192k", "-t", proyecto["fin"],
           "-movflags", "+faststart", sin_letra)
    print("LISTO", sin_letra)
    if letra is None:
        return

    ass = trabajo / "letra.ass"
    escribir_ass(letra, ass, proyecto.get("estilo_letra", {}))
    temporal = salida / f"{nombre}_final.tmp.mp4"
    # ruta relativa: el filtro ass no admite bien los dos puntos de las rutas de Windows
    ffmpeg("-i", sin_letra, "-vf", f"ass={ass.name}", "-c:v", "libx264", "-preset", "medium", "-crf", "17",
           "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", temporal, cwd=trabajo)
    final = salida / f"{nombre}_final.mp4"
    temporal.replace(final)
    shutil.copyfile(raiz / proyecto["letra"], salida / f"{nombre}.es.srt")
    print(f"LISTO {final} ({duracion(final):.2f} s, {len(letra)} lineas de letra)")


if __name__ == "__main__":
    sys.exit(main())
