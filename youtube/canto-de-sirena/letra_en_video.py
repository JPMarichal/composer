"""Integra la letra en el video (estandar del canal) con el mismo estilo de los titulos de Resolve.

Uso:  python letra_en_video.py   (requiere canto_de_sirena_sin_letra.mp4) -> canto_de_sirena_final.mp4
Estilo de skills/youtube-montaje-resolver/scripts/build_fcpxml_tabla.py: Helvetica (aqui Arial) negrita 60,
blanca, sombra negra 80 % a 4 px en diagonal, centrada, 38 % del alto por debajo del centro.
"""
import subprocess

import subtitulos

AQUI = subtitulos.AQUI
ENTRADA = AQUI / "canto_de_sirena_sin_letra.mp4"
SALIDA = AQUI / "canto_de_sirena_final.mp4"
ASS = AQUI / "letra.ass"
Y = round(1080 * (0.5 + 0.38))  # = 950


def reloj(t):
    cs = round(t * 100)
    h, cs = divmod(cs, 360000)
    m, cs = divmod(cs, 6000)
    s, cs = divmod(cs, 100)
    return f"{h}:{m:02d}:{s:02d}.{cs:02d}"


def main():
    cabecera = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Letra,Arial,68,&H00FFFFFF,&H00FFFFFF,&H00000000,&H33000000,-1,0,0,0,100,100,0,0,1,0,3,5,60,60,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    # el punto final y las comas de cierre no se muestran en pantalla
    lineas = [f"Dialogue: 0,{reloj(a)},{reloj(b)},Letra,,0,0,0,,{{\\pos(960,{Y})}}{t.rstrip(',.')}"
              for a, b, t in subtitulos.LINEAS]
    ASS.write_text(cabecera + "\n".join(lineas) + "\n", encoding="utf-8-sig")
    temporal = AQUI / "canto_de_sirena_final.tmp.mp4"
    # ruta relativa: el filtro ass no admite bien los dos puntos de las rutas de Windows
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", ENTRADA.name, "-vf", f"ass={ASS.name}",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
                    "-c:a", "copy", "-movflags", "+faststart", temporal.name], check=True, cwd=AQUI)
    temporal.replace(SALIDA)
    print("LISTO", SALIDA.name, len(lineas), "lineas")


if __name__ == "__main__":
    main()
