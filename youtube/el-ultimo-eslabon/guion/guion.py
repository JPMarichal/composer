"""Guion por tomas de «El ultimo eslabon». Genera guion.json (prompts de imagen y de video).

Cada toma: id, frase, prompt de imagen (None si usa una prueba ya aprobada) y movimiento (None = cuadro fijo).
"""
import json
from pathlib import Path

AQUI = Path(__file__).resolve().parent

EL = ("a youthful Black man about 28 years old, lean and strong, short hair, very short thin beard, wearing a collarless "
      "homespun cotton shirt under an oversized torn faded dark blue wool coat of an ordinary private soldier with plain "
      "bare shoulders and brass buttons")
ISA = ("a young Black woman wearing a cream cotton headscarf and a simple modest cream cotton dress with long sleeves and a "
       "high round neckline")
GUARDIA = "guards in worn grey and brown mismatched 1860s clothes, faces shadowed"
ESTILO = "Cinematic realistic oil painting, 1864 American Civil War era, rich visible brushwork, 16:9, no text."
FRIO = "Cold bluish overcast light, muted earth tones, quiet dignity."
CALIDO = "Warm amber evening light, golden glow, tender mood."
RECUERDO = "Hazy faded sepia and slate blue light of a memory."
IRREAL = "Dreamlike luminous golden light of a vision."

TOMAS = []


def toma(i, frase, imagen=None, video=None, usa=None, luz=None):
    prompt = f"{imagen} {luz or FRIO} {ESTILO}" if imagen else None
    TOMAS.append({"id": i, "letra": frase, "prompt_imagen": prompt, "prompt_video": video, "usa": usa})


# introduccion
toma("i1", "(introducción)", "No people. A long muddy dirt road crossing bare Missouri countryside at dawn, leafless trees, low mist, a distant wooden fence.",
     "Slow forward camera glide along the muddy road. Mist drifts softly. Bare branches barely move.")
toma("i2", "(introducción)", "Very wide shot, far away: a short line of exactly five chained prisoners walking in single file along a muddy road under a heavy grey sky, two guards beside them, tiny figures seen from behind.",
     "The distant line of figures walks slowly away along the road. Clouds drift. The camera stays steady.")
toma("i3", "(introducción)", "No people. Close view at ground level of a heavy rusted iron chain lying across wet brown mud, shallow puddle reflecting a grey sky.",
     "Slow camera slide along the chain at ground level. The water in the puddle trembles gently.")
# estrofa 1
toma("01", "El que cierra la cadena de eslabones", "Extreme close-up of one huge rusted iron chain link in the foreground; far behind, softly blurred, a line of chained men walking away on a muddy road, seen from behind.",
     "The camera pulls slowly back from the iron link while the blurred men walk away.")
toma("02", "Al que llevan a pagar por sus errores", f"Exactly two people: seen from behind, {EL}, walks with hands chained in front, while one of the {GUARDIA} walks ahead holding the chain taut. Muddy road.",
     "Both walk slowly forward along the road, the camera follows behind. The chain stays taut.")
toma("03", "El que deja huellas de sangre al marchar", "Ground level close-up of the bare feet and rolled blue trouser legs of a Black man walking on dry cracked earth, leaving faint dark footprints behind, a trailing iron chain.",
     "The bare feet take slow steps forward, the camera tracks sideways at ground level.")
# precoro 1
toma("04", "El que lleva una vida encadenado", video="Very slow camera push in toward the shackled wrists. The hands stay still, only one finger moves slightly. The chain barely sways.",
     usa="pruebas/p04_munecas_v3.jpg")
toma("05", "Condenado hoy a verse fusilado", "No faces. Long dark shadows of a few men holding muskets with bayonets pointed down at rest, cast on a weathered whitewashed wooden wall, dry ground below.",
     "The shadows lengthen and creep slowly across the wall. Nobody appears.")
toma("06", "Sin un juicio que vista la doble moral", "Exactly one man: a stern white officer in a worn grey 1860s frock coat, seen from chest down, folding a sheet of paper without reading it, beside a rough wooden camp table.",
     "His hands slowly fold the paper once while the camera glides past him.")
# coro 1
toma("07", "Oh, Isabel de Misurí", video="He slowly turns his face a little toward the viewer and blinks, mouth closed. Gentle camera push in. Clouds drift.",
     usa="pruebas/p07_rostro_v2a.jpg")
