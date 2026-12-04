"""Genera las tomas nuevas y ajustadas del guion v3 con FLUX Klein. No repite archivos existentes.
Uso: python tomas_v3.py [clave ...]"""
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

VIDEO = Path(__file__).resolve().parent.parent
SCRIPT = VIDEO.parent / "imagen_openrouter.py"
OUT = VIDEO / "pruebas" / "tomas_v3"
V = VIDEO / "pruebas" / "vistas"
REF = VIDEO / "pruebas" / "referencias_autor"
MAESTRA = OUT / "apoyada_2.jpg"
CARA = {int(p.name[:2]): p for p in V.glob("*.jpg")}

ID = "Use image 1 only for the woman's identity: same face, features, apparent age and black hair in a soft low bun. "
DOS = "Image 2 is only a reference for her clothing. "
FIN = " Her hands are never in front of her chest. No text, no signs. Photorealistic cinematic 16:9."
TUNICA = ("She wears the same white ancient Greek tunic to mid-calf, fastened on both shoulders with green and gold "
          "brooches, thin golden cord at the waist, bare arms. ")
VE = "She wears an ivory V-neck wrap dress with short sleeves and a fabric belt. "
CAPA = "She wears a long ivory dress with a light flowing cape, bare arms. "
BLUSA = "She wears an ivory wrap blouse with long sleeves and an ivory skirt. "
FALDA = "She wears an ivory short-sleeve dress with a wide flowing skirt. "
EST = "sunlit artist studio with a tall window and white marble blocks"
MUS = "luminous museum with classical marble statues and a veined marble floor"
GAL = "art gallery with paintings and a veined marble floor"

