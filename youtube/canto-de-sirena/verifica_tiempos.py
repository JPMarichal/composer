"""Transcribe el audio con marcas por palabra para contrastar los tiempos de los subtitulos.

Uso:  D:\\myapps\\audio-venv\\Scripts\\python.exe verifica_tiempos.py   -> transcripcion.json
"""
import json
from pathlib import Path

import stable_whisper

AQUI = Path(__file__).parent
AUDIO = r"P:\Canciones\audio\mp3\canto de sirena.mp3"

modelo = stable_whisper.load_model("medium", device="cpu")
r = modelo.transcribe(AUDIO, language="es", condition_on_previous_text=False, verbose=None)
palabras = [{"s": round(w.start, 2), "e": round(w.end, 2), "w": w.word.strip()} for s in r.segments for w in s.words]
(AQUI / "transcripcion.json").write_text(json.dumps(palabras, ensure_ascii=False), encoding="utf-8")
linea, ini = [], None
for p in palabras:
    if linea and (p["s"] - linea[-1]["e"] > 0.7 or len(linea) >= 8):
        print(f"{linea[0]['s']:7.2f} {linea[-1]['e']:7.2f}  " + " ".join(x["w"] for x in linea))
        linea = []
    linea.append(p)
if linea:
    print(f"{linea[0]['s']:7.2f} {linea[-1]['e']:7.2f}  " + " ".join(x["w"] for x in linea))
