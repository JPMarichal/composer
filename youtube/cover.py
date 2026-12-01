"""Portada estandar de YouTube, con la tipografia de los primeros videos del canal (miniaturas/ESTILO.md).

  python cover.py imagen.png "Titulo" carpeta_salida [--author "Canción por Juan Pablo Marichal"]

Salidas: portada_1920x1080.png (primer cuadro del video) y miniatura_1280x720.png (la misma, reducida).
Estilo: titulo grande en MAYUSCULAS (Cambria Bold, crema, contorno oscuro y sombra) y debajo
«Canción por Juan Pablo Marichal», para que se entienda de un vistazo que es una cancion.
Titulo en 52 % del alto y autoria en 66,5 % (la duracion de YouTube tapa abajo a la derecha desde 70 %).
Degradado oscuro de 52 % hacia abajo; color algo mas vivo.
"""
import argparse, os, textwrap
from PIL import Image, ImageDraw, ImageEnhance, ImageFont, ImageFilter

FONT = r"C:\Windows\Fonts\cambriab.ttf"            # serif del titulo y de la autoria
FONT_AUTHOR = r"C:\Windows\Fonts\bahnschrift.ttf"  # sans del boton (endcard.py)
CREAM = (255, 246, 226)
EDGE = (30, 20, 10)
AUTHOR = "Canción por Juan Pablo Marichal"

def width(font, text, tracking):
    d = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    return sum(d.textlength(c, font=font) for c in text) + tracking * (len(text) - 1)

def fit_lines(text, H, max_w, size0, tracking, size_one_line):
    """Una sola linea mientras quede grande; si no, dos."""
    size = size0
    while size > 40:
        f = ImageFont.truetype(FONT, size)
        if width(f, text, tracking) <= max_w:
            return [text], f
        if size <= size_one_line:
            lines = textwrap.wrap(text, width=max(8, len(text) // 2 + 3))
            if len(lines) <= 2 and all(width(f, l, tracking) <= max_w for l in lines):
                return lines, f
        size -= 4
    return [text], ImageFont.truetype(FONT, 40)

def draw_text(img, text, cx, cy, font, tracking):
    """Texto centrado en (cx, cy) con sombra difusa y contorno oscuro."""
    W, H = img.size
    edge = max(1, round(H * 3 / 720))
    drop = H * 5 / 720
    start = cx - width(font, text, tracking) / 2
    for shadow in (True, False):
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
        x = start
        for c in text:
            if shadow:
                d.text((x + drop * .7, cy + drop), c, font=font, fill=(0, 0, 0, 235), anchor="lm")
            else:
                d.text((x, cy), c, font=font, fill=CREAM, anchor="lm", stroke_width=edge, stroke_fill=EDGE)
            x += d.textlength(c, font=font) + tracking
        if shadow:
            layer = layer.filter(ImageFilter.GaussianBlur(H * 7 / 720))
        img = Image.alpha_composite(img, layer)
    return img

def title_block(img, title, author, cx, ytitle, wmax, size, gap=.145):
    """Titulo grande + autoria. Devuelve la imagen RGBA y la altura (px) donde queda la autoria."""
    W, H = img.size
    tracking = H * 4 / 720
    lines, f = fit_lines(title.upper(), H, W * wmax, int(H * size), tracking, int(H * .13))
    lh = f.size * 1.14
    top = H * ytitle - (len(lines) - 1) * lh / 2
    for i, line in enumerate(lines):
        img = draw_text(img, line, W * cx, top + i * lh, f, tracking)
    ya = top + (len(lines) - 1) * lh + max(H * gap, f.size * .95)
    fs = int(H * 50 / 720)
    fa = ImageFont.truetype(FONT, fs)
    while width(fa, author, tracking) > W * min(.90, wmax + .06):
        fs -= 2; fa = ImageFont.truetype(FONT, fs)
    return draw_text(img, author, W * cx, ya, fa, tracking), ya

def compose(img, title, author=AUTHOR, W=1920, H=1080, cx=.5, wmax=.90, ytitle=.52):
    img = img.convert("RGB").resize((W, H), Image.LANCZOS)
    img = ImageEnhance.Color(ImageEnhance.Contrast(img).enhance(1.12)).enhance(1.18).convert("RGBA")
    shade = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(shade)
    start = int(H * (ytitle - .02))
    for y in range(start, H):
        t = (y - start) / (H - start)
        d.line([(0, y), (W, y)], fill=(8, 6, 3, int(215 * max(0, min(1, t * 1.15)) ** 1.5)))
    img = Image.alpha_composite(img, shade)
    img, _ = title_block(img, title, author, cx, ytitle, wmax, 124 / 720)
    return img.convert("RGB")

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("image"); p.add_argument("title"); p.add_argument("out")
    p.add_argument("--author", default=AUTHOR)
    p.add_argument("--cx", type=float, default=.5, help="centro horizontal del bloque de texto (0-1)")
    p.add_argument("--wmax", type=float, default=.90, help="ancho maximo del titulo (fraccion)")
    p.add_argument("--ytitle", type=float, default=.52, help="altura del titulo (fraccion del alto)")
    a = p.parse_args()
    os.makedirs(a.out, exist_ok=True)
    portada = compose(Image.open(a.image), a.title, a.author, cx=a.cx, wmax=a.wmax, ytitle=a.ytitle)
    portada.save(os.path.join(a.out, "portada_1920x1080.png"))
    # la miniatura es el mismo primer cuadro (titulo y autoria), solo reducido
    portada.resize((1280, 720), Image.LANCZOS).save(os.path.join(a.out, "miniatura_1280x720.png"))
