"""Tabla de escenas de «Ya no te dejaré» (una imagen por frase), versión 3: realista y poética, hielo solo en la espera.

Cada fila: (id, t, linea_srt, letra, tipo, texto). t = None -> toma el inicio de la línea del .srt (linea_srt).
tipo: P = con personas, N = sin personas, C = portada/tarjeta (se componen aparte).
Decisiones del autor (2026-11-16): enero SIN hielo («cuando no haya hielo»: el hielo ya pasó; solo un deshielo inicial); él sin sombrero y más jovial, menos formal;
poco surrealismo: escenas creíbles con un toque poético.
"""
import json

HER = "a young woman in a long mustard wool coat and a cream scarf with long dark loose hair"
HIM = "a cheerful young man with short tousled hair and no hat, wearing an olive-green casual jacket over a gray sweater and jeans"
BAG = "a worn canvas travel bag"
STYLE_P = ("Cinematic natural photograph, realistic and quiet with a subtle poetic touch, serene and hopeful mood, soft natural light, "
           "rich harmonious color, shallow depth of field, perfectly clean and sharp image with no noise and no grain, "
           "only the people explicitly mentioned appear and nobody else, long modest clothing, no text, no letters, no numbers. ")
STYLE_N = ("Cinematic natural photograph, realistic and quiet with a subtle poetic touch, serene and hopeful mood, soft natural light, "
           "rich harmonious color, shallow depth of field, perfectly clean and sharp image with no noise and no grain, wide composition, "
           "no text, no letters, no numbers. ")
GRIS = "Palette of soft warm gray, pale gold and light blue at a gentle dawn. "
AZUL = "Palette of light sky blue, warm gold sunlight and fresh greens. "
VERDE = "Palette of tender greens, soft ocher and morning light. "
AMBAR = "Palette of warm amber lamplight against night blue with a strip of dawn. "
ORO = "Palette of warm gold and spring green. "

