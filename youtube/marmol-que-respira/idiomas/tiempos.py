"""letra.srt a partir del primer segundo de cada verso en letra/transcripcion.json."""
import json, sys
from pathlib import Path
B = Path(__file__).parent
sys.path.insert(0, str(B.parents[2] / "skills" / "youtube-publicar" / "scripts"))
from idiomas import escribe_srt, revisa

INICIOS = [31.9, 35.9, 39.9, 43.4, 50.3, 54.0, 57.4, 60.9, 64.9, 71.9, 78.1, 81.8, 85.4, 90.1, 99.0, 104.1, 107.6, 111.5,
           114.6, 118.2, 121.9, 125.8, 129.4, 136.4, 142.4, 146.0, 149.6, 154.7, 175.1, 179.2, 182.6, 186.6,
           190.1, 193.1, 197.2, 200.2, 205.4, 211.4, 219.5, 224.4, 235.6]
w = json.load(open(B.parent / "letra" / "transcripcion.json", encoding="utf-8"))
versos = (B / "letra.es.txt").read_text(encoding="utf-8").strip().split("\n")
if len(versos) == 40:  # el verso final se canta en dos veces
    versos[-1:] = ["Mármol que perdura,", "mármol que perdura..."]
    (B / "letra.es.txt").write_text("\n".join(versos) + "\n", encoding="utf-8")
assert len(versos) == len(INICIOS)
cues = []
for i, (a, x) in enumerate(zip(INICIOS, versos)):
    sig = INICIOS[i + 1] if i + 1 < len(INICIOS) else 240
    fin = max(p["e"] for p in w if a - 0.8 <= p["s"] < sig - 0.3)
    cues.append((a, min(sig - 0.05, fin + 0.8), x))
revisa(cues)
escribe_srt(B / "letra.srt", cues)
for a, b, x in cues:
    print(f"{a:6.1f} {b - a:4.1f} {x}")