toma("08", "Sólo quería vivir por ti", video="A soft breeze moves the warm light and the grass. She breathes calmly and keeps gazing at the horizon, mouth closed.",
     usa="pruebas/p08_isabel_v2.jpg")
toma("09", "Y hoy quiero ser el último eslabón", f"Over the shoulder view from behind {EL}, standing at the very end of a line of chained men on a muddy road, the line stretching away in front of him, empty road behind.",
     "The camera moves slowly around his shoulder toward the line ahead. He stands still, breathing.")
toma("10", "Antes del triunfo de la Unión", "No people. Wide landscape of rolling hills at dawn with a far column of dust rising on the horizon under a break of pale light in the clouds.",
     "The camera rises slowly. The distant dust rolls gently and light spreads across the hills.")
# estrofa 2 (recuerdo)
toma("11", "Enrolado sin vocación de soldado", "Exactly two people: a white sergeant in a dark blue 1860s uniform hands a folded blue wool coat to a young bewildered Black man in a ragged cotton work shirt, outside a canvas tent.",
     "The sergeant slowly extends the folded coat and the young man receives it with both hands.", luz=RECUERDO)
toma("12", "Capturado antes del triunfo de su lado", "Thick drifting gunsmoke in a field; close view of two dark hands in blue torn sleeves letting go of a long musket that falls toward the grass. No faces.",
     "Smoke drifts across the frame. The hands open slowly and the musket sinks toward the grass.", luz=RECUERDO)
toma("13", "Ah, qué engaños reviste la libertad", f"High angle view of a muddy rain puddle reflecting the face and shoulders of {EL}, rippled reflection, bare trees reflected.",
     "A drop falls and slow ripples gently distort the reflection.", luz=RECUERDO)
# precoro 2
toma("14", "Y ahora que vuelve a estar encadenado", "Extreme close-up of a rough hand in a grey sleeve closing a heavy iron shackle around the wrist of a Black man whose torn blue sleeve is visible.",
     "The rough hand slowly presses the iron shackle closed. Very little movement.")
toma("15", "Que no marcha sino que se ve empujado", f"Exactly two people: {EL}, stumbles forward on the muddy road with chained hands while one of the {GUARDIA} pushes his back with an open hand.",
     "He takes one stumbling step and slowly straightens his back.")
toma("16", "Hoy comprende que es parte del costo a pagar", f"Extreme close-up of the eyes and upper face of {EL}, eyes calm and firm, a reflection of pale sky in them.",
     "Very slow push in toward his eyes. He blinks once and his gaze becomes steady and firm.")
# coro 2
toma("17", "Oh, Isabel de Misurí", f"Exactly one woman: {ISA}, pauses her washing at a wooden tub in the yard of a small cabin and lifts her eyes toward the far southern horizon.",
     "She slowly straightens and lifts her eyes to the horizon, mouth closed. Hanging linen moves in the breeze.", luz=CALIDO)
toma("18", "Sólo quería vivir por ti", f"Exactly one woman, close portrait in profile: {ISA}, eyes full of hope, one hand over her heart, golden sky behind.",
     "Slow camera push in. She closes her eyes for a moment and opens them, mouth closed.", luz=CALIDO)
toma("19", "Y hoy quiero ser el último eslabón", f"Exactly one man, close portrait in profile facing the opposite side: {EL}, gazing far away at the horizon with longing, bare trees behind.",
     "Slow camera push in. He keeps gazing far away and breathes deeply, mouth closed.")
toma("20", "Antes del triunfo de la Unión", f"Very wide view from behind: {ISA}, small figure standing alone on a grassy hill looking south over a vast valley under a great sky of gold turning to cold blue.",
     "Clouds drift across the great sky, the grass ripples, she stands still. The camera rises slowly.", luz=CALIDO)
# puente
toma("21", "Ya resuena el redoble del tambor", "Close-up of a weathered military field drum and two wooden drumsticks held by a young soldier's hands in blue sleeves, dust in the air.",
     "The drumsticks beat the drum steadily, dust jumps on the drumhead.")
toma("22", "Al traspasar la frontera", "Wide shot of a long distant column of soldiers in dark blue 1860s uniforms wading across a broad river at morning, splashes catching the light.",
     "The distant column wades steadily across the river. The camera flies slowly over the water.")
