"""Guion por tomas de «Nada se pierde hoy». Genera guion.json y guion.md junto a este archivo.

Sentido contado por el autor (2026-11-28): un momento de calma, de absoluto descanso y trascendencia; nada se
pierde si dejas ir y disfrutas el momento; sin prisas ni presiones. La escena la describe la propia canción.
Puede acompañarse con ondas, cambios de color, camafeos y todo lo que transmita seguridad, calma y paz.
"""
import json
from pathlib import Path

import fluidez

AQUI = Path(__file__).resolve().parent

ELLA = ("a serene woman about 35 with warm light-olive skin, long dark wavy hair loosely gathered, wearing a "
        "flowing ivory linen dress with long sleeves and a high round neckline, barefoot")
ESTILO = ("Luminous dreamlike fine art photography, 16:9, soft diffused natural light, gentle haze, delicate film "
          "grain, calm balanced composition, no text.")


def con_ella(escena, color):
    return f"Exactly one woman and nobody else: {ELLA}. {escena} {color} {ESTILO}"


def sin_nadie(escena, color):
    return f"No people at all. {escena} {color} {ESTILO}"


AURORA = "Palette of lilac, rose and pale gold at daybreak."
TARDE = "Palette of warm amber and honey yellow in the late afternoon."
CORO = "Palette of peach, soft turquoise and cream."
SUENO = "Palette of deep indigo, violet and soft silver at blue hour."
RIO = "Palette of golden orange and teal at sunset."
NOCHE = "Palette of deep blue and violet twilight with first stars and a faint warm glow."

