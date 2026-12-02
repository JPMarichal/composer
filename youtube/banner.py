"""Banner de canal de YouTube: 2048x1152, texto dentro de la zona segura (1235x338 centrada).

Uso: python youtube/banner.py <imagen.png> <salida.png> [--title JPMarichal] [--tagline "..."]
"""
import argparse
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 2048, 1152
SAFE_W, SAFE_H = 1235, 338
FONT = r"C:\Windows\Fonts\cambriab.ttf"
FONT_TAG = r"C:\Windows\Fonts\bahnschrift.ttf"
CREAM = (255, 244, 222)


def spaced(draw, center, text, font, fill, tracking):
    widths = [draw.textlength(c, font=font) for c in text]
    total = sum(widths) + tracking * (len(text) - 1)
    x = center[0] - total / 2
    for c, w in zip(text, widths):
        draw.text((x, center[1]), c, font=font, fill=fill, anchor="lm")
        x += w + tracking


def fit(font_path, text, size, max_w, draw, tracking=0):
    while size > 20:
        f = ImageFont.truetype(font_path, size)
        w = sum(draw.textlength(c, font=f) for c in text) + tracking * (len(text) - 1)
        if w <= max_w:
            return f
        size -= 2
    return ImageFont.truetype(font_path, 20)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("out")
    ap.add_argument("--title", default="JPMarichal")
    ap.add_argument("--tagline", default="Canciones en español para sentirse acompañado")
    a = ap.parse_args()

    img = Image.open(a.src).convert("RGB")
    # cubrir 2048x1152 sin deformar
    s = max(W / img.width, H / img.height)
    img = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
    img = img.crop(((img.width - W) // 2, (img.height - H) // 2, (img.width - W) // 2 + W, (img.height - H) // 2 + H))

    cx, cy = W / 2, H / 2
    # halo oscuro suave detrás del texto, solo para legibilidad
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((cx - SAFE_W * .46, cy - SAFE_H * .55, cx + SAFE_W * .46, cy + SAFE_H * .55), fill=(10, 20, 10, 120))
    glow = glow.filter(ImageFilter.GaussianBlur(70))
    img = Image.alpha_composite(img.convert("RGBA"), glow)

    d = ImageDraw.Draw(img)
    track_t, track_s = 14, 5
    ft = fit(FONT, a.title, 150, SAFE_W * .86, d, track_t)
    fs = fit(FONT_TAG, a.tagline, 46, SAFE_W * .94, d, track_s)
    ty, sy = cy - 38, cy + 82

    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    spaced(sd, (cx + 3, ty + 4), a.title, ft, (0, 0, 0, 190), track_t)
    spaced(sd, (cx + 2, sy + 3), a.tagline, fs, (0, 0, 0, 190), track_s)
    shadow = shadow.filter(ImageFilter.GaussianBlur(5))
    img = Image.alpha_composite(img, shadow)
    d = ImageDraw.Draw(img)
    spaced(d, (cx, ty), a.title, ft, CREAM, track_t)
    spaced(d, (cx, sy), a.tagline, fs, CREAM, track_s)

    img.convert("RGB").save(a.out, quality=95)
    print("ok", a.out, img.size)


if __name__ == "__main__":
    main()
