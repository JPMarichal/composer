"""Trazos sobre el montaje v3: oro = ritmo que ya está en la figura; grafito = construcción.

Uso (desde la carpeta del video): python guion/trazos_v3.py          (video)
                                  python guion/trazos_v3.py fijas    (solo cuadros de revisión)
Los puntos se midieron en el cuadro de la mitad de cada toma, en 1920x1080.
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw

RAIZ = Path(__file__).resolve().parent.parent
W, H, FPS, S, COMPAS = 1920, 1080, 24, 2, 240 / 134
ORO, GRAFITO, CLARO = (242, 193, 82), (52, 52, 58), (205, 205, 212)
BASE = RAIZ / "entrega_v3" / "marmol_que_respira_v3_sin_letra.mp4"
SALIDA = RAIZ / "entrega_v3" / "marmol_que_respira_v3_trazos.mp4"


def curva(*p, n=24):
    """Curva suave (Catmull-Rom) que pasa por los puntos."""
    q = [p[0], *p, p[-1]]
    out = []
    for a, b, c, d in zip(q, q[1:], q[2:], q[3:]):
        for i in range(n):
            t = i / n
            out.append(tuple(0.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t * t
                                    + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t ** 3) for k in (0, 1)))
    return out + [p[-1]]


def recta(a, b, n=60):
    return [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n + 1)]


# fuente -> (oro, grafito, color del grafito)
TOMAS = {
    "t10.jpg": (  # entre columnas: ella es una más; la curva del brazo rompe la vertical
        [recta((268, 1040), (272, 0)), recta((1668, 1040), (1670, 0)),
         curva((872, 362), (800, 415), (748, 530), (695, 668), (760, 745), (880, 742), (1010, 735), (1085, 755))],
        [recta((250, 1080), (780, 745)), recta((1730, 1080), (1150, 745)),
         recta((955, 130), (962, 1075))], GRAFITO),
    "t14.jpg": (  # dos perfiles, un mismo canon
        [curva((1030, 115), (1068, 150), (1077, 195), (1072, 212), (1102, 262), (1080, 272), (1084, 298),
               (1070, 345), (1035, 357), (992, 370), (975, 435)),
         curva((1548, 150), (1590, 200), (1592, 262), (1612, 338), (1578, 350), (1592, 376), (1585, 435),
               (1540, 458), (1515, 505))],
        [recta((1030, 192), (1160, 192)), recta((1030, 272), (1160, 272)), recta((1000, 356), (1160, 356)),
         recta((1530, 262), (1665, 262)), recta((1530, 348), (1665, 348)), recta((1520, 450), (1665, 450))],
        GRAFITO),
    "r24_manos": (  # el mismo ritmo en la piedra y en la piel
        [curva((40, 822), (300, 545), (470, 368), (700, 292), (830, 296), (968, 325)),
         curva((1905, 885), (1690, 650), (1510, 428), (1285, 308), (1140, 304), (1038, 335))],
        [curva((545, 445), (720, 405), (850, 468), (955, 572)),
         curva((1345, 450), (1215, 418), (1110, 478), (1055, 568))], CLARO),
    "t34.jpg": (  # del cabello al hombro, una sola curva
        [curva((985, 50), (850, 48), (718, 125), (668, 260), (690, 420), (765, 560), (700, 636), (560, 690),
               (490, 810), (470, 960)),
         curva((1098, 390), (1020, 505), (975, 590), (968, 690), (1000, 790))],
        [curva((985, 105), (1030, 230), (1048, 330), (1045, 420), (1032, 505)), recta((868, 225), (1140, 280))],
        GRAFITO),
    "t11.jpg": (  # línea de acción y arco de los hombros
        [curva((722, 590), (748, 490), (850, 442), (962, 405), (1075, 442), (1185, 482), (1222, 590)),
         curva((975, 95), (985, 240), (965, 380), (975, 600), (985, 760), (965, 1075))],
        [recta((735, 495), (1215, 495)), recta((795, 852), (1140, 852))], GRAFITO),
}


# En movimiento: (segundo del video, curvas de oro, líneas de grafito) medidos en ese cuadro; entre ellos se interpola.
def _mano(t, nudillos, puntas):
    return (t, [puntas], [[(560, 830), n, q] for n, q in zip(nudillos, puntas)])


MOVIL = {
    "mano": [  # el abanico de los dedos al regresar
        _mano(101.8, [(720, 500), (860, 420), (870, 520), (920, 620), (900, 780)],
              [(885, 258), (1068, 115), (1178, 195), (1225, 385), (1198, 675)]),
        _mano(102.5, [(730, 450), (900, 420), (920, 540), (960, 640), (950, 760)],
              [(848, 215), (1158, 137), (1302, 228), (1348, 418), (1305, 690)]),
        _mano(103.2, [(730, 430), (880, 420), (940, 550), (990, 660), (980, 750)],
              [(820, 182), (1213, 142), (1366, 238), (1405, 418), (1348, 672)]),
        _mano(104.1, [(720, 420), (890, 430), (960, 550), (1000, 650), (990, 750)],
              [(795, 175), (1252, 182), (1396, 268), (1422, 432), (1352, 667)]),
    ],
    "cintura": [  # la curva de la cintura mientras gira
        (117.2, [[(755, 640), (790, 730), (820, 815), (800, 900), (770, 990)],
                 [(1005, 610), (1022, 705), (1045, 815), (1072, 900), (1102, 990)]], []),
        (118.2, [[(690, 625), (725, 740), (765, 835), (737, 920), (712, 1000)],
                 [(1058, 640), (1048, 740), (1060, 840), (1078, 920), (1110, 1000)]], []),
        (119.2, [[(718, 605), (742, 720), (778, 832), (755, 920), (732, 1000)],
                 [(1125, 630), (1108, 750), (1088, 830), (1098, 900), (1122, 965)]], []),
        (120.2, [[(825, 620), (848, 740), (857, 835), (838, 920), (815, 1000)],
                 [(1205, 640), (1185, 760), (1165, 832), (1178, 900), (1205, 970)]], []),
    ],
}


def en(claves, t):
    """Trazo (oro, grafito, color) en el segundo t."""
    i = max(0, min(len(claves) - 2, sum(t >= c[0] for c in claves) - 1))
    a, b = claves[i], claves[i + 1]
    u = min(1, max(0, (t - a[0]) / (b[0] - a[0])))

    def mezcla(x, y):
        return [curva(*[(p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u) for p, q in zip(l, m)])
                for l, m in zip(x, y)]

    return mezcla(a[1], b[1]), mezcla(a[2], b[2]), CLARO


def capa(trazo, avance, alfa, k):
    oro, grafito, gris = trazo
    img = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    def pinta(lineas, parte, color, ancho, opacidad):
        for t in lineas:
            n = int(len(t) * parte)
            if n > 1:
                pts = [((W / 2 + (x - W / 2) * k) * S, (H / 2 + (y - H / 2) * k) * S) for x, y in t[:n]]
                d.line(pts, fill=color + (int(alfa * opacidad),), width=int(ancho * S), joint="curve")

    pinta(grafito, min(1, avance * 2), gris, 2.5, 0.8)  # primero se construye
    parte = min(1, max(0, avance * 1.6 - 0.6))          # luego aparece el oro
    pinta(oro, parte, (70, 45, 8), 8, 0.45)
    pinta(oro, parte, ORO, 4.5, 1)
    return img.resize((W, H), Image.LANCZOS)


def planos():
    p = json.loads((RAIZ / "proyecto_v3.json").read_text(encoding="utf-8"))["planos"]
    for clave, trazo in TOMAS.items():
        i = next(i for i, x in enumerate(p) if clave in x["fuente"])
        z0, z1 = p[i].get("zoom", [1.0, 1.0])
        yield clave, trazo, p[i]["t"], p[i + 1]["t"], z0, z1


def main():
    tmp = RAIZ / "_trabajo_v3" / "trazos"
    tmp.mkdir(parents=True, exist_ok=True)
    if "fijas" in sys.argv:
        for clave, trazo, a, b, z0, z1 in planos():
            cuadro = tmp / "f.png"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str((a + b) / 2), "-i", str(BASE),
                            "-frames:v", "1", str(cuadro)], check=True)
            im = Image.open(cuadro).convert("RGBA")
            im.alpha_composite(capa(trazo, 1, 245, 1))
            im.convert("RGB").resize((960, 540)).save(tmp / f"fija_{clave.split('.')[0]}.jpg", quality=90)
        for nombre, claves in MOVIL.items():  # a medio camino entre medidas, donde más puede fallar
            for j, (a, b) in enumerate(zip(claves, claves[1:])):
                t, cuadro = (a[0] + b[0]) / 2, tmp / "f.png"
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", str(BASE),
                                "-frames:v", "1", str(cuadro)], check=True)
                im = Image.open(cuadro).convert("RGBA")
                im.alpha_composite(capa(en(claves, t), 1, 245, 1))
                im.convert("RGB").resize((640, 360)).save(tmp / f"movil_{nombre}{j}.jpg", quality=92)
        return
    entradas, filtros, ultimo = [], [], "0:v"
    for n, (clave, trazo, a, b, z0, z1) in enumerate(planos(), 1):
        ini, fin = a + 0.25, b - 0.05
        carpeta = tmp / str(n)
        carpeta.mkdir(exist_ok=True)
        zm, cuadros = (z0 + z1) / 2, int((fin - ini) * FPS)
        for f in range(cuadros):
            s = f / FPS
            z = z0 + (z1 - z0) * (ini - a + s) / (b - a)
            alfa = 245 * min(1, s / 0.3, max(0, (fin - ini - s) / 0.6))
            capa(trazo, min(1, s / (COMPAS * 1.2)), alfa, z / zm).save(carpeta / f"{f:04d}.png")
        entradas += ["-framerate", str(FPS), "-itsoffset", f"{ini:.3f}", "-i", str(carpeta / "%04d.png")]
        filtros.append(f"[{ultimo}][{n}:v]overlay=eof_action=pass:enable='between(t,{ini:.3f},{fin:.3f})'[v{n}]")
        ultimo = f"v{n}"
    for nombre, claves in MOVIL.items():
        n = len(filtros) + 1
        ini, fin = claves[0][0], claves[-1][0]
        carpeta = tmp / str(n)
        carpeta.mkdir(exist_ok=True)
        for f in range(int((fin - ini) * FPS)):
            s = f / FPS
            alfa = 245 * min(1, s / 0.3, max(0, (fin - ini - s) / 0.4))
            capa(en(claves, ini + s), min(1, s / (COMPAS * 0.8)), alfa, 1).save(carpeta / f"{f:04d}.png")
        entradas += ["-framerate", str(FPS), "-itsoffset", f"{ini:.3f}", "-i", str(carpeta / "%04d.png")]
        filtros.append(f"[{ultimo}][{n}:v]overlay=eof_action=pass:enable='between(t,{ini:.3f},{fin:.3f})'[v{n}]")
        ultimo = f"v{n}"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(BASE), *entradas, "-filter_complex", ";".join(filtros),
                    "-map", f"[{ultimo}]", "-map", "0:a", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                    "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", str(SALIDA)], check=True)
    shutil.rmtree(tmp, ignore_errors=True)
    print(SALIDA)


if __name__ == "__main__":
    main()
