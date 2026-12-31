"""Genera con FLUX Klein (OpenRouter) las imagenes pendientes de scenes_resto.json.

  python generar_flux.py carpeta_salida [id ...]

Reanudable: solo hace los PNG que faltan (16:9, escalados a 1920x1080). Imprime el costo de cada una.
"""
import base64, json, os, subprocess, sys, tempfile, time, urllib.error, urllib.request
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent))
from imagen_openrouter import clave  # noqa: E402

cfg = json.loads((AQUI / os.environ.get("ESCENAS", "scenes_resto.json")).read_text(encoding="utf-8"))
out = Path(sys.argv[1])
solo = sys.argv[2:]
total, fallas = 0.0, []
for s in cfg["scenes"]:
    dst = out / f"{s['id']}.png"
    if dst.exists() or (solo and s["id"] not in solo):
        continue
    cuerpo = {"model": "black-forest-labs/flux-3-image-klein", "prompt": s.get("style", cfg.get("style", "")) + s["prompt"],
              "aspect_ratio": "16:9", "resolution": "2K", "seed": s["seed"]}
    pedido = urllib.request.Request("https://openrouter.ai/api/v1/images", data=json.dumps(cuerpo).encode(),
                                    headers={"Authorization": "Bearer " + clave(), "Content-Type": "application/json"})
    for intento in (1, 2, 3):
        try:
            with urllib.request.urlopen(pedido, timeout=240) as r:
                res = json.load(r)
            crudo = Path(tempfile.gettempdir()) / f"flux_{s['id']}"
            crudo.write_bytes(base64.b64decode(res["data"][0]["b64_json"]))
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(crudo), "-vf",
                            "scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080",
                            str(dst)], check=True, timeout=120)
            costo = res.get("usage", {}).get("cost") or 0
            total += costo
            print(f"{s['id']}: costo USD {costo}", flush=True)
            break
        except urllib.error.HTTPError as e:
            print(f"{s['id']} intento {intento}: HTTP {e.code} {e.read().decode(errors='replace')[:400]}", flush=True)
        except Exception as e:
            print(f"{s['id']} intento {intento}: {e}", flush=True)
        time.sleep(10)
    else:
        fallas.append(s["id"])
print(f"TOTAL USD {total:.4f} | FALLAS: {fallas}", flush=True)
