"""Guion v4: ella aislada mar adentro, en silueta; el bravo enfrenta monstruos; se reutiliza el storyboard.

Decisiones del autor sobre las pruebas:
  - Nada de playa ni de traje de epoca. Ella esta sola en medio del mar, dificil de descubrir,
    en reposo y sin percibirlo. El queda lejos, en su barco.
  - Las imagenes del storyboard anterior de Artistly se regeneran o combinan: ya tienen el caracter
    bravio. Quiere verlo enfrentarse a Krakens y demas.
  - Se combinan clips animados con tomas fijas (p. ej. sostener el ultimo cuadro en la 61).
Reutiliza v1-v3, que se conservan.
Uso:  python guion_v4.py     -> guion_v4.md y guion_v4.json
"""
import guion_v3 as v3

v2 = v3.v2
v2.SENTIDO += (" Ella está sola mar adentro, en silueta, difícil de descubrir y en reposo; nada de playa. "
               "Se combinan clips y cuadros fijos.")

NUEVAS = {
 11: ("", "Orion hace frente a la serpiente marina",
      "Orion with a raised cutlass standing his ground on the deck, face to face with the head of a huge sea serpent rising beside the ship, storm spray.",
      "Low angle, slow push-in. The serpent lunges closer. Orion swings the cutlass once and holds his ground."),
 12: ("", "Orion combate al kraken",
      "Orion slashing with a cutlass at a giant kraken tentacle that coils over the rail of his galleon, other tentacles rising from the stormy sea.",
      "Medium wide shot, handheld shake. He slashes at the tentacle, it recoils, spray bursts across the deck."),
 55: ("sugerida", "Rendido en su cubierta; ella, lejos, no lo percibe",
      "Exactly two people. Wide shot at twilight on the open sea, no beach, no land. Left foreground: on the deck of an anchored old sailing galleon, a sea captain with dark wavy hair tied back and deep blue coat with brass buttons kneels behind the rail with bowed head, his cutlass laid on the planks. Far to the right, tiny, a lone low flat rock barely above deep water with the small pure black backlit silhouette of a long haired figure resting on it, seen from behind, hard to notice.",
      "Wide shot, very slow push-in. The captain lowers his head. The distant silhouette stays still. Sea rolls, twilight deepens."),
 56: ("sugerida", "Paz: él la contempla desde la borda",
      "Exactly two people. Wide shot at twilight on the open sea, no land, viewed from behind the man: a sea captain with dark wavy hair tied back and deep blue coat sits at the wooden rail of his anchored galleon. Very far away, tiny, a lone flat rock with the pure black backlit silhouette of a long haired figure resting on it, facing the fading sunset.",
      "Wide shot from behind, camera static. Waves move, rigging sways. Neither of them turns."),
 58: ("sugerida", "Hogar: la mano en la borda, ella a lo lejos",
      "Exactly two people. Foreground: a sailor's weathered hand with a deep blue coat cuff resting on the wooden rail of a sailing ship. Background: wide empty calm sea at twilight and, very far away, a lone low rock with the tiny dark silhouette of a long haired woman resting on it, barely visible.",
      "Close foreground, very slow push-in toward the distant rock. The hand rests still. The silhouette does not move."),
}

# toma -> escena(s) del lote del pirata en Artistly (2-nov-2026) que sirven de base
REUTILIZAR = {
 2: ("7", "de pie en cubierta al atardecer"),
 4: ("6", "entre rocas y rompientes"),
 8: ("5", "al timón"),
 9: ("8", "jalando un cabo en la tormenta"),
 10: ("9", "oleaje y relámpago"),
 14: ("41 o 32", "frente a su galeón"),
 27: ("21 o 29", "catalejo bajo la luna / constelaciones"),
 32: ("24", "firme ante el mar en calma"),
 42: ("40", "vuelve la vista desde la borda"),
 57: ("13", "sereno frente al mar; acercar en el montaje"),
}

if __name__ == "__main__":
    v2.CAMBIOS.update(v3.NUEVAS)
    v2.CAMBIOS.update(NUEVAS)
    v2.SIN_FICHA.update(v3.NUEVAS)
    v2.SIN_FICHA.update(n for n, c in NUEVAS.items() if c[2].startswith("Exactly"))
    v2.main(version="4")
    lineas = ["", "# Imágenes del storyboard que se pueden reaprovechar", "",
              "Revisarlas a tamaño completo antes de usarlas (algunas traen piezas repetidas en el cinturón).", ""]
    lineas += [f"- Toma {t:02d}: escena {e} — {d}" for t, (e, d) in sorted(REUTILIZAR.items())]
    ruta = v2.g.AQUI / "guion_v4.md"
    ruta.write_text(ruta.read_text(encoding="utf-8") + "\n".join(lineas) + "\n", encoding="utf-8")
