"""Reescribe la tabla de «Ya no te dejaré»: hielo en la introducción y en la línea 1; deshielo desde la línea 2 (sin nieve)."""
import re

p = "build_tabla.py"
s = open(p, encoding="utf-8").read()

s = s.replace("long modest winter clothing", "long modest clothing")

NUEVAS = {
 "07_cielo_cremallera": '("07_cielo_cremallera", None, 3, "Cuando se abra el cielo", "P", AZUL + f"{HER} seen from behind at the wooden gate of the small light-wood house in a wet thawed field with puddles and bare trees, looking up at a heavy gray sky that is splitting open along one long seam like a zipper, a blade of golden light pouring through the gap, her breath visible in the cool air, wide cinematic shot"),',
 "08_te_vere": '("08_te_vere", None, 4, "¡Te veré!", "P", AZUL + f"Seen from the gate of the small house, a long wet dirt road shining with puddles to the horizon where {HIM} walks toward the house carrying a small suitcase, tiny in the distance, the sky glowing gold behind him, a lit lantern on the gatepost in the foreground"),',
 "09_anden": '("09_anden", None, 5, "En enero", "P", AZUL + f"{HIM} stands alone on an empty wet railway platform at dawn holding a small leather suitcase, a train with a golden headlight very far down the long straight track, thin mist, his breath visible, nobody else in the picture"),',
 "10_nieve_dorada": '("10_chispas_doradas", None, 6, "Para el año nuevo", "N", AZUL + "A silent burst of golden sparks rising from the chimney of the small house and exploding in a clearing blue-gray sky like a firework made of seeds of light, over a wet field with bare trees"),',
 "13_huellas_campo": '("13_huellas_campo", None, 9, "En enero", "N", AZUL + "Fresh footprints of a single traveler crossing a vast plowed field of dark wet soil in a long gentle curve toward a small house on a rise, puddles reflecting a low golden sun and long soft shadows"),',
 "14_reflejo_vidrio": '("14_reflejo_vidrio", None, 10, "Me verás de nuevo", "P", AZUL + f"{HER} seen from inside the dim room standing at the window, in the window glass the faint ghostly reflection of {HIM} walking toward the house across a wet green-brown field with puddles"),',
 "15_alientos_se_unen": '("15_alientos_se_unen", None, 11, "Me uniré a tu aliento", "P", AZUL + f"{HER} and {HIM} stand far apart in a misty wet meadow facing each other in profile, their warm breaths rise as two clouds that meet in the middle and merge into one glowing cloud, wide shot"),',
 "17_gotas_luciernagas": '("17_gotas_luciernagas", None, 13, "En enero", "N", AZUL + "The wooden porch of the small house with a window glowing amber, the water dripping from the roof edge turns into drops that float upward like tiny lanterns, wet boards"),',
 "18_cerca_luz": '("18_cerca_luz", None, 14, "En enero", "N", AZUL + "Wet wooden fence posts each wearing a small cap of warm golden light, the fence line leading to the gate at blue dusk, puddles on the path"),',
 "19_copos_suspendidos": '("19_gotas_suspendidas", None, 15, "En enero", "N", AZUL + "Thousands of water droplets hanging motionless in the air over a wet meadow, lit gold by a low sun"),',
 "20_banca_porche": '("20_banca_porche", None, 16, "Aquí estaré", "P", AZUL + f"{HIM} sits on the wooden bench on the porch of the small house with his hat on his knee, the amber window glowing behind him, a single green sprout at his boot"),',
 "21_porton_abierto": '("21_porton_abierto", None, 17, "En enero", "N", AZUL + "The wooden gate wide open onto a muddy road, a ribbon of green grass showing along its edges, soft morning mist"),',
 "22_carambanos": '("22_gotas_brotes", None, 18, "En enero", "N", AZUL + "Water dripping from the porch roof edge in golden drops that land on the wooden floor and each grow a tiny green sprout"),',
 "24_botas_firmes": '("24_botas_firmes", None, 20, "Y no me iré", "N", AZUL + "A pair of man\'s leather boots planted firmly in wet earth before the closed front door of the small house, a small suitcase set down beside them, warm lamplight under the door"),',
 "25_placas_hielo": '("25_rio_crecido", 95.0, None, "(interludio)", "N", VERDE + "A swollen river flowing fast and clear through bare trees, reflecting golden light, spring thaw"),',
 "26_brote_rama": '("26_brote_rama", 99.8, None, "(interludio)", "N", VERDE + "Extreme close view of a bare tree branch beaded with water drops and a first green bud opening at its tip, the wet field softly blurred behind"),',
 "27_camino_reflejo": '("27_camino_reflejo", 104.6, None, "(interludio)", "N", VERDE + "A wet road reflecting a pale green morning sky like a mirror, wide empty landscape"),',
 "28_verde_entre_nieve": '("28_verde_entre_tierra", None, 21, "En enero", "N", VERDE + "Morning light over a wet brown field that has begun to show patches of tender green grass, the small house with smoke rising from its chimney"),',
 "29_reloj_sombras": '("29_reloj_sombras", None, 22, "Cuando sea el momento", "N", VERDE + "A giant clock face formed by the long shadows of the fence posts on the wet earth at sunrise, the shadow hands pointing to the gate"),',
 "32_guantes_baranda": '("32_guantes_baranda", None, 25, "En enero", "N", VERDE + "A pair of woolen gloves resting on the porch rail in soft ocher morning light, water dripping from the roof"),',
 "33_brote_gigante": '("33_brote_gigante", None, 26, "Como un renuevo", "N", VERDE + "A single green shoot as tall as a tree with bright unfurling leaves growing out of the wet earth beside the small house"),',
 "34_pasto_rompe_nieve": '("34_pasto_rompe_tierra", None, 27, "Que surge del suelo", "N", VERDE + "The dark wet ground splitting open and spring grass pouring up like green light across the whole field"),',
 "40_amanecer_inunda": '("40_amanecer_inunda", None, 33, "En enero", "N", ORO + "Golden sunrise flooding a field, the small house with every window lit, the wet earth turning into meadow"),',
 "41_linea_flores": '("41_linea_flores", None, 34, "En enero", "N", ORO + "A line of golden light running across a meadow where patches of bare earth burst into wildflowers"),',
 "49_diagonal_primavera": '("49_diagonal_primavera", 184.0, None, "(final)", "N", ORO + "A wide aerial view of the field turning from brown to green along one long diagonal line, a road winding to the small house"),',
}
n = 0
for k, v in NUEVAS.items():
    pat = re.compile(r'^ \("' + re.escape(k) + r'".*$', re.M)
    assert pat.search(s), k
    s = pat.sub(lambda m: " " + v, s, count=1); n += 1
open(p, "w", encoding="utf-8").write(s)
print("lineas reescritas:", n)
