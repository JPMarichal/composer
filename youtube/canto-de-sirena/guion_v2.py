"""Guion v2: la metafora del autor (el bravo rendido por lo sencillo, como el unicornio ante la doncella).

Reutiliza los tiempos de build_guion.py (v1 se conserva) y solo cambia lo necesario.
Uso:  python guion_v2.py     -> guion_v2.md y guion_v2.json
"""
import json

import build_guion as g

ELLA = ("The siren, a graceful woman in her late twenties with a gentle mature face, fair olive "
        "Mediterranean skin and long wavy dark auburn hair, wearing a simple long-sleeved high-neck "
        "pale linen top; below the waist she has a long silver-green fish tail instead of legs.")

# Registro visual por tramo: (ultima toma del tramo, nombre, estilo)
FASES = [
    (16, "Bravura", "Epic low angle, hard dramatic light, storm contrast, the captain dominates the frame."),
    (47, "Fascinación", "Softer light, shallow depth of field, moonlit blues, quiet atmosphere."),
    (62, "Entrega", "Warm gentle light, calm sea, intimate and serene, soft gold and pale blue."),
]

# toma v1 -> (presencia de ella, escena, prompt de imagen, prompt de video)
# presencia: "" ausente · "senal" solo un indicio · "sugerida" parcial · "visible"
CAMBIOS = {
 17: ("", "Vuelve la cabeza en su cubierta: ha oído algo",
      "Close-up of Orion standing at the wooden rail on the deck of his old sailing galleon at night, ropes and canvas sails behind him, head turned sharply over his shoulder toward the open sea, hand cupped behind his ear, eyes widening, faint turquoise glow rising from the water.",
      "Close-up, slow push-in. He turns his head toward the sea and lifts his hand behind his ear. Ropes sway. His mouth stays closed."),
 18: ("senal", "Primera señal: un destello en el agua y unos cabellos que se hunden",
      "A single soft ripple of golden light on black water, a few strands of long hair slipping beneath the surface.",
      "Close shot on the water, camera static. The hair sinks and the ring of light widens."),
 19: ("sugerida", "Canta de espaldas, pequeña, lejos",
      "Far away, the small backlit shape of a woman seen from behind, sitting on a sea rock under the moon.",
      "Wide shot, very slow push-in. Her hair sways in the breeze. Mist drifts. She keeps her back turned."),
 20: ("sugerida", "La voz es un gesto sencillo: se acomoda un mechón",
      "Close detail from behind: a delicate hand with open fingers gliding a long loose lock of wavy dark auburn hair back behind the ear, the face turned away, fair olive skin, pale linen sleeve, a full moon over the open sea.",
      "Extreme close-up, camera static. The fingers slide the lock of hair back slowly."),
 23: ("senal", "El barco va solo hacia una roca vacía con una cinta clara",
      "The galleon drifting toward an empty moonlit rock where a thin pale ribbon flutters.",
      "Wide shot, slow lateral move. The ship drifts closer. The ribbon flutters."),
 24: ("senal", "Un ruiseñor junto al borde de su vestido",
      "A small nightingale singing on a wet rock beside the trailing edge of a pale linen gown.",
      "Close shot, camera static. The nightingale sings and hops once. The fabric stirs."),
 26: ("sugerida", "Rema hacia ella; solo se adivina su silueta",
      "Orion rowing a small boat toward a rock, the blurred silhouette of a seated woman in the foreground.",
      "Medium shot over her shoulder, camera static. He rows two strokes, then lets the oars rest."),
 29: ("sugerida", "Lo sencillo: una mano que ofrece una caracola",
      "Two delicate open hands offering a small plain seashell, soft morning light, nothing else in focus.",
      "Close shot, slow focus on the shell. The hands move forward gently."),
 30: ("senal", "A astillas: un pétalo cae y agrieta el mascarón guerrero",
      "An old wooden figurehead of an armored warrior, a thin crack opening across its breastplate where a white petal rests.",
      "Close shot, slow push-in. The crack spreads and small splinters fall. The petal stays."),
 35: ("sugerida", "En el reflejo, apenas ojos y sonrisa",
      "Below mirror-still water, the faint reflection of gentle eyes and a soft smile broken by ripples.",
      "Top view, camera static. A ripple crosses, the reflection appears for a moment and blurs."),
 36: ("senal", "Algo nada junto al casco",
      "A silver tail fin breaking the moonlit surface beside the hull of a galleon.",
      "Medium shot along the hull, camera static. The fin rises once and dives. Rings spread."),
 38: ("sugerida", "Bajo el agua, su mano busca la de él",
      "Underwater, Orion fully dressed reaching toward a delicate hand that enters the frame, her face unseen.",
      "Close underwater shot, camera static. The two hands approach and stop just before touching."),
 39: ("sugerida", "Silueta entre peces",
      "The distant graceful silhouette of a woman of the sea among a spiral of silver fish, light shafts.",
      "Wide underwater shot, camera static. The fish circle. The silhouette turns slowly."),
 40: ("sugerida", "Perfil a contraluz cantando",
      "Backlit profile of a young woman half out of the water singing, starry sky, features in soft shadow.",
      "Medium shot, slow push-in. Her lips move gently and rings of water spread."),
 41: ("senal", None, None, None),
 44: ("sugerida", "Interludio: ella abre camino, cabello y estela",
      "A wake of light and flowing long hair just under the surface, leading a galleon between rocks at dawn.",
      "Wide shot from the bow, slow forward glide. The wake moves ahead of the ship."),
 46: ("sugerida", "Interludio: silueta entre ruinas hundidas",
      "A small far silhouette of a woman of the sea passing behind ancient sunken columns, turquoise light.",
      "Wide underwater shot, slow forward glide. She disappears behind a column."),
 48: ("visible", "Primera vez que la vemos: sencilla, serena",
      "A young woman of the sea sitting on a rock at sunrise, quietly combing her hair, soft half smile.",
      "Medium shot, slow push-in. She runs a plain shell comb through her hair and looks up."),
 49: ("", "Él baja la mirada, desarmado",
      "Orion in the rowboat, coat open to the breeze over a buttoned shirt, lowering his gaze with a shy smile.",
      "Medium close-up, camera static. He lowers his eyes and smiles. His mouth stays closed."),
 51: ("", "Fascinado: sin pestañear",
      "Orion kneeling in the shallow water, looking up with quiet wonder.",
      "Medium shot, slow push-in from slightly above. He stays still while small waves pass."),
 52: ("visible", "Canta con una sonrisa",
      "Close-up of her singing with a tender smile, hair lifted by the breeze, bright sky.",
      "Close-up, camera static. She sings softly, hair moving."),
 54: ("", "«No voy»: deja el sable sobre la arena por voluntad propia",
      "Orion's hands laying his cutlass down on wet sand, calm morning light.",
      "Close shot, camera static. He sets the cutlass down and withdraws his hands. A small wave touches the blade."),
 55: ("visible", "El unicornio y la doncella: reclina la cabeza junto a ella",
      "Exactly two people on a quiet beach, one siren and one man. The siren, a graceful woman in her late twenties with a gentle mature face, long wavy dark auburn hair and a simple long-sleeved high-neck pale linen top, sits upright on a flat rock at the water's edge; instead of legs she has a long silver-green fish tail curving into the shallow waves. The only man, a sea captain about 35 with olive skin, dark wavy hair tied back, short neat beard, deep blue coat with brass buttons, buttoned linen shirt, dark trousers and tall boots, kneels on the wet sand below her, eyes closed, resting his cheek on her lap in complete surrender. She looks down tenderly and strokes his hair. His cutlass lies on the sand. Full view of both figures.",
      "Medium wide shot, very slow push-in. He closes his eyes. Her hand strokes his hair once."),
 56: ("visible", "Paz: juntos, vistos de espaldas",
      "Orion and the young woman of the sea sitting side by side seen from behind, facing a calm sunset.",
      "Wide shot from behind, camera static. Waves move. They stay seated."),
 58: ("sugerida", "Hogar: su mano sobre la de él",
      "A delicate hand resting over a sailor's weathered hand on the wooden rail of the ship, warm lantern light.",
      "Close shot, slow push-in. His fingers turn and hold hers."),
 59: ("sugerida", "Mi mar: su estela luminosa",
      "Seen from above, the graceful shape of her swimming in softly glowing night water, face unseen.",
      "Top view, slow rise. She glides, leaving a trail of light."),
 60: ("senal", "Mi navegar: siguen viaje con la estela a proa",
      "The galleon sailing under the stars with a glowing wake leading just ahead of its bow.",
      "Wide tracking shot alongside. The ship follows the glowing wake."),
}


