"""Tabla y escenas de «Ya no te dejaré», versión 4 (la espera y el reencuentro). Plan: PLAN_narrativo.md.

Escribe tabla.json (tiempos, para el montaje) y scenes.json (prompts, para ComfyUI). Uso: python build_tabla.py
Tipos: P = con personas, N = sin personas, C = portada o tarjeta (se componen aparte).
Reglas del autor (2026-12-01): jóvenes, sin sombrero, sin lujos; ella con falda modesta, bonita y sencilla;
ambiente cálido (sin frío ni nieve); más personas que paisajes; sueños del reencuentro con luz dorada.
"""
import json, os

os.chdir(os.path.dirname(os.path.abspath(__file__)))

HER = ("a young woman in her twenties with long dark hair, wearing a modest, pretty, simple calf-length dusty-rose cotton skirt "
       "and a plain cream blouse, no hat, no jewelry")
HIM = ("a young man in his late twenties with short dark hair and no hat, wearing a worn blue cotton work shirt with rolled sleeves, "
       "faded jeans and scuffed boots, no jewelry")
STYLE_P = ("Cinematic natural photograph, realistic and intimate with a subtle poetic touch, warm soft natural light, "
           "rich harmonious color, shallow depth of field, perfectly clean and sharp image with no noise and no grain, "
           "natural unposed faces with clearly readable emotion, only the people explicitly mentioned appear and nobody else, "
           "modest everyday clothes, no coffee, no text, no letters, no numbers. ")
STYLE_N = ("Cinematic natural photograph, realistic and quiet with a subtle poetic touch, warm soft natural light, "
           "rich harmonious color, shallow depth of field, perfectly clean and sharp image with no noise and no grain, "
           "no coffee, no text, no letters, no numbers. ")
SUENO = "Delicate watercolor painting on textured paper, dreamlike memory of the future, loose gentle brush strokes, translucent warm golden washes, soft pigment bleeding at the edges, readable tender faces, no coffee, no text, no letters, no numbers. "
C = "Palette of warm gold and soft sky blue. "
D = "Palette of warm amber lamplight and deep blue evening. "
M = "Palette of fresh morning greens and warm gold. "