S = [
 ("00_portada", 0.0, None, "(portada)", "C", ""),
 # introducción: la espera, todavía con hielo
 ("01_campo_vacio", 3.5, None, "(intro)", "N", GRIS + "A wide damp field at gentle golden dawn, the last small patches of melting snow among wet brown grass, a small light-wood house far away with one glowing window, soft warm light"),
 ("02_rio_corriendo", 9.0, None, "(intro)", "N", GRIS + "A clear river flowing calmly through a damp meadow at dawn, a few last pieces of ice melting at its banks, warm golden light on the water"),
 ("03_ventana_vaho", 14.5, None, "(intro)", "P", GRIS + f"{HER} seen from behind at the large front window of the small house, her warm breath fogging the glass, one fingertip drawing a small circle in the fog, warm interior light"),
 ("04_gota_vidrio", 20.0, None, "(intro)", "N", GRIS + "Extreme close view of a single water drop sliding down a clean window pane in the morning light, a blurred green-brown field and a golden sky outside"),
 ("05_sol_pequeno", None, 1, "En enero", "N", GRIS + "January sunrise, the sun a pale golden disk rising over a damp field, long soft shadows, a small house in the distance with a lit window"),
 # V1: deshielo
 ("06_ultimo_hielo", None, 2, "Cuando no haya hielo", "N", GRIS + "A stream running clear and fast through a damp meadow, around its last small floating piece of ice melting away in the golden light, patches of green grass on both banks"),
 ("07_cielo_se_abre", None, 3, "Cuando se abra el cielo", "P", AZUL + f"{HER} seen from behind at the wooden gate of a small light-wood house in a green-brown field after the rain, looking up as gray clouds break apart and broad golden sunbeams fall through the gap onto the field, wide shot"),
 ("08_te_vere", None, 4, "¡Te veré!", "P", AZUL + f"Seen from the gate of the small house, a long wet dirt road shining with puddles to the horizon where {HIM} walks toward the house carrying {BAG}, tiny in the distance, the sky glowing gold behind him, a lit lantern on the gatepost in the foreground"),
 # V2
 ("09_anden", None, 5, "En enero", "P", AZUL + f"{HIM} stands alone on an empty railway platform at dawn with {BAG} over his shoulder and a relaxed smile, a train with a golden headlight far down the long straight track, nobody else in the picture"),
 ("10_fuegos_lejanos", None, 6, "Para el año nuevo", "N", AZUL + "Distant golden fireworks bursting above a village on the horizon at night, reflected in the puddles of a wet field in the foreground, the small house with one lit window"),
 ("11_emprendiendo_vuelo", None, 7, "Emprendiendo el vuelo", "P", AZUL + f"{HIM} walks away from the camera along a dirt road through green fields at dawn carrying {BAG}, a flock of pale birds flying ahead along the road, wide shot"),
 ("12_mira_atras", None, 8, "Yo regresaré", "P", AZUL + f"{HIM} stops on the dirt road and looks back over his shoulder with a gentle smile toward the small house with its lit window far behind, {BAG} in his hand, the road curving back to the house, soft morning light"),
 # V3
 ("13_huellas_campo", None, 9, "En enero", "N", AZUL + "Fresh footprints of a single traveler crossing a vast plowed field of dark wet soil in a long gentle curve toward a small house on a rise, puddles reflecting a low golden sun and long soft shadows"),
 ("14_ventana_camino", None, 10, "Me verás de nuevo", "P", AZUL + f"{HER} seen from inside the dim room standing at the window, outside {HIM} walks across a wet green-brown field toward the house, seen through the glass"),
 ("15_se_miran_prado", None, 11, "Me uniré a tu aliento", "P", AZUL + f"{HER} and {HIM} stand a few steps apart in a green meadow in soft morning light facing each other in profile, both smiling, wide shot"),
 ("16_manos_porton", None, 12, "Ya no te dejaré", "P", AZUL + "Close shot of two hands clasped over the wooden gate of the small house, one in a mustard coat sleeve and one in an olive-green jacket sleeve, soft warm light, only hands and sleeves visible"),
 # C1
 ("17_gotas_porche", None, 13, "En enero", "N", AZUL + "The wooden porch of the small house with a window glowing amber, water dripping from the roof edge and catching the warm light, wet boards"),
 ("18_cerca_luz", None, 14, "En enero", "N", AZUL + "A row of wet wooden fence posts at blue dusk leading to the gate of the small house whose window glows amber, puddles on the path"),
 ("19_gotas_pasto", None, 15, "En enero", "N", AZUL + "Water droplets sparkling in the low golden sun on blades of grass and spiderwebs in a wet meadow, shallow depth of field"),
 ("20_banca_porche", None, 16, "Aquí estaré", "P", AZUL + f"{HIM} sits relaxed on the wooden bench on the porch of the small house, smiling toward the horizon, the amber window glowing behind him, a single green sprout near his foot"),
 ("21_porton_abierto", None, 17, "En enero", "N", AZUL + "The wooden gate wide open onto a muddy road, a ribbon of green grass showing along its edges, soft morning light"),
 ("22_gotas_brotes", None, 18, "En enero", "N", AZUL + "Water dripping from the porch roof edge in golden drops that land on the ground where a tiny green sprout is growing"),
 ("23_corazon_vaho", None, 19, "En enero", "N", AZUL + "The front window of the small house seen from outside, its warm glass fogged with a small heart drawn by a fingertip, amber light"),
 ("24_botas_firmes", None, 20, "Y no me iré", "N", AZUL + f"A pair of worn leather boots planted firmly on wet earth before the closed front door of the small house, {BAG} set down beside them, warm lamplight under the door"),
 # interludio
 ("25_rio_crecido", 95.0, None, "(interludio)", "N", VERDE + "A swollen river flowing fast and clear through bare trees, reflecting golden light, spring thaw"),
 ("26_brote_rama", 99.8, None, "(interludio)", "N", VERDE + "Extreme close view of a bare tree branch beaded with water drops and a first green bud opening at its tip, the wet field softly blurred behind"),
 ("27_camino_reflejo", 104.6, None, "(interludio)", "N", VERDE + "A wet road reflecting a pale green morning sky like a mirror, wide empty landscape"),
 # V4
 ("28_verde_entre_tierra", None, 21, "En enero", "N", VERDE + "Morning light over a wet brown field that has begun to show patches of tender green grass, the small house with smoke rising from its chimney"),
 ("29_sombras_cerca", None, 22, "Cuando sea el momento", "N", VERDE + "The long shadows of the fence posts stretching across the wet earth at sunrise toward the gate of the small house"),
 ("30_abre_porton", None, 23, "De cumplir mi anhelo", "P", VERDE + f"{HIM} opens the wooden gate of the small house with one hand, {BAG} over his shoulder, golden morning light, seen from behind"),
 ("31_puerta_luz", None, 24, "¡Te veré!", "P", VERDE + f"The front door of the small house opening, {HER} silhouetted in the warm light from inside, looking out with a smile, in profile"),
 # V5
 ("32_guantes_baranda", None, 25, "En enero", "N", VERDE + "A pair of woolen gloves resting on the porch rail in soft ocher morning light, water dripping from the roof"),
 ("33_brote_muro", None, 26, "Como un renuevo", "N", VERDE + "A small bright green shoot pushing out of the wet soil beside the light-wood wall of the small house, close view, soft morning light"),
 ("34_pasto_nuevo", None, 27, "Que surge del suelo", "N", VERDE + "A wide field where fresh green grass is spreading over the dark wet earth in the morning light, the small house in the distance"),
 ("35_camino_verde", None, 28, "Yo regresaré", "P", VERDE + f"{HIM} walks along the road toward the small house, the road now bordered by tender green grass, morning sun, birds above, wide shot, relaxed and happy"),
 # V6
 ("36_lampara_noche", None, 29, "En enero", "N", AMBAR + "Interior of the small house at night, a warm lamp on a wooden table beside a window, through the window a strip of dawn on the horizon"),
 ("37_duerme_sofa", None, 30, "Me verás de nuevo", "P", AMBAR + f"{HER} asleep wrapped in her mustard coat on a wooden sofa in lamplight, the first dawn light touching her face through the window"),
 ("38_vela_sueno", None, 31, "Velaré tu sueño", "P", AMBAR + f"{HIM} sits in a wooden chair beside the sofa where {HER} sleeps under a blanket, he keeps watch holding a small lamp, calm and tender"),
 ("39_abrigos_juntos", None, 32, "Ya no te dejaré", "N", AMBAR + "An olive-green jacket hanging on a wooden peg beside a mustard coat and a cream scarf, together in warm lamplight"),
 # C2
 ("40_amanecer_inunda", None, 33, "En enero", "N", ORO + "Golden sunrise flooding a field, the small house with every window lit, the wet earth turning green"),
 ("41_linea_flores", None, 34, "En enero", "N", ORO + "A line of golden light running across a meadow where patches of bare earth burst into small wildflowers"),
 ("42_cerca_enredadera", None, 35, "En enero", "N", ORO + "The wooden fence now draped with green vines and tiny white flowers, morning dew"),
 ("43_banca_amanecer", None, 36, "Contigo estaré", "P", ORO + f"{HER} and {HIM} sit side by side on the porch bench seen from behind, watching a golden sunrise over the meadow"),
 ("44_aves_amanecer", None, 37, "En enero", "N", ORO + "A flock of pale birds crossing a golden sunrise over the green meadow"),
 ("45_niebla_dorada", None, 38, "En enero", "N", ORO + "Soft golden fog over the green meadow with long rays of sunlight, the small house in the distance"),
 ("46_arbol_flor", None, 39, "En enero", "N", ORO + "A single tree in full pink and white blossom beside the small house, petals drifting"),
 ("47_umbral_juntos", None, 40, "Yo ya no me iré", "P", ORO + f"{HER} and {HIM} stand side by side in the open doorway of the small house seen from behind, warm light inside, the green meadow before them"),
 # final
 ("48_casa_pradera", 177.0, None, "(final)", "N", ORO + "The small light-wood house among a blooming meadow at golden hour, a thread of smoke from the chimney"),
 ("49_diagonal_primavera", 184.0, None, "(final)", "N", ORO + "A wide aerial view of the field turning from brown to green along one long diagonal line, a road winding to the small house"),
 ("50_brote_tablas", 191.0, None, "(final)", "N", ORO + "A small bright green sprout growing out of a crack between the wooden boards of the porch, soft golden morning light, a blurred green meadow and the lit window behind"),
 ("51_ventana_estrella", 198.0, None, "(final)", "N", AMBAR + "The small light-wood house at twilight with its big front window glowing amber, a single sprout beside the door, one bright star above the roof"),
 ("52_cierre", 205.0, None, "(tarjeta final)", "C", ""),
]

