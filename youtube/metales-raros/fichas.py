"""Genera fichas.csv (25 videos, es/en/pt) y PUBLICACION.md. Uso: python fichas.py"""
import csv
from pathlib import Path

AQUI = Path(__file__).resolve().parent
# numero, nombre, imagen en es / en / pt
P = [
 (1,"Cerium","Metales plateados que guardan chispas a la orilla del agua.","Silver metals holding small sparks at the water's edge.","Metais prateados que guardam faíscas à beira d'água."),
 (2,"Cobalt","Una cámara de azul profundo.","A chamber of deep blue.","Uma câmara de azul profundo."),
 (3,"Dysprosium","Arcos suspendidos por una fuerza invisible.","Arches held aloft by an invisible force.","Arcos suspensos por uma força invisível."),
 (4,"Erbium","Luz rosada que viaja entre prismas de cristal.","Rose light travelling between glass prisms.","Luz rosada que viaja entre prismas de cristal."),
 (5,"Scandium","Puentes ligeros bajo una luz de amanecer.","Light bridges under a dawn glow.","Pontes leves sob uma luz de amanhecer."),
 (6,"Europium","Cristales rojos y azules que alumbran el paso.","Red and blue crystals lighting the way.","Cristais vermelhos e azuis que iluminam o caminho."),
 (7,"Gallium","Gotas de plata que caen sobre aguas quietas.","Silver drops falling on still water.","Gotas de prata caindo sobre águas calmas."),
 (8,"Holmium","Lentes que doblan suavemente la luz.","Lenses that gently bend the light.","Lentes que curvam suavemente a luz."),
 (9,"Indium","Espejos de plata líquida en tonos índigo.","Mirrors of liquid silver in indigo tones.","Espelhos de prata líquida em tons de índigo."),
 (10,"Iridium","Brillos de arcoíris sobre metal pulido.","Rainbow sheen on polished metal.","Reflexos de arco-íris sobre metal polido."),
 (11,"Ytterbium","Anillos que miden un tiempo lento.","Rings that keep a slower time.","Anéis que marcam um tempo lento."),
 (12,"Yttrium","Pequeñas lámparas blancas encendidas en la roca.","Small white lamps lit among the rocks.","Pequenas lâmpadas brancas acesas na rocha."),
 (13,"Lanthanum","Una cortina de metal que deja ver un pasaje escondido.","A metal curtain revealing a hidden passage.","Uma cortina de metal que revela uma passagem escondida."),
 (14,"Lithium","Piedras livianas flotando sobre la luz del agua.","Light pebbles floating on shining water.","Pedras leves flutuando sobre a luz da água."),
 (15,"Lutetium","Esferas de plata bajo un rayo dorado.","Silver spheres under a golden beam.","Esferas de prata sob um raio dourado."),
 (16,"Niobium","Columnas de metal teñidas de muchos colores.","Metal columns tinted in many colours.","Colunas de metal tingidas de muitas cores."),
 (17,"Osmium","El peso y la calma de grandes bloques en reposo.","The weight and calm of great blocks at rest.","O peso e a calma de grandes blocos em repouso."),
 (18,"Promethium","Una llama suave guardada en filamentos de oro.","A gentle flame kept in golden filaments.","Uma chama suave guardada em filamentos de ouro."),
 (19,"Rhenium","El calor de una forja serena.","The warmth of a quiet forge.","O calor de uma forja serena."),
 (20,"Ruthenium","Ramas de plata con frutos de rubí.","Silver branches bearing ruby fruit.","Ramos de prata com frutos de rubi."),
 (21,"Samarium","Dos formas que se atraen a través del agua.","Two forms drawn to each other across the water.","Duas formas que se atraem através da água."),
 (22,"Tantalum","Gotas pacientes sobre espirales de metal.","Patient drops over metal spirals.","Gotas pacientes sobre espirais de metal."),
 (23,"Terbium","Un resplandor verde que nace desde dentro.","A green radiance born from within.","Um brilho verde que nasce de dentro."),
 (24,"Thulium","Cintas de luz boreal sobre la roca.","Ribbons of northern light above the rock.","Fitas de luz boreal sobre a rocha."),
 (25,"Gadolinium","Escarcha y agujas de plata alrededor de una esfera de luz.","Frost and silver needles around a sphere of light.","Geada e agulhas de prata ao redor de uma esfera de luz."),
]
ALBUM = {
"es": """Bajo la tierra, y dentro de nosotros, hay cosas raras y difíciles de encontrar. «Metales Raros» es mi primera experimentación en música electrónica: una colección de piezas con elementos en común, que miran a la química, a la tabla periódica y a la mineralogía como expresión de la intimidad misma de la creación y de la tierra. Sus imágenes remiten al interior de la tierra y al nuestro: lo elemental, lo íntimo, lo básico, lo preciado, lo fundamental.

Si alguna vez has necesitado silencio para estudiar, descansar o mirar hacia dentro, esta música es para acompañarte. Baja con calma y descubre.""",
"en": """Beneath the earth, and within us, there are things that are rare and hard to find. “Rare Metals” is my first experiment in electronic music: a collection of pieces sharing common elements, looking to chemistry, the periodic table and mineralogy as an expression of the very intimacy of creation and of the earth. Its images point to the inside of the earth and of ourselves: what is elemental, intimate, basic, precious, fundamental.

If you have ever needed quiet to study, rest or look inward, this music is here to keep you company. Go down slowly and discover.""",
"pt": """Debaixo da terra, e dentro de nós, há coisas raras e difíceis de encontrar. “Metais Raros” é minha primeira experiência em música eletrônica: uma coleção de peças com elementos em comum, que olha para a química, a tabela periódica e a mineralogia como expressão da própria intimidade da criação e da terra. Suas imagens remetem ao interior da terra e ao nosso: o elementar, o íntimo, o básico, o precioso, o fundamental.

Se alguma vez você precisou de silêncio para estudar, descansar ou olhar para dentro, esta música é para lhe fazer companhia. Desça com calma e descubra."""}
T = {"es": "{i:02d} · {n} · Metales Raros | Música para estudiar y relajarse",
     "en": "{i:02d} · {n} · Rare Metals | Calm Music for Study and Relaxation",
     "pt": "{i:02d} · {n} · Metais Raros | Música calma para estudar e relaxar"}
