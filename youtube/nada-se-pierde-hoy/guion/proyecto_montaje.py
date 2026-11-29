"""Genera la letra con tiempos corregidos (letra/nada_se_pierde_hoy.es.srt) y ../proyecto.json."""
import json
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent

FUNDIDO = 1.1      # todas las tomas se disuelven una en otra
ADELANTO = 0.5     # la disolvencia empieza un poco antes de la frase
FIN = 234.1
PORTADA_HASTA = 3.4
TARJETA_DESDE = 219.0
RECORTE = {"36": 4.1}   # segundos utiles de clips cuyo final conviene no mostrar

# tiempos corregidos con la transcripcion de lo que se oye
LETRA = [
    (26.45, 30.25, "En el estanque se admira la aurora"),
    (30.35, 33.55, "Entorno los ojos para imaginar"),
    (33.80, 36.60, "Mi pensamiento pronto se evapora"),
    (36.65, 40.40, "Aquí no hay nada que arreglar"),
    (51.35, 55.90, "La ventana encuadra la tarde,"),
    (56.05, 59.15, "en un marco de luz amarilla;"),
    (59.30, 62.20, "llevo un rato sentada en la silla"),
    (62.35, 65.60, "y me empiezo a transportar."),
    (66.50, 72.30, "Deja que pase hoy el tiempo"),
    (72.55, 78.60, "y que sin prisa transcurra"),
    (80.15, 85.30, "No hay nada que se pierda hoy"),
    (86.45, 89.15, "Nada se pierde hoy"),
    (89.70, 92.60, "Nada se va"),
    (101.60, 106.10, "Al despertar de mi sueño"),
    (106.40, 108.80, "he comenzado a saber"),
    (108.90, 111.80, "y ahora he llegado a entender"),
    (111.95, 115.60, "que el silencio aquí es el dueño."),
    (115.95, 121.45, "Y siento mi corazón latir"),
    (121.65, 130.00, "y siento mi respirar fluir"),
    (150.65, 157.60, "Si el tiempo se desvanece"),
    (158.05, 164.00, "como corriente de un río,"),
    (167.95, 172.70, "dejaré que fluya hoy,"),
    (172.90, 176.90, "que ese sea mi desafío."),
    (177.20, 179.80, "Nada se pierde hoy,"),
    (180.35, 186.20, "todo el horizonte es mío,"),
    (186.65, 189.40, "todo transcurre tranquilo,"),
    (189.55, 192.20, "que nada se pierde hoy,"),
    (192.60, 198.60, "que nada se va"),
    (198.95, 201.90, "Nada se pierde hoy"),
    (202.45, 208.50, "Nada se va"),
]


def marca(t):
    ms = round(t * 1000)
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def main():
    srt = "".join(f"{i}\n{marca(a)} --> {marca(b)}\n{t}\n\n" for i, (a, b, t) in enumerate(LETRA, 1))
    (RAIZ / "letra" / "nada_se_pierde_hoy.es.srt").write_text(srt, encoding="utf-8")

    tomas = json.loads((AQUI / "guion.json").read_text(encoding="utf-8"))["tomas"]
    planos = [{"t": 0, "fuente": "portada/portada_1920x1080.png", "fijo": True}]
    for k, toma in enumerate(tomas):
        t = PORTADA_HASTA if k == 0 else round(toma["t"] - ADELANTO, 2)
        planos.append({"t": t, "fuente": f"media/t{toma['id']}.mp4", "fundido": FUNDIDO, "_id": toma["id"],
                       "_codigo": toma["tipo"] == "codigo"})
    planos.append({"t": TARJETA_DESDE, "fuente": "portada/tarjeta_final.png", "fijo": True, "fundido": 1.5})

    for k, p in enumerate(planos):
        toma = p.pop("_id", None)
        codigo = p.pop("_codigo", False)
        if toma is None or codigo:
            continue
        sigue = planos[k + 1]
        necesita = sigue["t"] - p["t"] + sigue["fundido"]
        util = RECORTE.get(toma, 5.0)
        if necesita > util:     # camara lenta con cuadros intermedios para que no haya tirones
            p["estirar"] = util
            p["suave"] = True
    proyecto = {"nombre": "nada_se_pierde_hoy", "titulo": "Nada se pierde hoy",
                "audio": r"P:\Canciones\audio\wav\Nada se pierde hoy.wav", "fps": 24, "fin": FIN,
                "transiciones": "pares", "fundido_salida": 1.5, "letra": "letra/nada_se_pierde_hoy.es.srt",
                "salida": "entrega", "trabajo": "_trabajo", "planos": planos}
    (RAIZ / "proyecto.json").write_text(json.dumps(proyecto, ensure_ascii=False, indent=1), encoding="utf-8")
    lentas = [p for p in planos if p.get("suave")]
    factores = [(planos[i + 1]["t"] - p["t"] + planos[i + 1]["fundido"]) / p["estirar"]
                for i, p in enumerate(planos[:-1]) if p.get("suave")]
    print(len(planos), "planos;", len(lentas), "en camara lenta; factor maximo", round(max(factores), 2))


if __name__ == "__main__":
    main()
