"""Ciclo, montaje y verificacion de cada pieza de scenes_resto.json que ya tenga su animacion.

  python montar_resto.py

Reanudable: se salta los ciclos y videos ya hechos y verificados.
"""
import json, os, subprocess, sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CLIPS = Path("P:/Canciones/video/metales-raros/clips")
AUDIO = Path("P:/Canciones/audio/bksuno/_Rare_Metals")
cfg = json.loads((AQUI / "scenes_resto.json").read_text(encoding="utf-8"))

if os.name == "nt":  # prioridad baja (la heredan python y ffmpeg): el navegador sigue respondiendo
    import ctypes
    ctypes.windll.kernel32.GetCurrentProcess.restype = ctypes.c_void_p
    ctypes.windll.kernel32.SetPriorityClass(ctypes.c_void_p(ctypes.windll.kernel32.GetCurrentProcess()), 0x4000)


def correr(*args, limite):
    subprocess.run([str(a) for a in args], cwd=AQUI, check=True, timeout=limite)


def revisar(f):
    """Decodifica todo el archivo; cualquier error (aunque ffmpeg salga con 0) lo descarta."""
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-f", "null", "-"], capture_output=True, text=True, timeout=900)
    if r.returncode or r.stderr.strip():
        f.unlink()
        raise subprocess.CalledProcessError(1, f"revision de {f.name}")


for s in cfg["scenes"]:
    i = s["id"]
    clip = CLIPS / "animaciones" / f"{i}_videoexpress.mp4"
    video = CLIPS / "videos" / f"{i}_v1.mp4"
    if not clip.exists() or video.exists():
        continue
    ciclo = CLIPS / "ciclos" / f"{i}_bucle.mp4"
    try:
        if not ciclo.exists():
            tmp = ciclo.with_name(f"{i}_parcial.mp4")
            correr(sys.executable, "bucle.py", clip, tmp, 2, "--vaiven", limite=1200)
            revisar(tmp)
            os.replace(tmp, ciclo)
        tmp = CLIPS / "parcial" / video.name  # mismo nombre: montar.py lo usa para miniatura y capas
        tmp.parent.mkdir(exist_ok=True)
        correr(sys.executable, "montar.py", ciclo, AUDIO / f"{s['audio']}.wav", s["titulo"],
               "" if s["numero"] is None else s["numero"], tmp, limite=2400)
        revisar(tmp)
        os.replace(tmp, video)
        print(f"VERIFICADO {i}", flush=True)
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as e:
        print(f"FALLO {i}: {e}", flush=True)