toma("23", "Ya resuena el sonido de la Unión", "A distant 1860s United States flag catching bright sunlight between dark bare trees on a ridge, soldiers barely visible below.",
     "The distant flag waves in the wind, the light grows. Slow zoom toward the flag.")
toma("24", "Poniendo fin a la guerra", "Close group of exactly three chained Black soldiers in torn blue coats lifting their faces toward a distant light with dawning hope.",
     "The three men slowly raise their heads toward the light. Slow lateral camera movement.")
toma("25", "Ya se quiebra hasta el último eslabón", "Macro close-up of one rusted iron chain link with a thin fine bright crack across it, the link still whole and joined, dark blurred background.",
     "A tiny glint of light travels slowly along the fine crack. The link stays whole. Macro camera push in.")
toma("26", "Al momento de estallar mi corazón", f"In the soft foreground the calm face of {EL}; far behind, completely out of focus, a few musket barrels slowly being raised by dim figures. Dust motes suspended in light.",
     "Almost frozen time: dust motes float very slowly. His face stays calm, he blinks once. Nothing else moves.")
# desglose
toma("27", "Lo que es tarde para mí", f"Exactly one man seen from behind and slightly to the side: {EL}, looking at a tiny distant flag on a far ridge at the end of the day.",
     "Very slow camera push past his shoulder toward the tiny distant flag.")
toma("28", "Es lo mejor para ti", f"Exactly one woman: {ISA}, smiling gently, surrounded by soft glowing light as if imagined, flowers around her.",
     "Soft light blooms around her. She smiles gently, mouth closed. Petals drift.", luz=IRREAL)
toma("29", "Que mi sangre fértil riegue el suelo", "No people. Fresh green sprouts and small wildflowers pushing out of dark fertile earth after rain, dew drops shining.",
     "The green sprouts grow upward and unfold their leaves in the light. Slow camera rise.", luz=IRREAL)
toma("30", "Y las aves se remonten hacia el cielo", "No people. A flock of birds rising from a golden field into an immense luminous sky.",
     "The flock of birds soars upward, the camera tilts up following them into the sky.", luz=IRREAL)
# coro final
toma("31", "Oh, Isabel de Misurí", f"Exactly one woman, close frontal portrait: {ISA}, eyes shining, looking straight at the viewer.",
     "Slow camera push in. She looks softly at the viewer and blinks, mouth closed.", luz=CALIDO)
toma("31b", "(Isabel…)", video="Very slow camera push in on his face. His mouth stays closed. He blinks once.", usa="pruebas/p07_rostro_v2b.jpg")
toma("32", "Sólo quería ser para ti", "Close-up of exactly two hands almost touching: a woman's hand from the left bathed in warm amber light and a man's hand from the right, with a torn blue sleeve and iron shackle, in cold blue light. A narrow gap between fingertips.",
     "The two hands drift very slowly toward each other without touching. The warm and cold light meet.", luz="Split lighting, warm amber on the left and cold blue on the right.")
toma("33", "Y hoy quiero ser el último eslabón", f"Low angle full figure of {EL}, bare feet, standing upright and dignified with chained hands, great sky behind him.",
     "The camera circles slowly around him from below. He stands upright and still, breathing.")
toma("34", "Antes del triunfo de la Unión", "A single bird taking off from a bare branch toward a bright break in the clouds, a tiny flag far away on the horizon.",
     "The bird beats its wings and flies up into the bright sky. The camera rises.")
# cierre
toma("35", "(final instrumental)", video="Very slow camera push in on his calm face, eyes open, mouth closed. Almost still.", usa="pruebas/p07_rostro_v2a.jpg")
toma("36", "(final instrumental)", "No people. Immense sky at first light with a small flock of birds very high, thin horizon of dark hills at the bottom edge.",
     "The camera tilts slowly up into the open sky while the small birds glide far away.", luz=IRREAL)
# tomas anadidas al conocer los tiempos: interludio (83-102 s) y repeticion final del coro (229-244 s)
toma("i4", "(interludio)", "No faces. A small military camp at dusk seen from afar, canvas tents, a campfire, stacked wagons, and in the foreground a chain fastened to a wooden post.",
     "Campfire smoke drifts and the fire flickers. Slow lateral camera movement past the post.")