# (id, t, letra, tipo, texto)
S = [
 ("00_portada", 0.0, "(portada)", "C", ""),
 ("01_pueblo_manana", 3.5, "(intro)", "N", C + "A wide view of a small modest town street at early morning, simple low whitewashed houses, a bicycle leaning on a wall, laundry hanging in a yard, soft golden sunlight, nobody in the street"),
 ("02_ella_ventana_te", 9.0, "(intro)", "P", C + f"{HER} stands at the window of her modest home holding a clay cup of tea, face visible in profile, a quiet longing thoughtful expression, soft morning light on her face"),
 ("03_el_fin_turno", 14.5, "(intro)", "P", C + f"{HIM} sits on an upturned crate at a construction site at dawn after a night shift, work gloves in his hands, tired but gentle expression, first warm light, dust in the air"),
 ("04_litera_foto", 20.0, "(intro)", "N", D + "A simple bunk bed in a small shared workers' room, a small printed photograph of a young woman pinned to the wall above the pillow, a worn canvas bag on the floor, warm lamp light"),
 ("05_el_mira_foto", 26.2, "En enero", "P", D + f"{HIM} sitting on the edge of a bunk holding a small printed photograph in both hands, looking at it with tenderness and longing, warm lamp light, close shot"),
 ("06_camino_despejado", 30.4, "Cuando no haya hielo", "N", C + "A wide dirt road winding through green sunlit fields toward the horizon under a clear sky, warm morning light, no people, no vehicles"),
 ("07_nubes_se_abren", 34.1, "Cuando se abra el cielo", "N", C + "Clouds parting over the rooftops of a small town to reveal blue sky and warm golden rays of sunlight, hopeful mood"),
 ("08_sueno_puerta", 37.4, "¡Te veré!", "P", SUENO + f"{HER} seen from behind in a modest hallway as the front door opens in front of her flooding the room with golden light, her hands raised to her chest, the silhouette of a young man in the doorway"),
 ("09_calendario", 40.2, "En enero", "N", C + "A paper wall calendar hanging on a plain wall with many days crossed out with simple pencil marks, a pencil hanging on a string, warm window light, no readable numbers"),
 ("10_ella_tacha_dia", 44.1, "Para el año nuevo", "P", C + f"{HER} crossing out a day on a wall calendar with a pencil, a small hopeful smile, warm morning light from the window"),
 ("11_aves_cruzan", 48.2, "Emprendiendo el vuelo", "N", C + "A flock of small birds flying across a wide clear warm sky at sunrise above rooftops"),
 ("12_sueno_corre", 50.6, "Yo regresaré", "P", SUENO + f"{HER} runs smiling toward {HIM} along a sunlit dirt road with his canvas bag on his shoulder, he opens his arms, pure joy on both faces"),
 ("13_el_trabaja", 55.1, "En enero", "P", C + f"{HIM} carrying a sack of cement at a construction site at sunrise, determined calm expression with a trace of a smile, golden light"),
 ("14_ella_foto_mesa", 57.9, "Me verás de nuevo", "P", C + f"{HER} sitting at a modest kitchen table holding a small printed photograph, gazing at it with a tender longing smile, warm window light"),
 ("15_sueno_frentes", 61.6, "Me uniré a tu aliento", "P", SUENO + f"Close shot of {HER} and {HIM} with foreheads touching and eyes closed, soft peaceful smiles"),
 ("16_foto_bolsillo", 64.5, "Ya no te dejaré", "P", D + f"Close shot of {HIM} tucking a small folded photograph into the chest pocket of his work shirt, a resolute and tender expression"),
 ("17_camisa_tendida", 67.5, "En enero", "N", C + "A worn blue cotton work shirt hanging on a clothesline in a small yard, swaying in the warm sun"),
 ("18_autobus_noche", 71.4, "En enero", "N", D + "An old passenger bus driving at night on a country road, its lit windows glowing warm yellow, a dark blue sky with a thin warm strip at the horizon, no readable text"),
 ("19_ella_ventana_tarde", 75.2, "En enero", "P", D + f"{HER} leaning on the window frame looking out at the street at dusk, waiting, a thoughtful longing expression, a warm lamp behind her"),
 ("20_sueno_cara_a_cara", 78.3, "Aquí estaré", "P", SUENO + f"{HER} and {HIM} standing very close in a sunlit doorway, looking into each other's eyes, quiet and serene"),
 ("21_el_cuenta_billetes", 82.6, "En enero", "P", D + f"{HIM} counting a few worn banknotes at a small table in a shared room under a lamp, a hopeful look"),
 ("22_mesa_para_uno", 85.9, "En enero", "N", C + "A simple wooden table set for one: one plate, one clay cup, one chair, a second chair empty and pushed in, warm window light"),
 ("23_sueno_mesa_dos", 89.9, "En enero", "N", SUENO + "The same simple wooden table set for two with two plates and two clay cups, two chairs and a small jar of wildflowers, warm morning light, no people at all, empty chairs"),
 ("24_ella_marco_puerta", 92.1, "Y no me iré", "P", D + f"{HER} standing in the doorway of her modest home with one hand on the frame, looking outward with longing, warm evening light, a single person alone in the frame, nobody else, no second woman, no reflection"),
 ("25_calendario_mas", 95.0, "(interludio)", "N", C + "A paper wall calendar with many more days crossed out and only a few left, warm window light, no readable numbers"),
 ("26_colinas_cambian", 99.8, "(interludio)", "N", M + "A wide countryside of gentle hills turning from green to gold, warm soft sunlight, no people"),
 ("27_brote_tronco", 104.6, "(interludio)", "N", M + "A small bright green sprout growing from the side of an old wooden tree stump, soft golden light, shallow depth of field"),
 ("28_ella_mercado", 109.5, "En enero", "P", C + f"{HER} at a small town market buying vegetables and bread for two, a gentle smile, a vendor's hands handing her the bread, warm daylight"),
 ("29_el_regalo", 112.7, "Cuando sea el momento", "P", C + f"{HIM} in a small shop choosing a modest gift, a simple red ribbon and a single small flower in his hand, a shy happy smile, alone in the shop, only him in the frame, no other person, no shopkeeper"),
 ("30_cama_sabanas", 116.5, "De cumplir mi anhelo", "N", C + "A simply made bed with fresh clean white sheets and a folded blanket in a modest bedroom, warm window light"),
 ("31_el_hace_maleta", 119.4, "¡Te veré!", "P", C + f"{HIM} packing a worn canvas bag on a bunk, folding a shirt, smiling to himself"),
 ("32_ella_espejo_falda", 122.9, "En enero", "P", C + f"A single person only: {HER}, seen from the side in a modest bedroom, smoothing the front of her modest, pretty, simple dusty-rose skirt with both hands and glancing down at it, a doubtful and hopeful expression, a small round mirror hanging on the wall far behind her, warm light"),
 ("33_brote_hojas", 126.5, "Como un renuevo", "N", M + "The small green sprout now with several fresh leaves, warm golden light falling on it, shallow depth of field"),
 ("34_el_sale_puerta", 130.3, "Que surge del suelo", "P", M + f"{HIM} stepping out of a door at dawn with a worn canvas bag over his shoulder, closing it behind him, smiling"),
 ("35_anden_reloj", 133.0, "Yo regresaré", "N", M + "An empty small train platform at dawn with a station clock, warm light, no people, no readable numbers"),
 ("36_ella_no_come", 136.2, "En enero", "P", D + f"{HER} at the kitchen table with an untouched plate of food, hands on her cheeks, a restless nervous expression, warm lamp"),
 ("37_el_frente_vidrio", 140.1, "Me verás de nuevo", "P", M + f"{HIM} on a train seat with his forehead against the window glass, bright eyes, anxious and eager, morning light on his face"),
 ("38_sueno_el_vela", 144.2, "Velaré tu sueño", "P", SUENO + f"{HIM} sitting beside a bed watching {HER} sleep peacefully, a tender expression, soft lamp glow"),
 ("39_ella_en_vela", 146.8, "Ya no te dejaré", "P", D + f"{HER} lying in bed awake in the dark with open eyes and a faint smile, soft light from the window"),
 ("40_tren_paisaje", 149.8, "En enero", "N", M + "A passenger train crossing green countryside at sunrise seen from a distance, golden light on the fields"),
 ("41_luces_pueblo", 153.7, "En enero", "N", M + "The warm lights of a small town at dawn seen through a train window, low rooftops"),
 ("42_calle_vacia", 157.9, "En enero", "N", M + "An empty quiet street of a small town at first light, a cat sitting on a low wall, warm light"),
 ("43_el_camina_rapido", 160.0, "Contigo estaré", "P", M + f"{HIM} walking quickly along a town street with his canvas bag, breathing fast, an eager smile, early golden light"),
 ("44_ella_oye_pasos", 164.4, "En enero", "P", D + f"{HER} frozen mid-step in a dim hallway, listening, her head turned toward the front door, wide eyes"),
 ("45_mano_picaporte", 167.9, "En enero", "P", D + f"Close-up of {HER} hand resting on a plain door handle from inside, not yet opening it, warm light from a window beside the door"),
 ("46_mano_a_tocar", 171.6, "En enero", "P", M + f"Close-up of {HIM} raised hand about to knock on a modest wooden door, his canvas bag at his feet, warm morning light"),
 ("47_umbral_se_miran", 173.9, "Yo ya no me iré", "P", M + f"The door is open: {HER} and {HIM} stand face to face in the doorway, looking at each other, disbelief and joy on their faces, happy tears, golden morning light"),
 ("48_abrazo", 177.0, "(final)", "P", M + f"{HER} and {HIM} embracing tightly in the doorway, her face against his shoulder, laughing and crying, golden light"),
 ("49_cena_de_dos", 184.0, "(final)", "P", D + f"{HER} and {HIM} laughing together at a modest table with two plates of simple food, relaxed and joyful, the canvas bag on the floor, warm lamp"),
 ("50_el_vela_de_verdad", 191.0, "(final)", "P", D + f"Night: {HIM} sitting beside {HER} who sleeps on a sofa under a blanket, he watches her tenderly, warm lamp"),
 ("51_manana_dos_tazas", 198.0, "(final)", "N", M + "Morning: a simple wooden table by the window with two clay cups of tea steaming and a small plant with open leaves on the windowsill, warm golden light"),
 ("52_cierre", 205.0, "(tarjeta final)", "C", ""),
]

