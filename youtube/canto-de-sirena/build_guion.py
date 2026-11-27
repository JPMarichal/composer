"""Genera guion.md y guion.json: una toma por verso, con prompts y tiempos.

Uso:  python build_guion.py      (lee letra.srt.json, escrito por scripts/align-lyrics.py)
"""
import json
from pathlib import Path

AQUI = Path(__file__).parent
DUR_AUDIO = 233.4
PORTADA = 3.5

ESTILO = "Cinematic photorealistic film still, 16:9, natural light, deep ocean blues and warm gold."
PERSONAJES = {
    "O": ("Orion, a Mediterranean sea captain about 35, olive skin, shoulder-length dark wavy hair "
          "tied back, short neat beard, deep blue captain's coat with brass buttons, linen shirt "
          "buttoned to the collar, dark trousers, tall boots."),
    "S": ("The siren, a young woman with long dark auburn hair and a serene face, long-sleeved "
          "high-neck bodice of pearl-colored scales, silver-green mermaid tail."),
}

# (verso, personajes, imagen en español, prompt de imagen, prompt de video)
# verso: numero de renglon en letra.txt (1..N). "intro" y "puente" son tramos sin letra.
TOMAS = [
 ("intro", "", "Mar al amanecer, el galeón a lo lejos",
  "A lone wooden galleon on a vast calm sea at dawn, distant sails, low mist.",
  "Extreme wide shot, slow push-in. The galleon glides forward, water ripples, mist drifts. The horizon stays level."),
 ("intro", "O", "Orion de espaldas en la proa",
  "Orion seen from behind standing at the bow, looking at the horizon at dawn.",
  "Medium shot from behind, slow push-in. His coat and hair move in the wind. He stands still."),
 ("intro", "", "La niebla se abre sobre las olas",
  "Low view of ocean waves at sunrise, sea mist parting to reveal distant coastline cliffs.",
  "Low wide shot, slow forward glide over the water. Mist parts. Waves roll."),
 (1, "O", "Cruza tierras: camina sobre una cresta, el barco abajo",
  "Orion walking along a high rocky ridge above the coast, mountains behind, his ship small in the bay below.",
  "Wide shot, camera tracking sideways. Orion walks steadily along the ridge. Clouds drift. His mouth stays closed."),
 (2, "O", "Planta su bandera junto a una estatua rota de Poseidón",
  "Orion planting a plain blue flag on a sea rock beside a colossal weathered marble statue of Poseidon rising from the waves.",
  "Low angle, slow tilt up. Orion drives the flagpole into the rock and the flag unfurls. The statue stays motionless. Waves break."),
 (3, "O", "Se lanza colgado de un cabo sobre cubierta",
  "Orion swinging on a rope across the deck of his galleon, bold smile, sails behind.",
  "Medium wide shot, camera pans following him. He swings from left to right and lands on both feet."),
 (4, "", "El galeón remonta el Amazonas",
  "A wooden galleon sailing a wide brown Amazon river between towering rainforest walls, scarlet macaws flying.",
  "Wide aerial shot, slow forward glide. The ship moves upriver, macaws cross the frame, the canopy sways."),
 (5, "O", "Al timón frente a un tifón",
  "Orion gripping the ship's wheel with both hands, a gigantic waterspout and dark storm clouds behind him, rain.",
  "Medium shot, slight handheld shake. He pulls the wheel hard. The waterspout rotates behind him. Rain falls."),
 (6, "O", "Velas rasgadas en la tempestad; él tira de un cabo",
  "Orion hauling a thick rope on a rain-soaked deck, torn sails whipping, violent storm.",
  "Medium shot, camera static with deck sway. He pulls the rope twice. Torn canvas flaps. Water sprays over the rail."),
 (7, "", "El barco diminuto ante una ola enorme",
  "A tiny galleon facing a towering dark green wave taller than its masts, stormy sky.",
  "Extreme wide shot, camera static. The wave rises and curls while the ship climbs its face."),
 (8, "O", "Una serpiente marina asoma ante él",
  "Orion on deck holding a cutlass, the head of a huge sea serpent emerging from the waves beside the ship.",
  "Low angle, slow push-in. The serpent rises slowly out of the water. Orion raises the cutlass and holds his ground."),
 (9, "", "Tentáculos del kraken sobre la borda",
  "Giant kraken tentacles curling over the rail of a wooden galleon in a storm, splintered wood.",
  "Medium shot, camera static. Two tentacles slide over the rail and coil around the mast base. Spray bursts."),
 (10, "O", "El cañón dispara",
  "Orion beside an iron cannon on deck, a burst of fire and smoke from the muzzle toward the sea.",
  "Side view, camera static. The cannon fires once, recoils, thick smoke rolls across the frame. Orion shields his face."),
 (11, "O", "Envalentonado: de pie en el bauprés",
  "Orion standing proudly on the bowsprit, chin raised, golden sunset, calm sea.",
  "Low angle, slow orbit to the right. His coat flutters. He lifts his chin and smiles slightly."),
 (12, "O", "Pasa sin mirar un pilar con advertencia",
  "A weathered stone pillar carved with an old warning symbol in the foreground, Orion's ship passing behind it while he looks the other way.",
  "Camera static on the pillar, slow rack focus to the ship passing behind. Orion looks ahead and never turns to the pillar."),
 (13, "", "Entra al mar prohibido entre dos peñones",
  "A galleon sailing between two huge dark rock pillars into glowing turquoise water and silver mist, dusk.",
  "Wide shot from behind the ship, slow forward glide. The ship passes between the rocks into the mist. Water glows."),
 (14, "O", "Vuelve la cabeza: ha oído algo",
  "Close-up of Orion at the rail at night, head turning, hand cupped near his ear, eyes widening, blue glow.",
  "Close-up, slow push-in. He turns his head toward the camera's left and lifts his hand to his ear. His mouth stays closed."),
 (14, "S", "Primera visión: silueta sobre una roca bajo la luna",
  "Distant silhouette of the siren sitting on a sea rock, enormous full moon behind her, mist.",
  "Wide shot, very slow push-in. Her hair sways, mist drifts, waves lap the rock."),
 (15, "S", "La sirena canta sobre la roca",
  "The siren sitting on a moonlit rock, singing with eyes closed, gentle waves around her.",
  "Medium wide shot, slow push-in. She sings softly, lips moving gently, her tail rests on the rock."),
 (16, "S", "Primer plano de la voz",
  "Close-up of the siren singing, moonlight on her face, faint ripples of light around her.",
  "Close-up, camera static. She sings, eyes open slowly. Soft rings of light spread outward."),
 (17, "O", "Ojos hipnotizados; suelta el timón",
  "Close-up of Orion's face lit by turquoise reflections, gaze fixed and entranced.",
  "Extreme close-up, slow push-in on his eyes. Light reflections move across his face. He blinks once."),
 (18, "O", "Se acerca a la borda, fascinado",
  "Orion leaning on the ship's rail toward a glowing light across the water, the wheel unattended behind him.",
  "Medium shot, camera static. He steps to the rail and leans forward. Behind him the wheel turns by itself."),
 (19, "OS", "El barco deriva hacia la roca",
  "The galleon drifting close to the moonlit rock where the siren sits, Orion small at the rail.",
  "Wide shot, slow lateral move. The ship drifts closer to the rock. The siren turns her head toward it."),
 (20, "S", "Un ruiseñor se posa junto a ella",
  "A small nightingale perched on the siren's raised hand, she sings to it, night sea behind.",
  "Close shot, camera static. The nightingale flutters and settles on her hand while she sings."),
 (21, "O", "Cintas de luz lo envuelven",
  "Soft ribbons of golden light winding around Orion's hand and wrist, night deck.",
  "Close shot on his hand, slow push-in. The ribbons of light circle his wrist gently. His fingers open."),
 (22, "OS", "En una barca, junto a su roca",
  "Orion in a small rowboat beside the rock, looking up at the siren, respectful distance between them.",
  "Medium wide shot, camera static. The boat rocks gently. He rests the oars. They look at each other with closed mouths."),
 (23, "O", "De norte a sur: aurora y Cruz del Sur",
  "Orion on deck between a northern aurora on one side of the sky and a southern starry sky on the other.",
  "Wide shot, slow pan from left to right across the sky. Aurora ripples. He stands still."),
 (24, "", "Los vientos hinchan las velas",
  "A majestic galleon with full billowing sails racing over golden sea at sunset.",
  "Wide tracking shot alongside the ship. Sails swell, the hull cuts the water, gulls fly."),
 (25, "S", "La sencillez: ella ofrece una caracola",
  "Close-up of the siren's open hands offering a small simple seashell, soft morning light, her face out of focus.",
  "Close shot, camera static, slow focus on the shell. Her hands move forward gently."),
 (26, "", "Algo fuerte se vuelve astillas: un escudo viejo en la roca",
  "An old oak and iron shield broken into splinters on wet rocks as a small wave washes over it.",
  "Close shot, camera static. A wave hits and scatters the wooden splinters."),
 (27, "O", "Aprieta la caracola contra el pecho",
  "Orion holding a small seashell against his chest, eyes moist, tender expression, dawn light.",
  "Medium close-up, slow push-in ending on his face. He closes his fingers around the shell and lowers his eyes."),
 (28, "O", "Recuerdo: firme, brazos cruzados",
  "Orion standing with arms crossed, stern confident expression, flat grey calm sea.",
  "Medium shot, camera static. Only the wind moves his hair. His expression stays firm."),
 (29, "O", "Se abotona y aparta la mirada",
  "Orion fastening the top button of his blue coat, looking away from the sea.",
  "Medium close-up, camera static. He fastens one button and turns his gaze away."),
 (30, "O", "Mar en calma total",
  "Orion looking down at a perfectly mirror-still sea reflecting the sky.",
  "High angle, slow push-in toward the reflection. The water is almost motionless."),
 (31, "S", "En el reflejo aparece su rostro",
  "The siren's face appearing as a reflection just below the surface of mirror-still water.",
  "Top view, camera static. A single ripple crosses the water and her face becomes clear."),
 (32, "S", "Nada junto al barco",
  "The siren swimming at the surface alongside the hull of the galleon, bright moonlight.",
  "Wide shot, camera tracking with her. She swims gracefully, tail breaking the water once."),
 (33, "O", "Sonríe al oírla",
  "Orion at the rail smiling softly, listening, warm lantern light on his face.",
  "Medium close-up, slow push-in. He closes his eyes and smiles. His mouth stays closed."),
 (34, "OS", "Bajo el agua, frente a frente",
  "Underwater, Orion fully dressed and the siren facing each other at arm's length, shafts of light.",
  "Medium wide underwater shot, slow orbit. Hair and coat float slowly. Bubbles rise."),
 (35, "S", "Peces luminosos la rodean",
  "The siren underwater surrounded by a spiral school of silver fish over a coral reef.",
  "Wide underwater shot, camera static. The fish circle her. She turns slowly."),
 (36, "S", "Canta desde la superficie",
  "The siren half out of the water singing, concentric rings spreading on the sea, starry sky.",
  "Medium shot, slow push-in. She sings and rings of water spread outward."),
 (37, "O", "La voz lo atrapa: un remolino de luz rodea el barco",
  "A ring of glowing light on the water encircling Orion's galleon, seen from above.",
  "Top-down aerial, slow rotation. The ring of light closes gently around the ship."),
 (38, "O", "Intenta zarpar y mira atrás",
  "Orion at the helm of the departing ship, looking back over his shoulder toward the rock.",
  "Medium shot, camera static. He holds the wheel, hesitates and looks back."),
 (39, "O", "Gira el timón de regreso",
  "Close-up of Orion's hands spinning the ship's wheel hard, sea and moon behind.",
  "Close shot, camera static. His hands turn the wheel in one firm motion."),
 ("puente", "OS", "Interludio: ella lo guía entre rocas",
  "The siren swimming ahead of the galleon, leading it through a narrow passage between rocks at dawn.",
  "Wide shot from the ship's bow, slow forward glide. She swims ahead and looks back once."),
 ("puente", "", "Interludio: una cala escondida",
  "A hidden turquoise cove surrounded by cliffs and waterfalls, golden morning light, the galleon entering.",
  "Aerial wide shot, slow descent. The ship enters the cove. Waterfalls flow, birds fly."),
 ("puente", "S", "Interludio: bajo el agua, ruinas hundidas",
  "The siren swimming underwater past ancient sunken marble columns, shafts of turquoise light.",
  "Wide underwater shot, slow forward glide following her. Light shafts sway, small fish scatter."),
 ("puente", "O", "Interludio: él la contempla desde la cubierta",
  "Orion on deck looking down into clear turquoise water with wonder, morning light.",
  "High angle, slow push-in. Water reflections move over his face. His mouth stays closed."),
 (40, "S", "Coro final: canta al amanecer",
  "The siren singing on a rock in the hidden cove, golden sunrise behind her.",
  "Medium wide shot, slow orbit to the left. She sings, sunlight grows brighter."),
 (41, "O", "La escucha desde la barca",
  "Orion in the rowboat listening with a peaceful face, morning light.",
  "Medium close-up, camera static. He breathes deeply and smiles. His mouth stays closed."),
 (42, "O", "Hipnotizado ya sin miedo",
  "Close-up of Orion's calm eyes reflecting golden water.",
  "Extreme close-up, slow pull-back from his eyes to his face."),
 (43, "OS", "Sentados juntos mirando el mar",
  "Orion and the siren sitting side by side on the rock, seen from behind, a small space between them, sunrise.",
  "Wide shot from behind, slow push-in. Waves move. They stay seated."),
 (44, "S", "La voz en el aire",
  "Close-up of the siren singing joyfully, hair lifted by the breeze, bright sky.",
  "Close-up, camera static. She sings with a gentle smile, hair moving."),
 (45, "O", "Inspiración: escribe en su bitácora",
  "Orion writing in a leather logbook on the rock, quill in hand, the sea behind.",
  "Over-the-shoulder shot, slow push-in. The quill moves across the page. He pauses and looks up."),
 (46, "O", "Echa el ancla",
  "Orion releasing the iron anchor over the side of the galleon in the calm cove.",
  "Medium shot, camera static. The anchor chain runs out and the anchor splashes into the water."),
 (47, "OS", "El barco anclado junto a su roca",
  "The galleon anchored peacefully beside the siren's rock in the cove, both small figures, soft light.",
  "Wide shot, very slow pull-back. The ship rocks gently."),
 (48, "OS", "Paz: descansan al atardecer",
  "Orion and the siren resting near each other on the shore at sunset, serene faces, modest distance.",
  "Medium wide shot, camera static. Gentle waves reach the rock. They stay still."),
 (49, "O", "Paz en su rostro",
  "Close-up of Orion with eyes closed and a deeply peaceful face, warm sunset light.",
  "Close-up, slow push-in. He opens his eyes slowly."),
 (50, "", "Hogar: una cabaña con la ventana encendida en la roca",
  "A small stone cottage with a warm lit window on a rocky islet at dusk, the galleon moored beside it.",
  "Wide shot, slow push-in toward the window. Smoke curls from the chimney. Water shimmers."),
 (51, "S", "Mi mar: ella nada en agua luminosa",
  "The siren swimming in softly glowing blue water at night, seen from above.",
  "Top view, slow rise. She glides, leaving a trail of light."),
 (52, "OS", "Mi navegar: navegan juntos",
  "The galleon sailing under the stars with the siren swimming beside the bow, Orion looking down at her.",
  "Wide tracking shot alongside. Ship and siren move forward together."),
 (53, "O", "Mi estrella polar",
  "Silhouette of Orion on the bow pointing to one brilliant north star in a deep blue sky.",
  "Wide shot, slow tilt up from Orion to the star. The star twinkles brighter."),
 ("cierre", "", "Cierre: el galeón se aleja bajo las estrellas",
  "A galleon far away on a calm moonlit sea under a sky full of stars, one star brighter than the rest.",
  "Extreme wide shot, very slow pull-back. The ship drifts toward the horizon."),
]