# (toma, segundo de entrada, letra, tipo, prompt de imagen, movimiento)
# tipo: clip = se anima; fija = imagen con movimiento en el montaje; codigo = se compone con codigo
TOMAS = [
    ("02", 3.8, "(introducción)", "clip",
     sin_nadie("A perfectly still pond surrounded by reeds and weeping willows, morning mist floating low over the mirror water.", AURORA),
     "Slow forward camera glide over the water. Mist drifts softly. The reeds sway very gently."),
    ("03", 10.0, "(introducción)", "clip",
     sin_nadie("Extreme close view of a single water drop touching a mirror-like pond, perfect concentric ripples spreading, pastel sky reflected.", AURORA),
     "Static camera. Concentric ripples expand slowly across the water surface, reflections shimmer softly."),
    ("04", 15.8, "(introducción)", "fija",
     con_ella("Wide shot seen from behind, she walks slowly along a grassy path toward a misty pond at daybreak.", AURORA), ""),
    ("05", 21.2, "(introducción)", "clip",
     con_ella("Medium wide shot from behind and slightly to the side, she sits peacefully on a flat stone at the edge of a mirror pond.", AURORA),
     "Slow push-in. Her hair and dress move softly in a light breeze. Mist drifts over the water. She stays seated."),
    ("06", 26.4, "En el estanque se admira la aurora", "clip",
     sin_nadie("A wide pond reflecting a magnificent dawn sky like a mirror, soft aurora colored clouds doubled in the water, lily pads.", AURORA),
     "Static camera. Clouds drift slowly, the reflection ripples gently, light grows warmer."),
    ("07", 30.4, "Entorno los ojos para imaginar", "clip",
     con_ella("Close portrait in soft dawn light by the water, her eyelids half lowered, a gentle relaxed expression, mouth closed.", AURORA),
     "Very slow push-in. She slowly closes her eyes and breathes calmly. A few strands of hair move. Her mouth stays closed."),
    ("08", 33.8, "Mi pensamiento pronto se evapora", "clip",
     con_ella("Side view, she sits by the pond with eyes closed while delicate luminous mist rises from around her head and dissolves into the sky.", AURORA),
     "Static camera. The luminous mist rises slowly and dissolves upward. She stays still with eyes closed."),
    ("09", 37.0, "Aquí no hay nada que arreglar", "fija",
     con_ella("Waist-up shot, she rests leaning back on her hands on the grass beside the pond, face lifted to the light, soft smile, eyes closed.", AURORA), ""),
    ("10", 42.2, "(puente instrumental)", "codigo", "ondas sobre la toma 06 con cambio de color", ""),
    ("11", 46.6, "(puente instrumental)", "fija",
     sin_nadie("Close view of pale flower petals floating on calm water, golden light slowly taking over the lilac reflections.", TARDE), ""),
    ("12", 51.4, "La ventana encuadra la tarde,", "clip",
     sin_nadie("Interior of a quiet room, an old wooden window frames an afternoon landscape of hills, sheer white curtain, warm light entering.", TARDE),
     "Slow push-in toward the window. The sheer curtain billows softly. Light flickers gently."),
    ("13", 56.2, "en un marco de luz amarilla;", "fija",
     sin_nadie("A glowing rectangle of yellow sunlight cast from a window onto a plaster wall and wooden floor, floating dust motes, a vase with dry flowers.", TARDE), ""),
    ("14", 59.3, "llevo un rato sentada en la silla", "clip",
     con_ella("Medium shot, she sits relaxed on a simple wooden chair beside an open window, hands resting on her lap, bathed in yellow light.", TARDE),
     "Slow lateral camera drift. Curtain moves softly, dust motes float. She breathes calmly and stays seated."),
    ("15", 62.3, "Y me empiezo a transportar.", "fija",
     con_ella("Surreal peaceful scene seen from behind: she sits on a wooden chair while the room walls dissolve into an immense meadow and luminous sky.", TARDE), ""),
    ("16", 66.4, "Deja que pase hoy el tiempo", "clip",
     con_ella("Very wide shot, she sits on a wooden chair in the middle of an endless flowering meadow under huge soft clouds, seen from far behind.", CORO),
     "Static wide shot. Huge clouds drift slowly across the sky, grass and flowers sway like waves. She stays still."),
    ("17", 72.5, "Y que sin prisa transcurra", "clip",
     sin_nadie("Close view of dandelion seeds slowly detaching and drifting in backlight over a soft meadow.", CORO),
     "Static camera. Dandelion seeds detach and float away very slowly in the breeze."),
    ("18", 80.1, "No hay nada que se pierda hoy", "clip",
     con_ella("Close shot of her open hand and part of her profile as she releases dandelion seeds and tiny petals into the warm breeze.", CORO),
     "Very slow motion. The seeds lift from her open palm and float away. Her hand stays open and relaxed."),
    ("19", 86.4, "Nada se pierde hoy", "fija",
     sin_nadie("Drifting seeds turned into soft points of light forming a wide gentle ring in the sky above a quiet meadow.", CORO), ""),
    ("20", 89.7, "Nada se vaaaa", "fija",
     con_ella("Wide shot, she stands calm in the meadow with arms relaxed, surrounded by a gentle swirl of floating lights.", CORO), ""),
    ("21", 95.4, "(puente instrumental)", "codigo", "camafeos: estanque, ventana y mano", ""),
    ("22", 101.6, "Al despertar de mi sueño,", "clip",
     con_ella("Close portrait, she lies on soft grass with eyes closed in cool silver light, about to wake, peaceful.", SUENO),
     "Very slow push-in. She slowly opens her eyes and looks upward with calm. Grass moves softly. Her mouth stays closed."),
    ("23", 106.3, "He comenzado a saber", "fija",
     con_ella("Profile shot, she sits up looking with quiet wonder at a violet sky reflected in water.", SUENO), ""),
    ("24", 109.0, "Y ahora he llegado a entender", "fija",
     sin_nadie("Macro view of a single dew drop on a leaf holding a tiny reflection of the whole sky and landscape.", SUENO), ""),
    ("25", 112.2, "Que el silencio aquí es el dueño.", "clip",
     con_ella("Extremely wide shot, a vast mirror lake in total stillness, she is a tiny figure sitting on a wooden dock, immense sky.", SUENO),
     "Static camera. Only the faintest mist drifts across the lake. Everything else stays completely still."),
    ("26", 116.0, "Y Siento mi corazón latir", "fija",
     con_ella("Close shot, eyes closed, both hands resting over her heart, a soft warm glow under her hands in cool blue surroundings.", SUENO), ""),
    ("27", 121.6, "Y Siento mi respirar fluir", "clip",
     con_ella("Medium profile shot, eyes closed, she breathes in deeply facing the lake, a soft luminous veil of air flowing around her.", SUENO),
     "Static camera. She takes one slow deep breath, shoulders rising and falling. The veil of luminous air flows past."),
    ("28", 128.8, "(interludio)", "clip",
     con_ella("Wide shot from behind, she stands on the shore as vast ribbons of aurora light move across the sky and reflect on the water.", SUENO),
     "Slow push-in. Ribbons of aurora wave slowly across the sky and its reflection. She stands still."),
    ("29", 134.2, "(interludio)", "codigo", "ondas de luz concéntricas sobre la toma 30", ""),
    ("30", 139.6, "(interludio)", "fija",
     con_ella("Very wide dreamlike shot, she stands barefoot on a perfectly reflective shallow water plain under a sky full of soft stars, rings of ripples around her feet.", NOCHE), ""),
    ("31", 145.0, "(interludio)", "codigo", "camafeos: ojos, corazón y estrellas", ""),
    ("32", 150.6, "Si el tiempo se desvanece", "clip",
     sin_nadie("An antique round clock face without numbers gently dissolving into drifting golden petals and light over calm water.", RIO),
     "Static camera. The clock slowly dissolves into petals and particles that float away."),
    ("33", 158.1, "Como corriente de un río", "clip",
     sin_nadie("A clear gentle river flowing through green banks with willows, sunset light sparkling on the current.", RIO),
     "Slow forward glide above the river. The water flows smoothly, light sparkles."),
    ("34", 163.4, "(respiro)", "fija",
     con_ella("Close shot of her fingertips touching the surface of a flowing river, small rings spreading, her sleeve visible.", RIO), ""),
    ("35", 167.9, "Dejaré que fluya hoy", "clip",
     sin_nadie("Flower petals and a few small leaves floating downstream on a calm golden river, seen from above at a slight angle.", RIO),
     "The petals drift slowly downstream with the current. Camera follows very gently."),
    ("36", 173.0, "Que ese sea mi desafío", "fija",
     con_ella("Medium shot, she sits on the river bank with knees to one side, eyes closed, a confident peaceful smile in golden light.", RIO), ""),
    ("37", 177.2, "Nada se pierde hoy", "fija",
     sin_nadie("The river opening into a wide calm pool where all the floating petals gather softly in a circle.", RIO), ""),
    ("38", 180.4, "Todo el horizonte es mío", "clip",
     con_ella("Epic wide shot from behind, she stands on a grassy hilltop facing an immense horizon of layered valleys, river and glowing sky, arms slightly open.", RIO),
     "Slow rising camera that reveals the vast horizon. Her dress and hair flow softly. She stands still."),
    ("39", 186.6, "Todo transcurre tranquilo", "fija",
     sin_nadie("A broad quiet valley with a winding river under slow soft clouds, tiny birds far away.", RIO), ""),
    ("40", 189.5, "Que nada se pierde hoy", "fija",
     con_ella("Medium wide shot, she sits hugging her knees on the hilltop, watching small lights rise from the valley.", NOCHE), ""),
    ("41", 192.6, "Que nada se vaaaa-a-a-a", "clip",
     con_ella("Wide twilight shot, her silhouette on the hill under a sky where violet and gold clouds swirl softly and first stars appear.", NOCHE),
     "Static camera. Clouds swirl very slowly, stars appear one by one. She stays still."),
    ("42", 198.9, "Nada se pierde hoy", "fija",
     con_ella("Close portrait at twilight, warm soft glow on her face, eyes open with deep calm, gentle closed-mouth smile.", NOCHE), ""),
    ("43", 202.4, "Nada se vaaa", "clip",
     sin_nadie("The same quiet pond with reeds and willows at night, stars mirrored on the water, one soft ripple of light.", NOCHE),
     "Static camera. One slow ripple of light spreads across the starry water, then the surface becomes still."),
    ("44", 210.0, "(final)", "fija",
     sin_nadie("Wide night view of the still pond, a single bright star reflected in the center, deep silence.", NOCHE), ""),
]