tabla, escenas = [], []
for i, (sid, t, letra, kind, txt) in enumerate(S):
    tabla.append({"id": sid, "t": t, "letra": letra, "kind": kind, "ref": None})
    if kind in ("P", "N"):
        estilo = "" if txt.startswith(SUENO) else (STYLE_P if kind == "P" else STYLE_N)  # los sueños son acuarela
        escenas.append({"id": sid, "seed": 87000 + i * 13, "prompt": estilo + txt})
ts = [x["t"] for x in tabla]; assert ts == sorted(ts), "tiempos desordenados"
json.dump({"style": "", "width": 1920, "height": 1080, "scenes": escenas}, open("scenes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(tabla, open("tabla.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
prueba = [e for e in escenas if e["id"] in ("02_ella_ventana_te", "32_ella_espejo_falda", "47_umbral_se_miran")]
json.dump({"style": "", "width": 1920, "height": 1080, "scenes": prueba}, open("scenes_prueba.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
sueno = [e for e in escenas if e["id"] in ("08_sueno_puerta", "15_sueno_frentes")]
json.dump({"style": "", "width": 1920, "height": 1080, "scenes": sueno}, open("scenes_prueba_sueno.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(tabla), "filas;", len(escenas), "a generar;", len(prueba), "de prueba")