# Correcciones a la alineacion automatica (VERIFICAR A OIDO): verso -> {campo: segundos}
AJUSTES = {18: {"start": 78.0}, 39: {"end": 160.5}}
# Segundo en que empieza el plano de cierre, despues del ultimo verso.
INICIO_CIERRE = 226.5


def tiempos():
    segs = json.loads((AQUI / "letra.srt.json").read_text(encoding="utf-8"))
    versos = {i + 1: s for i, s in enumerate(segs)}
    for v, cambios in AJUSTES.items():
        versos[v].update(cambios)
    assert max(t[0] for t in TOMAS if isinstance(t[0], int)) == len(segs), "la letra cambio"
    inicios = []
    grupos = []
    for t in TOMAS:
        if not grupos or grupos[-1][0] != t[0]:
            grupos.append([t[0], []])
        grupos[-1][1].append(t)
    for clave, tomas in grupos:
        if clave == "intro":
            ini = PORTADA
        elif clave == "puente":
            ini = versos[39]["end"]
        elif clave == "cierre":
            ini = INICIO_CIERRE
        else:
            ini = versos[clave]["start"]
        inicios.append(ini)
    out = []
    for k, (clave, tomas) in enumerate(grupos):
        ini = inicios[k]
        fin = inicios[k + 1] if k + 1 < len(grupos) else DUR_AUDIO
        paso = (fin - ini) / len(tomas)
        for j, t in enumerate(tomas):
            letra = versos[clave]["text"] if isinstance(clave, int) else f"({clave})"
            out.append((ini + j * paso, paso, letra, t))
    return out


