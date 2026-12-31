"""Genera las imagenes pendientes de scenes_resto.json con limite de tiempo por imagen.

  python generar_resto.py carpeta_salida

Reanudable: solo hace los PNG que faltan. Si una imagen se atora (ComfyUI pierde el pedido),
se corta a los 15 minutos y se reintenta hasta 3 veces.
"""
import glob, json, os, shutil, subprocess, sys, time

here = os.path.dirname(os.path.abspath(__file__))
gen = os.path.join(here, "..", "..", "skills", "spotify-canvas", "scripts", "gen.py")
cfg = json.load(open(os.path.join(here, "scenes_resto.json"), encoding="utf-8"))
out = sys.argv[1]
comfy_out = os.environ.get("COMFY_OUTPUT", r"D:\ComfyUI\output")
fallas = []
for s in cfg["scenes"]:
    dst = os.path.join(out, s["id"] + ".png")
    if os.path.exists(dst):
        continue
    for intento in (1, 2, 3):
        t0 = time.time()
        try:
            r = subprocess.run([sys.executable, gen, "image", "--prompt", cfg.get("style", "") + s["prompt"],
                                "--seed", str(s["seed"]), "--width", str(cfg["width"]), "--height", str(cfg["height"]),
                                "--prefix", "c2_" + s["id"]], capture_output=True, text=True, timeout=900)
            if r.returncode:
                raise RuntimeError((r.stdout + r.stderr)[-500:])
            nueva = max(glob.glob(os.path.join(comfy_out, "c2_" + s["id"] + "_*.png")), key=os.path.getmtime)
            shutil.copy(nueva, dst)
            print(f"{time.strftime('%H:%M')} {s['id']}: {time.time() - t0:.0f} s", flush=True)
            break
        except Exception as e:
            print(f"{time.strftime('%H:%M')} {s['id']} intento {intento}: {e}", flush=True)
            time.sleep(30)
    else:
        fallas.append(s["id"])
print("FALLAS:", fallas, flush=True)