tiempos = {}
for blk in open("letra.srt", encoding="utf-8-sig").read().strip().split("\n\n"):
    ls = blk.splitlines(); n = int(ls[0]); a = ls[1].split(" --> ")[0]
    h, m, r = a.replace(",", ".").split(":"); tiempos[n] = int(h) * 3600 + int(m) * 60 + float(r)

tabla, escenas = [], []
for i, (sid, t, ln, letra, kind, txt) in enumerate(S):
    tt = tiempos[ln] if ln else t
    tabla.append({"id": sid, "t": round(tt, 2), "letra": letra, "kind": kind, "ref": None})
    if kind in ("P", "N"):
        escenas.append({"id": sid, "seed": 86000 + i * 13, "prompt": (STYLE_P if kind == "P" else STYLE_N) + txt})
json.dump({"style": "", "width": 1920, "height": 1080, "scenes": escenas}, open("scenes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(tabla, open("tabla.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
ts = [x["t"] for x in tabla]; assert ts == sorted(ts), "tiempos desordenados"

def mm(x): return f"{int(x // 60)}:{x % 60:04.1f}"
filas = []
for i, x in enumerate(tabla):
    fin = tabla[i + 1]["t"] if i + 1 < len(tabla) else 209.15
    filas.append(f"| {i} | `{x['id']}` | {mm(x['t'])} | {mm(fin)} | {fin - x['t']:.1f} s | {x['letra']} | {x['kind']} |")
open("PLAN_narrativo.md", "w", encoding="utf-8").write(
    "# «Ya no te dejaré»: una imagen por frase (v3)\n\n"
    "Estilo: fotografía natural y cinematográfica, realista y sobria, con un toque poético (poco surrealismo). Sin hielo ni frío: solo los últimos restos de nieve al inicio; luz cálida, tierra mojada y verdes. "
    "Paleta: gris cálido y oro pálido → azul cielo con oro y verdes frescos → verdes tiernos y ocres → ámbar de lámpara → oro de primavera.\n"
    "Ella: abrigo largo mostaza, bufanda crema, cabello largo oscuro. Él: sin sombrero, chamarra verde oliva informal sobre suéter gris, jeans, alegre y relajado; bolsa de lona. Motivo: la casita de madera clara con su ventana encendida.\n\n"
    "| # | Escena | Entra | Sale | Dur. | Letra | Tipo |\n|---|---|---|---|---|---|---|\n" + "\n".join(filas) + "\n")
print(len(tabla), "filas;", len(escenas), "a generar")
