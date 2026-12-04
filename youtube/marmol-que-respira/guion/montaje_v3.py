"""Arma proyecto_v3.json (cortes al empezar compás) y la transición del brazo. No toca el primer montaje.

Uso (desde la carpeta del video): python guion/montaje_v3.py
     python ../../skills/youtube-animado/scripts/montar.py proyecto_v3.json --sin-letra
"""
import json
import subprocess
from pathlib import Path

R = Path(__file__).resolve().parent.parent
FPS, COMPAS, APOYO = 24, 240 / 134, 32.6  # 134 bpm; primer apoyo del verso 1


def compas(t):
    return round(APOYO + round((t - APOYO) / COMPAS) * COMPAS, 3)


def ff(*a):
    subprocess.run(["ffmpeg", "-y", "-v", "error", *map(str, a)], check=True)


def brazo(dur):
    """La cámara baja por el brazo mientras el estudio se vuelve columnata."""
    n = round(dur * FPS)
    pan = (f"scale=5760:3240:force_original_aspect_ratio=increase,crop=5760:3240,"
           f"zoompan=z=1.35:x='iw/2-iw/zoom/2':y='(ih-ih/zoom)*(0.5-0.5*cos(PI*on/{n - 1}))':"
           f"d={n}:s=1920x1080:fps={FPS},setsar=1,format=yuv420p,settb=AVTB")
    v = R / "pruebas" / "tomas_v3"
    ff("-i", v / "brazo_cae1.jpg", "-i", v / "brazo_cae1_col.jpg", "-filter_complex",
       f"[0:v]{pan}[a];[1:v]{pan}[b];[a][b]xfade=transition=fade:duration={dur * .4:.3f}:offset={dur * .3:.3f}[v]",
       "-map", "[v]", "-frames:v", n, "-c:v", "libx264", "-crf", "14", R / "media" / "v3" / "brazo.mp4")


V, T, S = "media/v3/", "media/", "pruebas/tomas_v3/"
IN, OUT = [1.0, 1.08], [1.08, 1.0]
# (segundo del guion, fuente, opciones)
TOMAS = [
    (0, "portada_v3/portada_1920x1080.png", {"fijo": True}),
    (3, S + "02_lienzo.jpg", {"zoom": IN, "fundido": 0.6}),
    (9, V + "v03_sin_rostro.mp4", {}),
    (14, V + "v04.mp4", {}),
    (18, V + "v05.mp4", {"fundido": 1.2}),
    (25, V + "v06.mp4", {}),
    (32, V + "v07.mp4", {"estirar": 3.0}),
    (36, V + "v08.mp4", {}),
    (40, V + "brazo.mp4", {"fundido": 0.5}),
    (43, T + "t10.jpg", {"zoom": IN}),
    (47, V + "v10.mp4", {}),
    (50, V + "v11.mp4", {}),
    (54, V + "v12.mp4", {}),
    (57, V + "v13.mp4", {}),
    (61, T + "t14.jpg", {"zoom": OUT}),
    (65, V + "v15.mp4", {}),
    (72, V + "v16.mp4", {"estirar": 5.0, "suave": True}),
    (79, T + "t17.mp4", {}),
    (82, T + "t18.mp4", {}),
    (86, V + "v19.mp4", {"estirar": 2.6}),
    (89, V + "v20.mp4", {}),
    (94, V + "v21.mp4", {}),
    (99, V + "v22_vaiven.mp4", {"estirar": 3.1}),
    (104, V + "v23.mp4", {}),
    (109, T + "t23.mp4", {}),
    (113, S + "r24_manos.jpg", {"zoom": IN}),
    (116, T + "t25.mp4", {}),
    (120, T + "t26.mp4", {}),
    (122, T + "t27.mp4", {}),
    (127, T + "t28.mp4", {}),
    (133, T + "t32.mp4", {}),
    (138, T + "t33.mp4", {}),
    (143, V + "mural_giro_lento.mp4", {}),
    (148.5, V + "mural_avanza.mp4", {}),
    (154, T + "t34.jpg", {"zoom": IN}),
    (159, V + "v33.mp4", {}),
    (164, T + "t11.jpg", {"zoom": IN}),
    (170, T + "t47.mp4", {}),
    (175, V + "v35.mp4", {"estirar": 5.0, "suave": True}),
    (181, V + "v36.mp4", {"estirar": 5.0, "suave": True}),
    (187, V + "v37.mp4", {"estirar": 5.0, "suave": True}),
    (193.5, T + "t42.mp4", {}),
    (198, T + "t43.mp4", {"estirar": 5.0, "suave": True}),
    (205, V + "v40.mp4", {}),
    (210, S + "oleo_1.jpg", {"zoom": OUT, "fundido": 1.0}),
    (220, V + "v42.mp4", {"estirar": 5.0, "suave": True}),
    (228, V + "v43.mp4", {}),
    (232.5, V + "v43_fin.jpg", {"zoom": [1.0, 1.05]}),
    (239, "portada_v3b/tarjeta_final.png", {"fijo": True, "fundido": 1.5}),
]


def main():
    planos = [{"t": 0 if i == 0 else (t if i == 1 else compas(t)), "fuente": f, **op}
              for i, (t, f, op) in enumerate(TOMAS)]
    i = next(k for k, p in enumerate(planos) if p["fuente"].endswith("brazo.mp4"))
    brazo(planos[i + 1]["t"] - planos[i]["t"] + planos[i + 1].get("fundido", 0))
    ff("-sseof", "-0.1", "-i", R / V / "v43.mp4", "-update", "1", "-q:v", "2", R / V / "v43_fin.jpg")
    base = json.loads((R / "proyecto.json").read_text(encoding="utf-8"))
    for k in ("transiciones", "letra"):
        base.pop(k, None)
    base.update(nombre="marmol_que_respira_v3", salida="entrega_v3", trabajo="_trabajo_v3", planos=planos)
    (R / "proyecto_v3.json").write_text(json.dumps(base, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(planos), "planos")


if __name__ == "__main__":
    main()
