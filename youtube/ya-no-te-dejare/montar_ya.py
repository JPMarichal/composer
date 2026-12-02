"""Montaje de «Ya no te dejaré»: portada + 51 clips + tarjeta final, con el audio maestro.
SIN subtítulos grabados (decisión del autor 2026-12-02): la letra va solo en .srt aparte.
Uso: python montar_ya.py [--prueba]   -> entrega/ya-no-te-dejare.mp4
"""
import json, os, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
AUDIO = r"P:\Canciones\audio\wav\love\Ya no te dejaré.wav"
FADE = 0.5          # disolvencia entre tomas (s)
TARJETA = 14.0      # duración de la tarjeta final (s)
CLIP = 5.04         # duración real de cada clip

tabla = json.load(open(os.path.join(AQUI, "tabla.json"), encoding="utf-8"))
tiempos = [r["t"] for r in tabla]            # 53 filas: 00 portada ... 52 tarjeta
ids = [r["id"] for r in tabla]
fin = tiempos[-1] + TARJETA

# Excepciones decididas al revisar los clips
USAR_HASTA = {"49_cena_de_dos": 3.5}          # al final las caras se mezclan: solo los primeros 3,5 s, estirados

entradas, filtros, etiquetas = [], [], []
for i, (t, id_) in enumerate(zip(tiempos, ids)):
    inicio = max(0.0, t - FADE) if i else 0.0
    siguiente = tiempos[i + 1] if i + 1 < len(tiempos) else fin
    largo = siguiente - inicio                 # lo que debe durar esta entrada
    if id_ == "00_portada":
        entradas += ["-loop", "1", "-t", f"{largo:.3f}", "-i", os.path.join(AQUI, "portada", "portada_1920x1080.png")]
        f = f"[{i}:v]scale=1920:1080,fps=24,format=yuv420p,setsar=1[v{i}]"
    elif id_ == "52_cierre":
        entradas += ["-loop", "1", "-t", f"{largo:.3f}", "-i", os.path.join(AQUI, "portada", "tarjeta_final.png")]
        f = f"[{i}:v]scale=1920:1080,fps=24,format=yuv420p,setsar=1[v{i}]"
    else:
        entradas += ["-i", os.path.join(AQUI, "clips", id_ + ".mp4")]
        util = USAR_HASTA.get(id_, CLIP)
        factor = max(1.0, largo / util)
        f = (f"[{i}:v]trim=0:{util:.3f},setpts=(PTS-STARTPTS)*{factor:.4f},fps=24,"
             f"trim=0:{largo:.3f},setpts=PTS-STARTPTS,scale=1920:1080,format=yuv420p,setsar=1[v{i}]")
    filtros.append(f)
    etiquetas.append((f"v{i}", inicio))

# Cadena de disolvencias
actual = etiquetas[0][0]
for i in range(1, len(etiquetas)):
    nombre, inicio = etiquetas[i]
    sal = f"x{i}"
    filtros.append(f"[{actual}][{nombre}]xfade=transition=fade:duration={FADE}:offset={inicio:.3f}[{sal}]")
    actual = sal

entradas += ["-i", AUDIO]
audio_idx = len(tiempos)
filtros.append(f"[{audio_idx}:a]apad,atrim=0:{fin:.3f},afade=t=out:st={fin-1.5:.3f}:d=1.5[a]")

script = os.path.join(AQUI, "_trabajo_montaje.filter")
open(script, "w", encoding="utf-8").write(";\n".join(filtros))
os.makedirs(os.path.join(AQUI, "entrega"), exist_ok=True)
salida = os.path.join(AQUI, "entrega", "ya-no-te-dejare.mp4")
cmd = ["ffmpeg", "-y", "-v", "error", "-stats", *entradas, "-/filter_complex", script,
       "-map", f"[{actual}]", "-map", "[a]", "-c:v", "libx264", "-crf", "18", "-preset", "medium",
       "-pix_fmt", "yuv420p", "-r", "24", "-c:a", "aac", "-b:a", "256k", "-t", f"{fin:.3f}", "-movflags", "+faststart", salida]
print("duración prevista", round(fin, 1), "s;", len(tiempos), "entradas")
sys.exit(subprocess.call(cmd))
