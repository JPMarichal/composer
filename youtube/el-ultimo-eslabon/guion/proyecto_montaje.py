"""Genera la letra con tiempos (letra/el_ultimo_eslabon.es.srt) y ../proyecto.json."""
import json
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent

NOMBRE = "el_ultimo_eslabon"
AUDIO = r"P:\Canciones\audio\bksuno\My_Workspace\El_último_eslabón_847016d2.wav"
FUNDIDO = 0.8
FIN = 273.0
PORTADA_HASTA = 3.5
TARJETA_DESDE = 258.5
# segundos utiles: despues de ese punto la cadena sale de cuadro (09, 27, 33), las manos llegan a tocarse (32)
# o la imagen se degrada (06, 12, 18, r2)
UTIL = {"06": 2.6, "09": 2.6, "12": 3.9, "18": 3.8, "27": 2.8, "32": 3.0, "33": 3.0, "r2": 2.8}
DESDE = {}  # clips cuyo arranque conviene saltar
FIJAS = {"i1": [1.0, 1.12], "i3": [1.12, 1.0], "05": [1.0, 1.1], "10": [1.1, 1.0], "i6": [1.0, 1.12],
         "25": [1.0, 1.16], "36": [1.14, 1.0]}  # paisajes y detalles: imagen fija con acercamiento o alejamiento

# segundo en que entra cada toma (segun lo que se oye en la grabacion)
TIEMPOS = [
    ("i1", 3.5), ("i2", 13.5), ("i3", 23.5),
    ("01", 33.8), ("02", 38.9), ("03", 42.7), ("04", 50.2), ("05", 54.3), ("06", 57.9),
    ("07", 64.5), ("08", 70.9), ("09", 74.9), ("10", 79.2),
    ("i4", 84.2), ("i5", 90.2), ("i6", 96.0),
    ("11", 101.2), ("12", 105.4), ("13", 108.9), ("14", 116.4), ("15", 120.7), ("16", 124.8),
    ("17", 132.7), ("18", 136.2), ("19", 140.8), ("20", 145.8),
    ("21", 152.9), ("22", 158.0), ("23", 162.8), ("24", 169.5), ("25", 174.6), ("26", 181.8),
    ("27", 190.4), ("28", 194.4), ("29", 198.6), ("30", 203.1),
    ("31", 211.2), ("32", 215.8), ("33", 218.4), ("34", 223.2),
    ("r1", 228.6), ("31b", 231.7), ("r2", 233.2), ("r3", 236.3), ("r4", 240.2),
    ("35", 245.2), ("36", 251.5),
]

LETRA = [
    (34.00, 38.30, "El que cierra la cadena de eslabones"),
    (38.40, 42.80, "Al que llevan a pagar por sus errores"),
    (43.00, 48.40, "El que deja huellas de sangre al marchar"),
    (50.90, 54.40, "El que lleva una vida encadenado"),
    (54.80, 57.90, "Condenado hoy a verse fusilado"),
    (58.30, 64.20, "Sin un juicio que vista la doble moral"),
    (65.10, 70.80, "Oh, Isabel de Misurí,"),
    (71.30, 74.55, "Sólo quería vivir por ti"),
    (74.60, 79.20, "Y hoy quiero ser el último eslabón"),
    (79.60, 83.80, "Antes del triunfo de la Unión"),
    (101.70, 105.45, "Enrolado sin vocación de soldado"),
    (105.60, 108.40, "Capturado antes del triunfo de su lado"),
    (108.50, 115.40, "Ah, qué engaños reviste la libertad"),
    (117.00, 120.60, "Y ahora que vuelve a estar encadenado"),
    (121.10, 124.80, "Que no marcha sino que se ve empujado"),
    (125.20, 130.80, "Hoy comprende que es parte del costo a pagar"),
    (133.50, 136.40, "Oh, Isabel de Misurí,"),
    (136.50, 141.15, "Sólo quería vivir por ti"),
    (141.20, 145.80, "Y hoy quiero ser el último eslabón"),
    (146.20, 151.20, "Antes del triunfo de la Unión"),
    (153.70, 158.20, "Ya resuena el redoble del tambor"),
    (158.40, 162.20, "Al traspasar la frontera"),
    (163.40, 169.80, "Ya resuena el sonido de la Unión"),
    (169.90, 174.40, "Poniendo fin a la guerra"),
    (175.10, 182.00, "Ya se quiebra hasta el último eslabón"),
    (182.20, 189.40, "Al momento de estallar mi corazón"),
    (191.50, 194.55, "Lo que es tarde para mí"),
    (194.60, 198.75, "Es lo mejor para ti"),
    (198.90, 203.35, "Que mi sangre fértil riegue el suelo"),
    (203.40, 210.20, "Y las aves se remonten hacia el cielo"),
    (212.20, 216.15, "Oh, Isabel de Misurí,"),
    (216.20, 218.60, "Sólo quería ser para ti"),
    (218.70, 223.40, "Y hoy quiero ser el último eslabón"),
    (223.60, 228.80, "Antes del triunfo de la Unión"),
    (228.90, 232.10, "Oh, Isabel de Misurí,"),
    (232.20, 233.40, "(Isabel…)"),
    (233.50, 236.45, "Sólo quería ser para ti"),
    (236.60, 240.40, "Y quiero ser el último eslabón"),
    (240.60, 245.20, "Antes del triunfo de la Unión"),
]


def marca(t):
    ms = round(t * 1000)
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def main():
    srt = "".join(f"{i}\n{marca(a)} --> {marca(b)}\n{t}\n\n" for i, (a, b, t) in enumerate(LETRA, 1))
    (RAIZ / "letra" / f"{NOMBRE}.es.srt").write_text(srt, encoding="utf-8")

    planos = [{"t": 0, "fuente": "portada/portada_1920x1080.png", "fijo": True}]
    for k, (toma, t) in enumerate(TIEMPOS):
        p = {"t": t, "fuente": f"media/t{toma}.mp4", "fundido": FUNDIDO}
        sigue = TIEMPOS[k + 1][1] if k + 1 < len(TIEMPOS) else TARJETA_DESDE
        if toma in FIJAS:
            p.update(fuente=f"media/t{toma}.jpg", zoom=FIJAS[toma])
        else:
            necesita = sigue - t + FUNDIDO
            desde = DESDE.get(toma, 0.0)
            util = UTIL.get(toma, 5.0) - desde
            if desde:
                p["desde"] = desde
            if necesita > util:  # camara lenta con cuadros intermedios para que no haya tirones
                p["estirar"] = util
                p["suave"] = True
        planos.append(p)
    planos.append({"t": TARJETA_DESDE, "fuente": "portada/tarjeta_final.png", "fijo": True, "fundido": 1.5})
    proyecto = {"nombre": NOMBRE, "titulo": "El último eslabón", "audio": AUDIO, "fps": 24, "fin": FIN,
                "transiciones": "pares", "fundido_salida": 1.5, "letra": f"letra/{NOMBRE}.es.srt",
                "salida": "entrega", "trabajo": "_trabajo", "planos": planos}
    (RAIZ / "proyecto.json").write_text(json.dumps(proyecto, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(planos), "planos;", sum(bool(p.get("suave")) for p in planos), "en camara lenta")


if __name__ == "__main__":
    main()