PIE = {"es": "Melodía por Juan Pablo Marichal\nColección completa: https://www.youtube.com/playlist?list=PLe9FCe99c-hU",
       "en": "Melody by Juan Pablo Marichal\nFull collection: https://www.youtube.com/playlist?list=PLe9FCe99c-hU",
       "pt": "Melodia por Juan Pablo Marichal\nColeção completa: https://www.youtube.com/playlist?list=PLe9FCe99c-hU"}
TAGS = {"es": "Metales Raros,Juan Pablo Marichal,música para estudiar,música para relajarse,meditación,música instrumental,electrónica calma,ambient",
        "en": "Rare Metals,Juan Pablo Marichal,study music,relaxing music,meditation,instrumental,calm electronic,ambient",
        "pt": "Metais Raros,Juan Pablo Marichal,música para estudar,música relaxante,meditação,instrumental,eletrônica calma,ambient"}
filas = []
for num, n, *img in P:
    f = {"numero": num, "archivo_mp4": f"{n.lower()}_v1.mp4",
         "en_playlist": "SI" if num else "NO", "visibilidad": "Público", "estado_ficha": "PUBLICADO"}
    for i, l in enumerate(("es", "en", "pt")):
        f[f"titulo_{l}"] = T[l].format(i=num, n=n)
        f[f"descripcion_{l}"] = f"{img[i]}\n\n{ALBUM[l]}\n\n{PIE[l]}"
        f[f"etiquetas_{l}"] = f"{n},{TAGS[l]}"
    assert all(len(f[f"titulo_{l}"]) <= 100 for l in ("es", "en", "pt"))
    filas.append(f)
caps = Path("P:/Canciones/video/metales-raros/subida/capitulos.txt").read_text(encoding="utf-8").strip()
ALB = {"es": "Metales Raros · Álbum completo | Música para estudiar y relajarse",
       "en": "Rare Metals · Full Album | Calm Music for Study and Relaxation",
       "pt": "Metais Raros · Álbum completo | Música calma para estudar e relaxar"}
a = {"numero": 0, "archivo_mp4": "00 - Metales Raros - album completo.mp4", "en_playlist": "NO", "visibilidad": "Público", "estado_ficha": "PUBLICADO"}
for l in ("es", "en", "pt"):
    a[f"titulo_{l}"] = ALB[l]
    a[f"descripcion_{l}"] = f"{ALBUM[l]}\n\n{PIE[l]}\n\n{caps}"
    a[f"etiquetas_{l}"] = TAGS[l]
    assert len(ALB[l]) <= 100 and len(a[f"descripcion_{l}"]) <= 5000
filas.insert(0, a)
with open(AQUI / "fichas.csv", "w", encoding="utf-8-sig", newline="") as h:
    w = csv.DictWriter(h, filas[0].keys()); w.writeheader(); w.writerows(filas)
md = ["# Metales Raros: publicación", "", "Publicado el 31-dic-2026: 25 piezas, álbum completo y lista (https://www.youtube.com/playlist?list=PLe9FCe99c-hU). Fichas por video: `fichas.csv` (se regenera con `python fichas.py`).", "",
      "## Origen (palabras del autor, 31-dic-2026)", "",
      "> Metales raros nació como mi primera experimentación en música electrónica. Tuve la idea de generar varias piezas con elementos en común dentro de una colección y mi imaginación voló hacia la química y hacia la tabla periódica, hacia la minerología, como expresión de la intimidad misma de la creación y de la tierra, y hacia aquello que es peculiar y \"raro\" y difícil de encontrar. Así nació la idea de \"Metales raros\", con imágenes que remiten al interior de la tierra y de nosotros mismos, sublimando nuestra propia expresión y emociones. Es lo elemental, lo íntimo, lo interior, lo básico, lo preciado, lo fundamental.", ""]
for l, t in (("es", "Lista: Metales Raros · Música para estudiar y relajarse"), ("en", "Playlist: Rare Metals · Calm Music for Study and Relaxation"), ("pt", "Playlist: Metais Raros · Música calma para estudar e relaxar")):
    md += [f"## {t}", "", ALBUM[l], ""]
md += ["## Notas", "", "- Título: número de dos dígitos, pieza, colección y propósito (es, en, pt).",
       "- Gadolinium es la pieza 25 (no figura en el álbum distribuido).",
       "- Pendiente: confirmar que el audio es el mismo de «Rare metals - Acoustic» (SoundOn) antes de usar ISRC."]
(AQUI / "PUBLICACION.md").write_text("\n".join(md) + "\n", encoding="utf-8")
print(len(filas), "fichas")