def main():
    filas, md = [], [
        "# Canto de sirena — guion de tomas (borrador 1)", "",
        "Imagen: Artistly, 16:9 (1344×768). Video: VideoExpress, 16:9, «Video Only (No Sound)», "
        "duración manual, sin mejora automática y sin galería pública.", ""]
    for n, (ini, dur, letra, t) in enumerate(tiempos(), 1):
        _, quien, es, img, vid = t
        prompt = " ".join([img, *[PERSONAJES[c] for c in quien], ESTILO])
        fila = dict(id=f"{n:02d}", t=round(ini, 2), dur=round(dur, 2), letra=letra,
                    escena=es, personajes=quien, prompt_imagen=prompt, prompt_video=vid)
        filas.append(fila)
        aviso = ""
        if dur > 5:
            aviso = "  ⚠ pasa de 5 s"
        elif dur < 1.5:
            aviso = "  ⚠ muy corta"
        md += [f"## {fila['id']} · {int(ini//60)}:{ini%60:04.1f} · {dur:.1f} s{aviso}",
               f"**{letra}** — {es}", "", "Imagen:", "```", prompt, "```",
               "Video:", "```", vid, "```", ""]
    (AQUI / "guion.json").write_text(json.dumps(filas, ensure_ascii=False, indent=1), encoding="utf-8")
    (AQUI / "guion.md").write_text("\n".join(md), encoding="utf-8")
    largas = [(f["id"], f["dur"]) for f in filas if f["dur"] > 5]
    cortas = [(f["id"], f["dur"]) for f in filas if f["dur"] < 1.5]
    print(len(filas), "tomas")
    print("mas de 5 s:", largas)
    print("menos de 1.5 s:", cortas)


if __name__ == "__main__":
    main()
