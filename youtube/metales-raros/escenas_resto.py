"""Escribe scenes_resto.json: las cámaras que siguen a las tres piloto, con título, número y audio."""
import json

base = json.load(open("scenes.json", encoding="utf-8"))
# id, título, número en la colección (None = fuera del álbum), audio, escena
C = [
 ("cobalt", "Cobalt", 2, "Cobalto_6cf22adf", "The chamber of deep blue: walls streaked with luminous cobalt blue veins and turquoise light, on low rock ledges rounded clusters of polished deep blue metallic crystals with silver highlights, a few small floating blue light motes drifting over the water."),
 ("dysprosium", "Dysprosium", 3, "Disprosio_0d2eb8c2", "The chamber of magnetic arches: graceful arches and spiralling ribbons of polished silver metal shards suspended in the air by invisible magnetic force, following curved field lines, soft lime green and violet light between them."),
 ("erbium", "Erbium", 4, "Erbio_71afd9a8", "The chamber of rose light: tall slender pink rose glass prisms and polished pinkish silver metal pillars rising from rock islands, thin threads of soft pink light travelling upward like optical fibres, turquoise mist around them."),
 ("scandium", "Scandium", 5, "Escandio_998985b2", "The chamber of light bridges: slender elegant arches of pale silver metal spanning the water like delicate bridges, airy and very light structures, warm golden dawn light entering from a high opening, turquoise and violet shadows."),
 ("gadolinium", "Gadolinium", 25, "Gadolinio_025360c8", "The chamber of frost and magnet: a cool pale blue hollow where fine needles of silver metal stand in flower-like rosettes pointing toward one glowing sphere of white light, delicate frost crystals on the rocks, fresh and bright."),
 ("holmium", "Holmium", 8, "Holmio_1a793924", "The chamber of the lens: a large ring of polished metal and a few clear amber and rose crystal lenses floating over the water, bending soft beams of yellow and pink light into gentle circles on the walls."),
 ("indium", "Indium", 9, "Indio_6754f5ed", "The chamber of indigo mirrors: soft silver metal flowing in smooth folded sheets like liquid silk down the rock walls into pools, mirror surfaces reflecting indigo and violet neon light."),
 ("iridium", "Iridium", 10, "Iridio_e86b5b3d", "The chamber of rainbow sheen: large dense polished metal boulders with iridescent oil-slick rainbow colours on their surfaces, tiny bright starlike glints above them, a soft prismatic glow on the water."),
 ("ytterbium", "Ytterbium", 11, "Iterbio_0fbffc85", "The chamber of slow time: several concentric thin rings of pale silver metal hovering horizontally around a calm point of green light, like a serene orrery, evenly spaced droplets of light on the rings."),
 ("yttrium", "Yttrium", 12, "Itrio_01ba8af9", "The chamber of white lamps: clusters of pale silver metal and frosted white crystals glowing softly like lanterns on ledges at different heights, warm white light contrasting with teal and violet walls."),
 ("lanthanum", "Lanthanum", 13, "Lantano_37b24bca", "The hidden chamber: a great half open curtain of thin silver metal plates like leaves revealing a bright secret passage behind, soft green light spilling through, inviting discovery."),
 ("lithium", "Lithium", 14, "Litio_0bcd65a9", "The chamber of light on water: small smooth rounded silvery pebbles, organic polished nuggets like river stones, floating gently on the surface of a turquoise pool, fizzing tiny bubbles of light around them, soft crimson and pink glow at their edges."),
 ("lutetium", "Lutetium", 15, "Lutecio_42ad373e", "The chamber of the last pearl: one compact cluster of perfectly smooth heavy silver spheres nested in a natural stone bowl on a small island, a column of soft golden light falling on them from above."),
 ("niobium", "Niobium", 16, "Niobio_6f1bed70", "The chamber of anodized colours: tall twisted plates of metal with vivid anodized gradients of blue, purple, gold and teal standing in the water like sculptures, colourful reflections."),
 ("osmium", "Osmium", 17, "Osmio_3e2d0953", "The chamber of weight and calm: massive bluish silver faceted metal blocks resting half submerged and perfectly still, deep sapphire and teal light, wide gentle ripples around each block."),
 ("promethium", "Promethium", 18, "Prometio_1957c90f", "The chamber of the gentle flame: a floating soft green and blue flame-like glow inside a cage of thin golden metal filaments, small warm green lights scattered on the walls like fireflies."),
 ("rhenium", "Rhenium", 19, "Renio_98807acc", "The chamber of the warm forge: curved silver metal turbine-like blades arranged in a flower spiral, glowing warm orange at their cores without fire damage, turquoise mist and violet shadows around."),
 ("ruthenium", "Ruthenium", 20, "Rutenio_003405bf", "The chamber of ruby branches: branching tree-like silver metal dendrites growing from the rock with tiny glowing ruby red and amber nodes like fruit, mirrored in teal water."),
 ("samarium", "Samarium", 21, "Samario_190b54f4", "The chamber of attraction: two large polished metal forms facing each other across the water, linked by many thin glowing golden and violet curved lines of force, small metal filings floating along the lines."),
 ("tantalum", "Tantalum", 22, "Tantalio_9e366c42", "The chamber of patient drops: smooth blue grey metal coils and spirals standing on rock pedestals, clear water cascading softly over them in thin sheets without rusting them, cool cyan light."),
 ("terbium", "Terbium", 23, "Terbio_39c98ef7", "The chamber of green radiance: mineral formations and silver metal crystals fluorescing vivid emerald green from within, the green light dancing on the walls with soft violet accents."),
 ("thulium", "Thulium", 24, "Tulio_31bafb9e", "The chamber of the northern glow: ribbons of soft aurora-like blue and green light flowing across the high ceiling above small pale silver metal outcrops, peaceful and wide."),
]
base["scenes"] = [{"id": i, "titulo": t, "numero": n, "audio": a, "seed": 7100 + 13 * k, "prompt": p}
                  for k, (i, t, n, a, p) in enumerate(C)]
json.dump(base, open("scenes_resto.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(C))
