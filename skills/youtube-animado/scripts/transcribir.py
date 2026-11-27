"""Transcribe el audio con marcas por palabra para contrastar los tiempos de la letra.

Uso:  D:\\myapps\\audio-venv\\Scripts\\python.exe transcribir.py "<audio>" <salida.json> [modelo]
"""
import json
import sys
from pathlib import Path

import stable_whisper

audio, salida = sys.argv[1], Path(sys.argv[2])
modelo = stable_whisper.load_model(sys.argv[3] if len(sys.argv) > 3 else "medium", device="cpu")
r = modelo.transcribe(audio, language="es", condition_on_previous_text=False, verbose=None)
palabras = [{"s": round(w.start, 2), "e": round(w.end, 2), "w": w.word.strip()} for s in r.segments for w in s.words]
salida.write_text(json.dumps(palabras, ensure_ascii=False), encoding="utf-8")
linea = []
for p in palabras + [None]:
    if linea and (p is None or p["s"] - linea[-1]["e"] > 0.7 or len(linea) >= 8):
        print(f"{linea[0]['s']:7.2f} {linea[-1]['e']:7.2f}  " + " ".join(x["w"] for x in linea))
        linea = []
    if p:
        linea.append(p)
