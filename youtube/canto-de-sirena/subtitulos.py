"""Subtitulos en español para subir a YouTube.

Uso:  python subtitulos.py   -> canto_de_sirena.es.srt
Tiempos: alineacion automatica (letra.srt.json) contrastada con la transcripcion del audio.
"""
from pathlib import Path

AQUI = Path(__file__).parent
SALIDA = AQUI / "canto_de_sirena.es.srt"

LINEAS = [
    (16.00, 19.50, "He recorrido ya la tierra a mi antojo,"),
    (20.08, 23.46, "le he arrebatado el territorio a Poseidón."),
    (24.04, 27.20, "Me he acostumbrado a aventurarme con arrojo"),
    (27.36, 29.00, "al Amazonas y he sorteado"),
    (29.00, 31.05, "la bravura del tifón."),
    (31.90, 35.40, "He remontado entre feroces tempestades"),
    (35.96, 39.55, "olas que solo se contemplan con temor."),
    (39.80, 43.05, "He derrotado a cada monstruo de los mares,"),
    (43.08, 44.95, "a krakens y calamares"),
    (45.12, 48.12, "se ha enfrentado mi cañón."),
    (48.40, 51.40, "Y, envalentonado,"),
    (52.38, 55.10, "no puse atención."),
    (57.14, 59.18, "Entré a un mar prohibido"),
    (59.18, 62.00, "y te oí…"),
    (64.80, 68.00, "Canto de sirena,"),
    (69.40, 72.40, "desde que oí tu voz"),
    (73.15, 75.60, "quedé hipnotizado,"),
    (76.30, 79.65, "fascinado."),
    (81.20, 83.80, "Canto de sirena,"),
    (84.64, 87.80, "voz de ruiseñor,"),
    (88.75, 91.85, "quedé capturado"),
    (92.30, 95.20, "a tu lado."),
    (96.38, 99.90, "De norte a sur he contemplado maravillas,"),
    (100.62, 103.75, "todos los vientos empujaron mi galeón."),
    (104.10, 107.70, "Me había olvidado que las cosas más sencillas"),
    (107.76, 109.70, "pueden reducir a astillas"),
    (109.88, 111.60, "el más duro corazón."),
    (111.90, 116.00, "Y creí que nada"),
    (117.36, 120.75, "me podría afectar."),
    (120.90, 124.20, "Miré al mar en calma"),
    (124.40, 128.40, "y te oí…"),
    (128.86, 132.70, "Canto de sirena,"),
    (134.18, 136.30, "desde que oí tu voz"),
    (136.64, 140.30, "quedé hipnotizado,"),
    (141.12, 145.05, "fascinado."),
    (145.10, 148.55, "Canto de sirena,"),
    (149.80, 152.50, "tu voz me atrapó,"),
    (153.88, 156.60, "no puedo apartarme"),
    (157.05, 160.00, "de tu lado."),
    (177.30, 180.90, "Canto de sirena,"),
    (181.10, 184.20, "desde que oí tu voz"),
    (184.46, 188.80, "quedé hipnotizado,"),
    (189.58, 192.80, "fascinado."),
    (193.30, 197.15, "Canto de sirena,"),
    (198.14, 200.60, "voz de inspiración,"),
    (202.00, 205.30, "no voy a apartarme"),
    (205.50, 208.35, "de tu lado."),
    (209.60, 210.82, "Eres mi paz,"),
    (210.90, 211.80, "eres mi paz,"),
    (211.94, 213.10, "eres mi paz."),
    (213.16, 216.30, "Eres mi hogar,"),
    (218.06, 219.60, "eres mi mar,"),
    (219.74, 220.80, "mi navegar,"),
    (220.88, 224.00, "mi estrella polar."),
]


def reloj(t):
    ms = round(t * 1000)
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def main():
    for (a, b, t), siguiente in zip(LINEAS, LINEAS[1:] + [(999, 999, "")]):
        assert a < b <= siguiente[0] + 1e-9, f"traslape en {t!r}"
    bloques = [f"{i}\n{reloj(a)} --> {reloj(b)}\n{t}\n" for i, (a, b, t) in enumerate(LINEAS, 1)]
    SALIDA.write_text("\n".join(bloques), encoding="utf-8")
    print(len(bloques), "subtitulos ->", SALIDA.name)


if __name__ == "__main__":
    main()
