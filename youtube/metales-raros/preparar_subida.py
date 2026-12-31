"""Arma P:/.../metales-raros/subida: copias numeradas, album completo (sin tarjetas intermedias) y capitulos."""
import csv, shutil, subprocess, sys, time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
R = Path("P:/Canciones/video/metales-raros")
V, S = R / "clips/videos", R / "subida"
S.mkdir(exist_ok=True)
filas = sorted(csv.DictReader(open(AQUI / "fichas.csv", encoding="utf-8-sig")), key=lambda f: int(f["numero"]))

def corre_montaje():
    q = "Get-CimInstance Win32_Process | ? { $_.Name -eq 'python.exe' -and $_.CommandLine -match 'montar' }"
    return bool(subprocess.run(["powershell", "-NoProfile", "-Command", q], capture_output=True, text=True).stdout.strip())

while not all((V / f["archivo_mp4"]).exists() for f in filas) or corre_montaje():
    time.sleep(30)
print("montaje completo", time.strftime("%H:%M"), flush=True)

def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)]))

lista, caps, t = [], [], 0.0
for i, f in enumerate(filas):
    nombre = f["archivo_mp4"].split("_")[0].capitalize()
    src, dst = V / f["archivo_mp4"], S / f"{int(f['numero']):02d} - {nombre}.mp4"
    if not dst.exists() or dst.stat().st_size != src.stat().st_size:
        shutil.copyfile(src, dst)
    d = dur(src)
    cola = 20 if nombre in ("Cerium", "Europium", "Gallium") else 12
    fin = d if i == len(filas) - 1 else d - cola
    lista.append(f"file '{src.as_posix()}'\noutpoint {fin:.3f}")
    s = int(t)
    caps.append(f"{s // 3600}:{s % 3600 // 60:02d}:{s % 60:02d} {nombre}" if s >= 3600 else f"{s // 60}:{s % 60:02d} {nombre}")
    t += fin
    print("copiado", dst.name, flush=True)
(S / "capitulos.txt").write_text("\n".join(caps) + "\n", encoding="utf-8")
(S / "lista.txt").write_text("\n".join(lista) + "\n", encoding="utf-8")
album = S / "00 - Metales Raros - album completo.mp4"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(S / "lista.txt"),
                "-c", "copy", "-movflags", "+faststart", str(album)], check=True)
r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(album), "-f", "null", "-"], capture_output=True, text=True)
print("album", round(dur(album)), "s; esperado", round(t), "; errores:", r.stderr[:600] or "ninguno", time.strftime("%H:%M"))
