"""Genera las tomas del guion v2 con FLUX Klein. Reanudable: no repite archivos que ya existen.
Uso: python tomas_flux.py [toma ...]"""
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

AQUI = Path(__file__).resolve().parent
VIDEO = AQUI.parent
SCRIPT = VIDEO.parent / "imagen_openrouter.py"
SALIDA = VIDEO / "pruebas" / "tomas_v2"
MODELO = "black-forest-labs/flux-3-image-klein"
VISTAS = {int(p.name[:2]): p for p in (VIDEO / "pruebas" / "vistas").glob("*.jpg")}

ID = ("Use the input photo only for the identity of the woman: same face, features, apparent age, skin tone and black "
      "hair. Replace the grey studio background. Keep the same camera angle and head pose as the input. ")
SIN = ("Use the input photo only for skin tone and clothing style. Her face is completely out of frame. Natural "
       "anatomy, five fingers on each hand. Replace the grey studio background. ")
FIN = " Her shoulders are covered. No earrings, no text, no signs, no brands. Photorealistic cinematic 16:9."
MUS = "luminous museum with classical Greek sculptures"
EST = "sunlit painting studio"
IV = "elegant ivory blouse and long ivory skirt, hair in a low bun"
CALLE = "modern casual clothes with an ivory detail, hair in a low bun"
SUPER = "bright supermarket aisle with tall shelves like columns, plain unlabeled products"
NOCHE = "modest casual clothes with an ivory detail, hair loose, night beach"