# clave: (referencias, prompt)
T = {
    # estudio
    "05_modelo": ([MAESTRA], "Keep exactly this woman, tunic, chair and studio. Medium shot, closer: she sits perched on the very tall slender stool, one leg stretched long to the floor, relaxed, window light on her, looking slightly off camera."),
    "02_lienzo": ([MAESTRA], "Turn this scene into an unfinished preliminary pencil drawing on a large canvas seen almost straight on, standing on an easel: only graphite construction lines, geometric shapes and a few suggested curves of a woman half leaning on a very tall slender stool, one leg stretched long in a diagonal. No color, no photograph, plain off-white canvas."),
    "03_manos": ([MAESTRA], "Close-up: a man's two hands, only hands and forearms, retouching with a graphite pencil an unfinished geometric preliminary drawing of a woman perched on a tall stool with one leg stretched on a canvas. No face, no woman present."),
    "04_trazo": ([MAESTRA], "Extreme close-up: a man's hand with a graphite pencil drawing the long curve of a woman's neck and shoulder on an off-white canvas with construction lines. Only the hand and the drawing."),
    "07_mejilla": ([MAESTRA, CARA[2]], "Keep the studio and tunic of image 1 and the face of image 2. Close-up: she gently caresses her own cheek with her fingertips, eyes soft, window light on her skin, head upright."),
    "08_erguida": ([MAESTRA], "Keep this woman, tunic and studio. Slightly low angle: she perches very upright on the very tall slender stool, one leg stretched long to the floor, straight elegant posture, chin level."),
    "09a_brazo_estudio": ([MAESTRA], "Keep this woman, tunic and studio. Medium shot: she extends one bare arm gracefully toward the tall window, light running along the whole arm."),
    "09b_brazo_columnas": ([MAESTRA], "Keep this woman and exactly the same pose of one arm extended to the side, but she now wears an ivory V-neck short-sleeve wrap dress and stands outdoors in a sunlit colonnade of tall stone columns."),
    "10b_camina": ([CARA[16], REF / "columnata_vestido_v.webp"], ID + DOS + VE + "She starts walking gracefully along a sunlit colonnade, smiling."),
    # verso 2
    "11_hombros": ([CARA[5], REF / "columnata_vestido_v.webp"], ID + DOS + VE + "Seen almost from behind, she turns her head and torso back toward camera so her shoulders form a natural diagonal, mid movement, among columns."),
    "12_cuello": ([CARA[10], REF / "columnata_vestido_v.webp"], ID + DOS + VE + "Medium close-up from slightly below: she raises her face, the whole long elegant neck fully visible, calm, among columns, plain sky above her head."),
    "13_linea": ([CARA[3], REF / "columnata_vestido_v.webp"], ID + DOS + VE + "Clean strict side profile, medium close-up, tucking a loose strand behind her ear, soft plain wall with free space on one side."),
    # gancho y coro 1
    "15_viva": ([CARA[2], REF / "mano_estatua.webp"], ID + DOS + CAPA + "In a " + MUS + ", she and a marble statue of a woman stand in the very same pose; she is just beginning to move out of the pose and smiles toward camera."),
    "17_baile": ([CARA[5], REF / "mano_estatua.webp"], ID + DOS + CAPA + "She dances with a wide swaying turn, cape and skirt flying, in a " + MUS + "."),
    "19_pose": ([CARA[16], REF / "mano_estatua.webp"], ID + DOS + CAPA + "She holds a classical contrapposto pose for an instant and bursts into laughter, in a " + MUS + ", not touching anything."),
    "20_risa": ([CARA[8], REF / "mano_estatua.webp"], ID + DOS + CAPA + "Close-up three-quarter, head slightly raised, laughing naturally as in a lively conversation, " + MUS + "."),
    # taller
    "20b_taller": ([CARA[16], REF / "perfil_busto_blusa.webp"], ID + DOS + BLUSA + "Full shot: she walks into a sculptor's workshop among rough white marble blocks and marble dust, curious and happy."),
    "21_mano": ([CARA[2]], "Close-up of one elegant woman's open hand held against a bright window, fingers long and relaxed, five fingers, ivory sleeve cuff, workshop with marble blurred. Her face and body out of frame."),
    "22_columna": ([CARA[2]], "Close-up of a woman's slender fingers gliding along the flutes of a white marble column, five fingers, ivory sleeve, side light. Only the hand and the column."),
    "24_dos_manos": ([CARA[2]], "Close-up: a living woman's hand beside a white marble sculpted hand in the same gesture, not touching, on a dark soft background, side light, five fingers each."),
    # galeria, noche, mar
    "32_galeria": ([CARA[2], REF / "perfil_busto_blusa.webp"], ID + DOS + BLUSA + "Full shot: she strolls through an " + GAL + ", relaxed."),
    "35_noche": ([CARA[6], REF / "mano_estatua.webp"], ID + DOS + CAPA + "Night in a " + MUS + ", moonlight falling from a skylight makes her almost as white as the marble, serene, eyes lifted."),
    "36_bocetos": ([CARA[2], REF / "mano_estatua.webp"], ID + DOS + CAPA + "Night in a " + MUS + ", she stands smiling while several loose sheets with graphite portrait sketches of her float and unfold in the air around her."),
    "37_atardecer": ([CARA[4], REF / "giro_manga_corta.webp"], ID + DOS + FALDA + "Strict side profile by the sea at golden sunset, clean calm face, breeze in her hair."),
    # final
    "40_pintando": ([MAESTRA], "Close-up: a man's hand with a fine brush adding oil color to a canvas that shows this woman perched on a tall stool with one leg stretched in her white tunic, half painted, half graphite drawing. Only the hand and the canvas."),
    "40b_oleo": ([MAESTRA], "Turn this image into a finished classical oil painting, visible brushstrokes, soft matte colors, of this woman perched on a tall stool with one leg stretched in her white tunic with green brooches, the canvas filling the whole frame."),
    "42_mira": ([MAESTRA], "Keep this woman, tunic and studio. She now stands in the left foreground looking amused and delighted at a large framed oil painting on an easel at right that portrays her seated on the chair. Both clearly visible side by side. The living woman is brighter and more radiant than the matte painting."),
    "43_camara": ([MAESTRA], "Keep this woman, tunic and studio. She stands beside a large oil painting of herself seated on the chair, turns to camera with a playful flattered smile and shining eyes, rim light on her, head upright. The living woman is more luminous and beautiful than the matte painting."),
    "01_portada": ([CARA[2], REF / "perfil_busto_blusa.webp"], ID + DOS + BLUSA + "Cover shot: head upright with only a very slight natural tilt, warm confident smile to camera, beside a marble bust in a " + MUS + ", free space on the right for a title."),
}


def una(clave):
    if list(OUT.glob(clave + ".*")):
        return clave + " ya existe"
    refs, prompt = T[clave]
    r = subprocess.run([sys.executable, str(SCRIPT), "black-forest-labs/flux-3-image-klein",
                        ",".join(map(str, refs)), prompt + FIN, str(OUT / clave)], capture_output=True, text=True)
    return (r.stdout or r.stderr).strip()[:200]


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    claves = sys.argv[1:] or sorted(T)
    with ThreadPoolExecutor(4) as ex:
        for linea in ex.map(una, claves):
            print(linea, flush=True)
