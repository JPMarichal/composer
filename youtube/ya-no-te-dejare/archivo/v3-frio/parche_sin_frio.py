"""Quita el frío: enero SIN hielo. Solo queda un deshielo inicial (últimos restos de nieve/hielo al amanecer y en la línea 2)."""
import re
p = "build_tabla.py"
s = open(p, encoding="utf-8").read()

# paletas cálidas
s = re.sub(r'^GRIS = .*$', 'GRIS = "Palette of soft warm gray, pale gold and light blue at a gentle dawn. "', s, flags=re.M)
s = re.sub(r'^AZUL = .*$', 'AZUL = "Palette of light sky blue, warm gold sunlight and fresh greens. "', s, flags=re.M)

NUEVAS = {
 "01_campo_vacio": '("01_campo_vacio", 3.5, None, "(intro)", "N", GRIS + "A wide damp field at gentle golden dawn, the last small patches of melting snow among wet brown grass, a small light-wood house far away with one glowing window, soft warm light"),',
 "02_lago_helado": '("02_rio_corriendo", 9.0, None, "(intro)", "N", GRIS + "A clear river flowing calmly through a damp meadow at dawn, a few last pieces of ice melting at its banks, warm golden light on the water"),',
 "04_circulo_escarcha": '("04_gota_vidrio", 20.0, None, "(intro)", "N", GRIS + "Extreme close view of a single water drop sliding down a clean window pane in the morning light, a blurred green-brown field and a golden sky outside"),',
 "05_sol_pequeno": '("05_sol_pequeno", None, 1, "En enero", "N", GRIS + "January sunrise, the sun a pale golden disk rising over a damp field, long soft shadows, a small house in the distance with a lit window"),',
 "06_hielo_se_funde": '("06_ultimo_hielo", None, 2, "Cuando no haya hielo", "N", GRIS + "A stream running clear and fast through a damp meadow, around its last small floating piece of ice melting away in the golden light, patches of green grass on both banks"),',
 "07_cielo_se_abre": '("07_cielo_se_abre", None, 3, "Cuando se abra el cielo", "P", AZUL + f"{HER} seen from behind at the wooden gate of a small light-wood house in a green-brown field after the rain, looking up as gray clouds break apart and broad golden sunbeams fall through the gap onto the field, wide shot"),',
 "09_anden": '("09_anden", None, 5, "En enero", "P", AZUL + f"{HIM} stands alone on an empty railway platform at dawn with {BAG} over his shoulder and a relaxed smile, a train with a golden headlight far down the long straight track, nobody else in the picture"),',
 "11_emprendiendo_vuelo": '("11_emprendiendo_vuelo", None, 7, "Emprendiendo el vuelo", "P", AZUL + f"{HIM} walks away from the camera along a dirt road through green fields at dawn carrying {BAG}, a flock of pale birds flying ahead along the road, wide shot"),',
 "12_mira_atras": '("12_mira_atras", None, 8, "Yo regresaré", "P", AZUL + f"{HIM} stops on the dirt road and looks back over his shoulder with a gentle smile toward the small house with its lit window far behind, {BAG} in his hand, the road curving back to the house, soft morning light"),',
 "15_alientos_se_unen": '("15_se_miran_prado", None, 11, "Me uniré a tu aliento", "P", AZUL + f"{HER} and {HIM} stand a few steps apart in a green meadow in soft morning light facing each other in profile, both smiling, wide shot"),',
 "21_porton_abierto": '("21_porton_abierto", None, 17, "En enero", "N", AZUL + "The wooden gate wide open onto a muddy road, a ribbon of green grass showing along its edges, soft morning light"),',
}
n = 0
for k, v in NUEVAS.items():
    pat = re.compile(r'^ \("' + re.escape(k) + r'".*$', re.M)
    assert pat.search(s), k
    s = pat.sub(lambda m: " " + v, s, count=1); n += 1
s = s.replace("Decisiones del autor (2026-11-16): enero SIN hielo (deshielo desde la línea 2);",
              "Decisiones del autor (2026-11-16): enero SIN hielo («cuando no haya hielo»: el hielo ya pasó; solo un deshielo inicial);")
s = s.replace("Hielo solo en la espera (introducción y línea 1); deshielo desde «Cuando no haya hielo». ",
              "Sin hielo ni frío: solo los últimos restos de nieve al inicio; luz cálida, tierra mojada y verdes. ")
s = s.replace("Paleta: gris azulado y lavanda → azul fresco con primeros dorados → verdes tiernos y ocres → ámbar de lámpara → oro de primavera.",
              "Paleta: gris cálido y oro pálido → azul cielo con oro y verdes frescos → verdes tiernos y ocres → ámbar de lámpara → oro de primavera.")
open(p, "w", encoding="utf-8").write(s)
print("reescritas:", n)