def presencia_v1(n, quien):
    return "visible" if "S" in quien else ""


SENTIDO = ("**Sentido (del autor):** el hombre que cree poderlo todo queda conquistado, por imprudente, "
           "por algo encantador y sencillo, como el unicornio ante la doncella. Ella representa a todas "
           "las mujeres: sencilla, femenina, delicada, casi siempre sugerida.")
# tomas cuyo prompt ya describe a cada quien: no se les agrega la ficha de personaje
SIN_FICHA = set()


def main(version="2"):
    g.PERSONAJES["S"] = ELLA
    filas, md = [], [
        f"# Canto de sirena — guion de tomas (versión {version})", "", SENTIDO, "",
        "Imagen: Artistly, 16:9 (1344×768). Video: VideoExpress, 16:9, «Video Only (No Sound)», "
        "duración manual, sin mejora automática y sin galería pública.", ""]
    fase_previa = None
    for n, (ini, dur, letra, t) in enumerate(g.tiempos(), 1):
        _, quien, es, img, vid = t
        presencia = presencia_v1(n, quien)
        if n in CAMBIOS:
            presencia, es2, img2, vid2 = CAMBIOS[n]
            if es2:
                es, img, vid = es2, img2, vid2
                # solo llevan descripcion de personaje los que se ven en la toma
                quien = "O" if "Orion" in img else ""
                if presencia == "visible" or (presencia == "sugerida" and "woman" in img):
                    quien += "S"
                # si la escena ya describe a cada quien, repetir la ficha duplica personajes
                if img.startswith("Exactly ") or n in SIN_FICHA:
                    quien = ""
        fase, estilo = next((f, e) for tope, f, e in FASES if n <= tope)
        partes = [img, *[g.PERSONAJES[c] for c in quien],
                  "Cinematic photorealistic film still, 16:9.", estilo]
        fila = dict(id=f"{n:02d}", t=round(ini, 2), dur=round(dur, 2), letra=letra, fase=fase,
                    presencia=presencia, escena=es, prompt_imagen=" ".join(partes), prompt_video=vid)
        filas.append(fila)
        if fase != fase_previa:
            md += [f"# {fase}", ""]
            fase_previa = fase
        marca = f" · ella: {presencia}" if presencia else ""
        aviso = "  ⚠ pasa de 5 s" if dur > 5 else "  ⚠ muy corta" if dur < 1.5 else ""
        md += [f"## {fila['id']} · {int(ini//60)}:{ini%60:04.1f} · {dur:.1f} s{marca}{aviso}",
               f"**{letra}** — {es}", "", "Imagen:", "```", fila["prompt_imagen"], "```",
               "Video:", "```", vid, "```", ""]
    (g.AQUI / f"guion_v{version}.json").write_text(json.dumps(filas, ensure_ascii=False, indent=1), encoding="utf-8")
    (g.AQUI / f"guion_v{version}.md").write_text("\n".join(md), encoding="utf-8")
    print(len(filas), "tomas")
    for p in ("visible", "sugerida", "senal"):
        ids = [f["id"] for f in filas if f["presencia"] == p]
        print(p, len(ids), ids)
    print("primera aparicion:", next(f["id"] for f in filas if f["presencia"]))
    for f in filas:
        print(f["id"], f["presencia"] or "-", "|", f["escena"])


if __name__ == "__main__":
    main()
