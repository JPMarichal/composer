"""Miniatura de contraste (antes/despues): izquierda seca, derecha verde, corte diagonal, titulo grande.
  python miniatura_split.py seca.png verde.png salida.png "LINEA 1" "LINEA 2" [autor]
"""
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance

W, H = 1280, 720
FONT = r"C:\Windows\Fonts\cambriab.ttf"
CREAM = (255, 246, 226)

def cover(p):
    im = Image.open(p).convert("RGB")
    s = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x, y = (im.width - W) // 2, (im.height - H) // 2
    return im.crop((x, y, x + W, y + H))

def boost(im, c=1.18, s=1.22):
    return ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(c)).enhance(s)

dry, wet, out, l1, l2 = sys.argv[1:6]
author = sys.argv[6] if len(sys.argv) > 6 else ""
a, b = boost(cover(dry)), boost(cover(wet))
# mascara diagonal con borde suave
m = Image.new("L", (W * 2, H * 2), 0)
ImageDraw.Draw(m).polygon([(0, 0), (W * 2 * .56, 0), (W * 2 * .44, H * 2), (0, H * 2)], fill=255)
m = m.filter(ImageFilter.GaussianBlur(10)).resize((W, H), Image.LANCZOS)
img = Image.composite(a, b, m)
# sombra suave central para el texto
sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ImageDraw.Draw(sh).rectangle((0, int(H * .18), W, int(H * .74)), fill=(10, 8, 4, 95))
img = Image.alpha_composite(img.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(70)))
d = ImageDraw.Draw(img)
f = ImageFont.truetype(FONT, 138)
for i, t in enumerate((l1, l2)):
    y = H * (.26 + .24 * i)
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(g).text((W / 2 + 4, y + 6), t, font=f, fill=(0, 0, 0, 230), anchor="mm")
    img = Image.alpha_composite(img, g.filter(ImageFilter.GaussianBlur(7)))
    d = ImageDraw.Draw(img)
    d.text((W / 2, y), t, font=f, fill=CREAM, anchor="mm", stroke_width=3, stroke_fill=(30, 20, 10))
if author:
    bd = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(bd).rectangle((0, int(H * .58), W, int(H * .76)), fill=(8, 6, 3, 120))
    img = Image.alpha_composite(img, bd.filter(ImageFilter.GaussianBlur(25)))
    fa = ImageFont.truetype(r"C:\Windows\Fonts\cambriab.ttf", 44)
    x0, y0 = W / 2, H * .665
    tot = sum(d.textlength(c, font=fa) for c in author) + 4 * (len(author) - 1)
    for layer, col, off in ((1, (0, 0, 0, 230), 3), (0, CREAM, 0)):
        g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
        x = x0 - tot / 2
        for c in author:
            gd.text((x + off, y0 + off), c, font=fa, fill=col, anchor="lm", stroke_width=3, stroke_fill=(30, 20, 10, 255))
            x += d.textlength(c, font=fa) + 4
        if layer: g = g.filter(ImageFilter.GaussianBlur(4))
        img = Image.alpha_composite(img, g)
img.convert("RGB").save(out, quality=94)
print("ok", out)
