"""Tarjeta final de YouTube, diseñada alrededor de los elementos reales de la pantalla final.

  python endcard.py imagen.png "Titulo" salida.png [--author "Canción por Juan Pablo Marichal"] [--guia vista.png]

La tarjeta NO dibuja botones falsos: YouTube no deja enlazar zonas de la imagen. Deja dos huecos donde en
YouTube Studio se colocan los elementos, ambos durante toda la tarjeta y sin tapar ningun texto:
  - un aro dorado, para el elemento «Suscribirse» (circulo con la foto del canal);
  - un marco, para el elemento «Video» (mejor opcion para el usuario).
Posiciones en SUB y VIDEO (px sobre 1920x1080; medidas de los elementos tomadas en el editor el 2026-11-30).
--guia guarda una vista con los elementos simulados, solo para revisar; no es para el video.
Reutiliza title_block() de cover.py (misma tipografia que la portada).
"""
import argparse, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import cover

W, H = 1920, 1080
SUB = (547, 690, 296)               # centro x, centro y, diametro del circulo de YouTube
VIDEO = (1232, 690, 619, 349)       # centro x, centro y, ancho, alto del recuadro de video de YouTube
MARGEN = 12                         # holgura entre el elemento y el aro o marco
GROSOR = 8
GOLD = (236, 196, 112)
YLABEL = 925

def box(cx, cy, w, h, grow=0):
    return (cx - w / 2 - grow, cy - h / 2 - grow, cx + w / 2 + grow, cy + h / 2 + grow)

def huecos(base):
    """Aro y marco dorados con un resplandor suave; interior algo mas oscuro."""
    ss = 2                          # supermuestreo para bordes lisos
    big = (W * ss, H * ss)
    s = lambda b: [v * ss for v in b]
    ring = box(SUB[0], SUB[1], SUB[2], SUB[2], MARGEN + GROSOR)
    frame = box(*VIDEO, grow=MARGEN + GROSOR)
    fill = Image.new("RGBA", big, (0, 0, 0, 0)); d = ImageDraw.Draw(fill)
    d.ellipse(s(ring), fill=(0, 0, 0, 80))
    d.rounded_rectangle(s(frame), 18 * ss, fill=(0, 0, 0, 80))
    line = Image.new("RGBA", big, (0, 0, 0, 0)); d = ImageDraw.Draw(line)
    d.ellipse(s(ring), outline=GOLD + (255,), width=GROSOR * ss)
    d.rounded_rectangle(s(frame), 18 * ss, outline=GOLD + (200,), width=GROSOR // 2 * ss)
    line = line.resize((W, H), Image.LANCZOS)
    glow = line.filter(ImageFilter.GaussianBlur(14))
    for layer in (fill.resize((W, H), Image.LANCZOS), glow, line):
        base = Image.alpha_composite(base, layer)
    return base

def card(src, title, author, label="Suscríbete al canal", video_label="Sigue escuchando",
         oscurecer=.40, ytitle=None, size=None, gap=.145):
    base = src.convert("RGB").resize((W, H), Image.LANCZOS)
    base = Image.blend(base, Image.new("RGB", (W, H), (14, 10, 10)), oscurecer).convert("RGBA")
    # titulo y autoria como en la portada, siempre por encima de los huecos
    lines, _ = cover.fit_lines(title.upper(), H, W * .84, int(H * (size or .14)), H * 4 / 720, int(H * .13))
    dos = len(lines) > 1
    size = size or (.105 if dos else .14)
    ytitle = ytitle or (.205 if dos else .25)
    base, ya = cover.title_block(base, title, author, .5, ytitle, .84, size, gap)
    techo = min(SUB[1] - SUB[2] / 2, VIDEO[1] - VIDEO[3] / 2) - MARGEN - GROSOR   # el marco de video es el mas alto
    assert ya + 50 <= techo, "el texto invade los huecos: subir el título (--ytitle) o reducirlo (--tamano)"
    base = huecos(base)
    f = ImageFont.truetype(cover.FONT, 56)
    for text, cx in ((label, SUB[0]), (video_label, VIDEO[0])):
        base = cover.draw_text(base, text, cx, YLABEL, f, 2)
    return base.convert("RGB")

def guia(tarjeta):
    """La tarjeta con los elementos de YouTube simulados encima."""
    img = tarjeta.convert("RGBA")
    over = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(over)
    d.ellipse(box(SUB[0], SUB[1], SUB[2], SUB[2]), fill=(90, 140, 230, 215))
    d.rectangle(box(*VIDEO), fill=(90, 140, 230, 215))
    f = ImageFont.truetype(cover.FONT_AUTHOR, 40)
    d.text((SUB[0], SUB[1]), "Suscribirse", font=f, fill=(255, 255, 255), anchor="mm")
    d.text((VIDEO[0], VIDEO[1]), "Video", font=f, fill=(255, 255, 255), anchor="mm")
    return Image.alpha_composite(img, over).convert("RGB")

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("image"); p.add_argument("title"); p.add_argument("out")
    p.add_argument("--author", default=cover.AUTHOR)
    p.add_argument("--texto", default="Suscríbete al canal", help="rótulo bajo el aro de suscripción")
    p.add_argument("--texto-video", default="Sigue escuchando", help="rótulo bajo el marco de video")
    p.add_argument("--guia", help="guardar además una vista con los elementos de YouTube simulados")
    p.add_argument("--oscurecer", type=float, default=.40, help="velo oscuro sobre la imagen (0-1)")
    p.add_argument("--ytitle", type=float, help="altura del título (fracción del alto)")
    p.add_argument("--tamano", type=float, help="tamaño del título (fracción del alto)")
    p.add_argument("--gap", type=float, default=.145, help="distancia título-autoría (fracción del alto)")
    a = p.parse_args()
    t = card(Image.open(a.image), a.title, a.author, a.texto, a.texto_video,
             a.oscurecer, a.ytitle, a.tamano, a.gap)
    t.save(a.out)
    if a.guia:
        guia(t).save(a.guia)
    print("ok", a.out)