# toma: (vista, escena); vista None = sin rostro
T = {
 1: (14, f"Cover shot: she smiles beside a marble bust in a {MUS}, {IV}, free space on one side for a title."),
 2: (13, f"Morning in her {EST}: she opens the curtains and light draws her cheek and neck, {IV}."),
 3: (None, f"Close detail: her hands pick up a fine paintbrush from a wooden table in a {EST}."),
 4: (2, f"She paints a wide curved line on a canvas with an ample graceful gesture in a {EST}, {IV}."),
 5: (5, f"She turns to camera and smiles, a small smudge of paint on her cheek, {EST}, {IV}."),
 6: (16, f"Full body: she walks with a light step along a quiet classical colonnade, {CALLE}."),
 7: (3, f"Profile close-up, morning sun gliding along her cheek, soft street background, {CALLE}."),
 8: (9, f"Very low angle, she stands majestic against a clear blue sky with only the top of a classical cornice, {CALLE}."),
 9: (10, f"Seen from below, both arms raised arranging her bun, open sky, {CALLE}."),
 10: (16, f"Wide shot: she stands among tall stone columns, her silhouette one more column, {IV}."),
 11: (12, f"Art gallery: seen from behind in front of a large framed painting, nape and shoulders, {IV}."),
 12: (4, f"Profile, a golden arc of light from an arched window behind her head like a crown, {MUS}, {IV}."),
 13: (10, f"Seen slightly from below, strong side light carving every line of her face, {MUS}, {IV}."),
 14: (3, f"Only ONE living woman. She and a white marble head bust on a pedestal in the exact same profile and light, {MUS}, {IV}."),
 15: (1, f"She breathes in and opens her eyes smiling, soft golden light, {MUS}, {IV}."),
 16: (2, f"A motionless marble statue of a woman in a tunic baring one shoulder; she walks past in front of it without touching, {MUS}, {IV}."),
 17: (5, f"Medium full shot: she spins slowly, long skirt in soft motion, {MUS}, {IV}."),
 18: (8, f"She laughs while spinning, fabric in motion, bright space around her, {MUS}, {IV}."),
 19: (16, f"Elegant contrapposto beside a marble statue, breaking into a laugh, not touching it, {MUS}, {IV}."),
 20: (8, f"Sunny terrace: she chats and laughs with three friends with clearly different faces, empty table, no cups, no glasses, {CALLE}."),
 21: (None, "Close detail: her two hands drawing shapes in the air while telling a story, sunny terrace."),
 22: (None, "Close detail: her slender fingers resting on an open sketchbook with geometric pencil drawings."),
 23: (None, f"Close detail: her two hands modelling wet clay on a table in a {EST}."),
 24: (None, f"Close detail: her hand held next to the white marble hand of a statue, not touching, {MUS}."),
 25: (13, f"Medium shot against the light, backlight curving around her waist as she turns slowly, {MUS}, {IV}."),
 26: (4, f"Profile close-up, soft shadows of leaves crossing her throat and neck, museum garden, {IV}."),
 27: (6, f"She lifts her face to the light of a skylight, forehead glowing, {MUS}, {IV}."),
 28: (15, "Extreme close-up of her eyes looking at camera, warm light, softly blurred marble behind."),
 29: (14, f"Close-up, a subtle charming smile to camera, {MUS}, {IV}."),
 30: (9, f"Low angle in a {SUPER}, {CALLE}."),
 31: (2, f"She playfully tosses one orange up and watches it, amused, five fingers per hand, {SUPER}, {CALLE}."),
 32: (16, f"She walks past a large colorful abstract street mural, breeze moving her hair slightly, {CALLE}."),
 33: (5, "She dances a few joyful steps in front of a colorful abstract mural, modern casual clothes with ivory detail, hair loose."),
 34: (10, f"She stops still like a statue and smiles, colorful abstract mural, space around for a spiral graphic, {CALLE}."),
 35: (7, f"Sunset in her {EST}: she paints concentrated at the easel, {IV}."),
 36: (None, f"A canvas on an easel at sunset showing elegant loose curved lines that suggest a woman's silhouette, no people, {EST}."),
 37: (14, f"She steps back from the easel, looks and smiles, sunset light, {EST}, {IV}."),
 38: (6, f"Moonlight on her face, blue night, quiet beach, {NOCHE}."),
 39: (9, "Low angle at night, a full moon behind her head like a halo, majestic, ivory clothes."),
 40: (8, f"Beach bonfire: she laughs sitting among four friends with clearly different faces, no drinks, no bottles, {NOCHE}."),
 41: (4, f"Profile lit by warm bonfire on one side and cool moonlight on the other, {NOCHE}."),
 42: (13, f"She walks barefoot with grace along the shore at night, long ivory skirt, {NOCHE}."),
 43: (11, "Seen from above, she spins by the sea at twilight, long skirt opening in a circle, hair loose, ivory clothes."),
 44: (10, f"Museum at dawn, monumental low angle: she breathes calmly beside a marble statue, {IV}."),
 45: (3, f"Her profile and a marble bust in profile side by side, clean wall with space for golden ratio line graphics, {MUS}, {IV}."),
 46: (3, "A finished elegant oil painting of her profile, framed, hanging on a gallery wall, no living people."),
 47: (5, f"In the gallery she looks at a framed painting and turns toward camera, {IV}."),
 48: (14, f"Held warm smile to camera, art gallery softly blurred, {IV}."),
}
EXTRA = {3: 4, 21: 4, 22: 4, 23: 4, 24: 4, 20: 3, 31: 3, 40: 3}


def una(tarea):
    toma, n = tarea
    nombre = f"t{toma:02d}_{n}"
    if list(SALIDA.glob(nombre + ".*")):
        return f"{nombre} ya existe"
    vista, escena = T[toma]
    prompt = (SIN if vista is None else ID) + escena + FIN
    r = subprocess.run([sys.executable, str(SCRIPT), MODELO, str(VISTAS[vista or 16]), prompt, str(SALIDA / nombre)],
                       capture_output=True, text=True)
    return f"{nombre} {(r.stdout or r.stderr).strip()[:200]}"


if __name__ == "__main__":
    SALIDA.mkdir(exist_ok=True)
    pedidas = [int(a) for a in sys.argv[1:]] or sorted(T)
    tareas = [(t, n) for t in pedidas for n in range(1, EXTRA.get(t, 1) + 1)]
    print(len(tareas), "imágenes")
    with ThreadPoolExecutor(4) as ex:
        for linea in ex.map(una, tareas):
            print(linea, flush=True)
