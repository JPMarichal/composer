import re
p = "build_tabla.py"
s = open(p, encoding="utf-8").read()
NUEVAS = {
 "04_hoja_ramita": '("04_circulo_escarcha", 20.0, None, "(intro)", "N", GRIS + "Extreme close view of a frosted window pane covered in delicate ice crystals, with one small clear circle wiped in the center as if by a fingertip, through the circle a blurred golden horizon glows, cold blue light on the frame"),',
 "07_cielo_cremallera": '("07_cielo_se_abre", None, 3, "Cuando se abra el cielo", "P", AZUL + f"{HER} seen from behind at the wooden gate of a small light-wood house in the distance, in a wet thawed field with puddles and bare trees, looking up at a heavy gray sky that is parting in the middle like two enormous curtains of cloud, a vast column of golden light pouring through the opening onto the field, her breath visible in the cool air, wide cinematic shot"),',
 "50_brote_hoja": '("50_brote_tablas", 191.0, None, "(final)", "N", ORO + "A small bright green sprout growing out of a crack between the wooden boards of the porch, soft golden morning light, a blurred green meadow and the lit window behind"),',
}
for k, v in NUEVAS.items():
    pat = re.compile(r'^ \("' + re.escape(k) + r'".*$', re.M)
    assert pat.search(s), k
    s = pat.sub(lambda m: " " + v, s, count=1)
open(p, "w", encoding="utf-8").write(s)
print("ok")