toma("i5", "(interludio)", "Exactly one man seen from far away and behind: a Black field worker in a ragged cotton shirt walking alone across a wide Missouri hemp field toward a split rail fence at morning.",
     "The man walks slowly away across the field while the tall plants sway.", luz=RECUERDO)
toma("i6", "(interludio)", "No people. A narrow country road winding south through autumn Missouri fields toward blue hills, a lone leafless tree beside it.",
     "Slow forward camera glide along the country road. Grass sways.", luz=RECUERDO)
toma("r1", "Oh, Isabel de Misurí", f"Exactly one woman: {ISA}, standing on a wooden porch at nightfall holding a lit lantern, looking toward the dark southern horizon.",
     "The lantern flame flickers and sways gently. She keeps looking to the horizon, mouth closed.", luz=CALIDO)
toma("r2", "Sólo quería ser para ti", f"Exactly one woman, medium shot: {ISA}, reaching one open hand gently forward toward the viewer, warm light behind her.",
     "She slowly extends her open hand a little further, mouth closed. Soft camera push in.", luz=CALIDO)
toma("r3", "Y quiero ser el último eslabón", f"Exactly one man, medium shot from the waist up: {EL}, standing tall with chin raised and calm resolve, a break of pale golden light in the grey sky behind him.",
     "Clouds part slowly and the light grows on him. He stands still, mouth closed. Slow camera rise.")
toma("r4", "Antes del triunfo de la Unión", "No people. A wide valley at sunrise, a distant 1860s United States flag on a ridge catching the first golden light, birds crossing the sky.",
     "The distant flag waves, birds cross the sky, the sunlight spreads over the valley.", luz=IRREAL)

toma("00", "(portada)", f"Bright vivid composition for a cover: on the right half, close portrait of {EL}, calm hopeful gaze, warm golden sunrise light on his face; on the left half open luminous golden sky with a few birds over distant hills, empty space for a title.",
     luz="Luminous golden sunrise, vivid gold and deep blue.")

# movimiento ajustado a las imagenes finalmente elegidas (la cadena no se rompe ni cambia)
MOVIMIENTO = {
    "i2": "The line of chained prisoners walks slowly away along the road. The foreground chain sways gently and stays continuous. Slow forward camera glide.",
    "01": "The chained men walk slowly away. The foreground chain sways gently and stays unbroken. The camera pulls back a little.",
    "02": "The chained prisoners walk slowly forward, the chain between them swaying gently and staying unbroken. The camera follows.",
    "09": "The chained men walk very slowly forward. The chain between them stays continuous. Slow camera push past his shoulder.",
    "15": "The chained prisoners trudge slowly forward, the nearest stumbles slightly and straightens. The chain stays unbroken.",
    "22": "The distant column wades steadily across the river, water glitters. The camera glides slowly over the water.",
    "24": "The three chained men slowly lift their eyes higher toward the light. Mouths closed. Slow lateral camera movement.",
    "26": "Almost frozen time: dust motes float very slowly, the distant men raise their long muskets only slightly. His face stays calm, he blinks once.",
    "27": "The prisoners stand still, breathing. Clouds drift, the distant flag waves. Slow camera push toward the horizon. The chain stays unbroken.",
    "32": "The two hands drift very slowly toward each other without touching. The warm and cold light meet.",
    "33": "The camera rises slowly from below. The standing man breathes and keeps his head high, the old man stays seated. The chain stays unbroken.",
    "i4": "Campfire smoke drifts and the fire flickers. Slow lateral camera movement.",
}
for t in TOMAS:
    t["prompt_video"] = MOVIMIENTO.get(t["id"], t["prompt_video"])

if __name__ == "__main__":
    (AQUI / "guion.json").write_text(json.dumps({"titulo": "El último eslabón", "tomas": TOMAS}, ensure_ascii=False, indent=1), encoding="utf-8")
    nuevas = [t for t in TOMAS if t["prompt_imagen"]]
    print(len(TOMAS), "tomas;", len(nuevas), "imagenes nuevas;", sum(bool(t["prompt_video"]) for t in TOMAS), "con movimiento")
    print("prompt mas largo", max(len(t["prompt_imagen"]) for t in nuevas))