PORTADA = con_ella("Bright joyful and serene composition for a cover: medium shot, she sits at the edge of a mirror pond at "
                   "golden daybreak, eyes closed, soft smile, large glowing sky reflected, her face in the upper third, "
                   "open water in the lower half.", "Vivid luminous palette of gold, rose and turquoise.")

FIN_PORTADA, ENTRA_TARJETA, FIN = 3.8, 219.0, 234.1


def aplicar_fluidez():
    for k, (i, t, letra, tipo, img, mov) in enumerate(TOMAS):
        if tipo == "codigo":
            continue
        if i in fluidez.IMAGENES:
            quien, escena, color = fluidez.IMAGENES[i]
            paleta = {"T": TARDE, "C": CORO, "U": SUENO, "N": NOCHE, "R": RIO, "A": AURORA}[color]
            img = (con_ella if quien == "w" else sin_nadie)(escena, paleta)
        mov = fluidez.FLOTA + fluidez.MOVIMIENTO.get(i, mov)
        TOMAS[k] = (i, t, letra, "clip", img, mov)


def main():
    aplicar_fluidez()
    tiempos = [t[1] for t in TOMAS] + [ENTRA_TARJETA]
    tomas = [{"id": i, "t": t, "dur": round(tiempos[k + 1] - t, 2), "letra": l, "tipo": tipo,
              "prompt_imagen": img, "prompt_video": mov} for k, (i, t, l, tipo, img, mov) in enumerate(TOMAS)]
    datos = {"titulo": "Nada se pierde hoy", "portada": PORTADA, "tomas": tomas}
    (AQUI / "guion.json").write_text(json.dumps(datos, ensure_ascii=False, indent=1), encoding="utf-8")
    md = ["# Guion: «Nada se pierde hoy»", "", __doc__.split("\n\n", 1)[1].strip(), "",
          "Recorrido de color: aurora lila, tarde amarilla, coro durazno y turquesa, sueño índigo, río dorado,",
          "noche azul. Termina en el mismo estanque donde empezó.", "",
          "| Toma | Entra | Dura | Tipo | Letra | Imagen |", "|---|---|---|---|---|---|"]
    for t in tomas:
        escena = t["prompt_imagen"].replace(ELLA, "ELLA").replace(ESTILO, "").strip()
        md.append(f"| {t['id']} | {t['t']} | {t['dur']} | {t['tipo']} | {t['letra']} | {escena} |")
    md += ["", f"**Personaje (única ficha):** {ELLA}.", "", f"**Estilo común:** {ESTILO}"]
    (AQUI / "guion.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    n = {k: sum(t["tipo"] == k for t in tomas) for k in ("clip", "fija", "codigo")}
    print(len(tomas), "tomas", n)


if __name__ == "__main__":
    main()
