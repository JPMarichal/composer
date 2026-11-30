"""Miniatura con el estilo del canal: foto recortada con rostro arriba, titulo serif crema en una linea,
'cancion por JPMarichal' debajo, degradado oscuro inferior y color calido.
  python miniatura_estilo.py imagen salida "TITULO" x0 y0 x1 y1 [--grade warm|cool] [--title-size 120]
(x0..y1 = recorte de la imagen original; se reescala a 1280x720.)
"""
import argparse
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance

W, H = 1280, 720
SERIF = r"C:\Windows\Fonts\cambriab.ttf"
CREAM = (255, 246, 226)
EDGE = (30, 20, 10)
AUTHOR = "canción por JPMarichal"

ap = argparse.ArgumentParser()
ap.add_argument("src"); ap.add_argument("out"); ap.add_argument("title")
ap.add_argument("box", nargs=4, type=int)
ap.add_argument("--title-size", type=int, default=124)
ap.add_argument("--title-y", type=float, default=.52)
ap.add_argument("--warm", type=float, default=1.0)
ap.add_argument("--line-gap", type=float, default=.15)
ap.add_argument("--author", default=AUTHOR)
ap.add_argument("--author-y", type=float, default=.665)
a = ap.parse_args()

im = Image.open(a.src).convert("RGB").crop(tuple(a.box)).resize((W, H), Image.LANCZOS)
im = ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(1.12)).enhance(1.18)
if a.warm != 1.0:
    r, g, b = im.split()
    r = r.point(lambda v: min(255, int(v * a.warm))); b = b.point(lambda v: int(v / a.warm))
    im = Image.merge("RGB", (r, g, b))
im = im.convert("RGBA")

# vineta + degradado oscuro inferior
sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(sh)
for y in range(int(H * .52), H):
    t = (y - H * .52) / (H * .48)
    d.line([(0, y), (W, y)], fill=(8, 6, 3, int(215 * max(0, min(1, t * 1.15)) ** 1.5)))
im = Image.alpha_composite(im, sh)

def spaced_width(f, s, tr):
    d0 = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    return sum(d0.textlength(c, font=f) for c in s) + tr * (len(s) - 1)

def draw_text(img, text, cy, size, tracking, shadow=6):
    f = ImageFont.truetype(SERIF, size)
    while spaced_width(f, text, tracking) > W * .90:
        size -= 4; f = ImageFont.truetype(SERIF, size)
    tot = spaced_width(f, text, tracking)
    for layer in (0, 1):
        g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
        x = W / 2 - tot / 2
        for c in text:
            if layer == 0:
                gd.text((x + 4, cy + shadow), c, font=f, fill=(0, 0, 0, 235), anchor="lm")
            else:
                gd.text((x, cy), c, font=f, fill=CREAM, anchor="lm", stroke_width=3, stroke_fill=EDGE)
            x += gd.textlength(c, font=f) + tracking
        if layer == 0: g = g.filter(ImageFilter.GaussianBlur(7))
        img = Image.alpha_composite(img, g)
    return img

for i, line in enumerate(a.title.split("|")):
    im = draw_text(im, line, H * (a.title_y + i * a.line_gap), a.title_size, 4)
im = draw_text(im, a.author, H * a.author_y, 44, 4, shadow=4)
im.convert("RGB").save(a.out, quality=94)
print("ok", a.out)
