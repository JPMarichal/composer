"""Guion v3: ella esta lejana, sobre una roca, ajena; el la oye y queda cautivo sin tocarla.

Decisiones del autor: sin cola; puede no estar vestida, siempre con decoro (el foco no es la
sensualidad); al final empieza a volver el rostro y se corta antes de que se crucen las miradas.
Reutiliza v1 (tiempos) y v2 (cambios), que se conservan.
Uso:  python guion_v3.py     -> guion_v3.md y guion_v3.json
"""
import guion_v2 as v2

# Ficha fija de ella dentro de cada prompt: el decoro se describe por lo que la cubre.
ELLA = ("a graceful woman in her late twenties, her very long wavy dark auburn hair covering her back "
        "and body like a cloak, white sea foam and waves covering her from the waist down, tasteful and "
        "serene like a classical painting, nothing revealing")
CAPITAN = ("a sea captain about 35 with olive skin, dark wavy hair tied back, short neat beard, deep blue "
           "coat with brass buttons, buttoned linen shirt, dark trousers and tall boots")

v2.SENTIDO += (" Él la oye y desde ahí queda cautivo. Ella está lejos, sobre una roca, ajena; no se tocan. "
               "Solo al final empieza a volver el rostro.")

# toma -> (presencia, escena, prompt de imagen, prompt de video)
NUEVAS = {
 19: ("sugerida", "Canta de espaldas, pequeña y lejos",
      f"Exactly one woman, very small in the distance, seen from behind on a lone sea rock under a full moon: {ELLA}.",
      "Wide shot, very slow push-in. Her hair sways, mist drifts, waves break on the rock. She keeps her back turned."),
 20: ("sugerida", "Por el catalejo: un mechón que ella acomoda",
      "View through a round brass spyglass, dark circular vignette: a delicate hand gliding a long lock of wavy dark auburn hair back behind the ear, face turned away, full moon over the sea.",
      "Static circular spyglass view with slight handheld tremble. The fingers slide the lock of hair back slowly."),
 23: ("senal", "El barco va solo hacia una roca envuelta en bruma",
      "A galleon drifting toward a lone rock half hidden in silver mist under the moon, nobody visible on it.",
      "Wide shot, slow lateral move. The ship drifts closer. Mist rolls over the rock."),
 24: ("senal", "Un ruiseñor junto a las puntas de su cabello",
      "A small nightingale singing on a wet rock beside the ends of long wavy auburn hair spilling from above.",
      "Close shot, camera static. The nightingale sings and hops once. The hair stirs in the breeze."),
 26: ("sugerida", "Rema hacia la roca; ella no lo advierte",
      f"Exactly two people far apart: in the foreground {CAPITAN} rowing a small boat, seen from behind; far away on a high rock, seen from behind, {ELLA}.",
      "Wide shot, camera static. He rows two strokes, then lets the oars rest. She never turns."),
 29: ("sugerida", "Lo sencillo: por el catalejo, ella escucha una caracola",
      "View through a round brass spyglass, dark circular vignette: delicate hands holding a small plain seashell up to long wavy auburn hair, face turned away, soft morning light.",
      "Static circular spyglass view. The hands lift the shell slowly to her ear."),
 31: ("", "Una caracola llega a su cubierta y la aprieta contra el pecho",
      f"Exactly one man, {CAPITAN}, holding a small plain seashell against his chest, eyes moist, tender expression, dawn light on deck.",
      "Medium close-up, slow push-in ending on his face. He closes his fingers around the shell and lowers his eyes."),
 35: ("sugerida", "En el reflejo, su silueta sobre la roca",
      "Reflection on mirror-still water of a distant seated woman on a rock with very long auburn hair, the image broken softly by ripples.",
      "High angle, camera static. A ripple crosses and the reflection appears for a moment and blurs."),
 36: ("senal", "La voz recorre el agua junto al casco",
      "Concentric rings of golden light travelling across moonlit water alongside the hull of a galleon.",
      "Medium shot along the hull, camera static. Rings of light arrive one after another and touch the ship."),
 38: ("sugerida", "Tiende la mano y no la alcanza",
      "A sailor's weathered hand with a deep blue coat cuff reaching toward a tiny distant figure with long auburn hair on a far rock, soft focus.",
      "Close shot, camera static, rack focus from his hand to the distant rock. The hand stops and slowly lowers."),
 39: ("sugerida", "Todo gira en torno a su roca",
      "A spiral school of silver fish around the base of a sea rock seen from underwater, the wavering shape of long auburn hair above the surface.",
      "Underwater shot looking up, camera static. The fish circle the rock."),
 40: ("sugerida", "Canta para sí, a contraluz",
      f"Exactly one woman in backlit profile on a sea rock at night, singing with closed eyes under the stars, face in soft shadow: {ELLA}.",
      "Medium wide shot, slow push-in. Her lips move gently. She does not look at the camera."),
 44: ("senal", "Interludio: la voz guía el barco entre los escollos",
      "A path of golden light on the water leading a galleon between dark rocks at dawn.",
      "Wide shot from the bow, slow forward glide along the path of light."),
 46: ("sugerida", "Interludio: las gaviotas rodean su roca",
      "A tall sea rock at golden hour circled by gulls, at its top a tiny seated figure with very long auburn hair seen from behind.",
      "Wide aerial shot, slow orbit. Gulls circle. The figure stays still."),
 48: ("visible", "La vemos por fin: se peina, sin saber que la miran",
      f"Exactly one woman seen across the water, sitting sideways on a sea rock at sunrise, slowly combing her hair with a plain shell comb, unaware of anyone: {ELLA}.",
      "Medium wide shot, slow push-in. She draws the comb through her hair and gazes at the horizon, never at the camera."),
 52: ("visible", "Canta para el mar",
      f"Exactly one woman in profile, eyes closed, singing softly toward the horizon, hair lifted by the breeze, bright sky: {ELLA}.",
      "Medium close shot in profile, camera static. She sings with a gentle smile, hair moving."),
 54: ("", "«No voy»: deja el sable al pie de la roca",
      "A sailor's hands with deep blue coat cuffs laying a cutlass down on wet sand at the foot of a sea rock, calm morning light.",
      "Close shot, camera static. He sets the cutlass down and withdraws his hands. A small wave touches the blade."),
 55: ("sugerida", "El unicornio y la doncella: rendido a sus pies, sin tocarla",
      f"Exactly two people far apart: low on the wet sand, {CAPITAN} kneels with bowed head, his cutlass lying beside him; high above him on the rock, looking away to sea, {ELLA}.",
      "Wide shot, very slow push-in. He lowers his head. She keeps looking at the sea."),
 56: ("sugerida", "Paz: él abajo, ella arriba, mirando el mismo mar",
      f"Exactly two people seen from behind facing a calm sunset: {CAPITAN} sits on the sand at the foot of a rock; high on the rock sits {ELLA}.",
      "Wide shot from behind, camera static. Waves move. Neither of them turns."),
 58: ("senal", "Hogar: su mano en la roca, el cabello apenas arriba",
      "A sailor's weathered hand resting on a warm wet rock while the ends of long wavy auburn hair hang just above, not touching, golden light.",
      "Close shot, slow push-in. The hair sways above the hand. They do not touch."),
 59: ("sugerida", "Mi mar: su reflejo en agua luminosa",
      "Top view of softly glowing night water reflecting the silhouette of a seated woman with very long hair on a rock.",
      "Top view, slow rise. Light shimmers across the reflection."),
 60: ("", "Mi navegar: ancla frente a su roca",
      "A galleon anchored at night facing a lone sea rock, one lantern lit on deck, the water softly glowing between them.",
      "Wide shot, slow lateral move. The ship rocks gently at anchor."),
 61: ("visible", "Mi estrella polar: empieza a volver el rostro",
      f"Exactly one woman, night, high on a sea rock beneath one brilliant north star, seen from behind, her face just beginning to turn over her shoulder, features still in shadow: {ELLA}.",
      "Medium shot, slow push-in. She slowly begins to turn her face over her shoulder. The shot ends before her eyes are seen."),
 62: ("", "Cierre: el galeón y la roca bajo la estrella",
      "A galleon and a lone sea rock far apart on a calm moonlit sea under a sky full of stars, one star brighter than the rest.",
      "Extreme wide shot, very slow pull-back. The water shimmers."),
}

if __name__ == "__main__":
    v2.CAMBIOS.update(NUEVAS)
    v2.SIN_FICHA.update(NUEVAS)
    v2.main(version="3")
