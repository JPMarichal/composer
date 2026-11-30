"""Subtitulos para YouTube en español, ingles y portugues (Brasil) con el mismo timeline del video.

Uso:  python subtitulos_idiomas.py  -> canto_de_sirena.{es,en,pt-BR}.srt
Los tiempos salen de subtitulos.LINEAS, la misma tabla con la que se integro la letra en pantalla.
"""
import subtitulos

# Version cantable, no literal: conserva sentido, metrica y rima (en lo posible) para la melodia original.
# Una por linea de subtitulos.LINEAS, en el mismo orden: (ingles, portugues de Brasil)
TEXTOS = [
    ("I've wandered all across the world just as I pleased,", "Já percorri a terra como eu bem queria,"),
    ("and from Poseidon I have wrested his own domain.", "arrebatei de Poseidon o próprio chão."),
    ("I've grown accustomed to adventures boldly seized", "Me acostumei a me lançar com ousadia"),
    ("through the Amazon, and I have braved", "pelo Amazonas, e encarei"),
    ("the fury of the hurricane.", "a bravura do tufão."),
    ("I have ridden high upon the fury of the storms,", "Já remontei por entre feras tempestades"),
    ("the kind of waves that men can only watch with dread.", "ondas que a gente só contempla em aflição."),
    ("I have defeated ocean monsters of all forms;", "E derrotei todos os monstros destes mares;"),
    ("the krakens and the squid in swarms", "os krakens e calamares"),
    ("have met my cannon's fire and fled.", "enfrentaram meu canhão."),
    ("And, so full of daring,", "E, envalentonado,"),
    ("I paid it no mind.", "não dei atenção."),
    ("I sailed where it's forbidden,", "Entrei num mar proibido"),
    ("then I heard you…", "e te ouvi…"),
    ("Siren, your siren song,", "Canto de sereia,"),
    ("since I first heard your voice", "desde que ouvi tua voz"),
    ("you have got me hypnotized,", "fiquei hipnotizado,"),
    ("so mesmerized.", "fascinado."),
    ("Siren, your siren song,", "Canto de sereia,"),
    ("voice of nightingale,", "voz de rouxinol,"),
    ("I'm captured, I'll abide", "fiquei capturado"),
    ("here by your side.", "ao teu lado."),
    ("From north to south I have seen a thousand wondrous things,", "De norte a sul eu contemplei coisas tão belas,"),
    ("and all the winds have driven my galleon from the start.", "e todos os ventos levaram meu galeão."),
    ("I had forgotten that the smallest and the simplest things", "Tinha esquecido que umas coisas tão singelas"),
    ("can break to splinters with their stings", "estilhaçam, só elas,"),
    ("even the most hardened heart.", "o mais duro coração."),
    ("And I thought that nothing", "E pensei que nada"),
    ("could shake me at all.", "ia me abalar."),
    ("I gazed on calm waters,", "Olhei o mar em calma"),
    ("then I heard you…", "e te ouvi…"),
    ("Siren, your siren song,", "Canto de sereia,"),
    ("since I first heard your voice", "desde que ouvi tua voz"),
    ("you have got me hypnotized,", "fiquei hipnotizado,"),
    ("so mesmerized.", "fascinado."),
    ("Siren, your siren song,", "Canto de sereia,"),
    ("your voice caught me fast,", "tua voz me prendeu,"),
    ("and I cannot wander", "não posso afastar-me"),
    ("far from your side.", "do teu lado."),
    ("Siren, your siren song,", "Canto de sereia,"),
    ("since I first heard your voice", "desde que ouvi tua voz"),
    ("you have got me hypnotized,", "fiquei hipnotizado,"),
    ("so mesmerized.", "fascinado."),
    ("Siren, your siren song,", "Canto de sereia,"),
    ("voice of inspiration,", "voz de inspiração,"),
    ("never will I wander", "não vou afastar-me"),
    ("far from your side.", "do teu lado."),
    ("You are my peace,", "És minha paz,"),
    ("you are my peace,", "és minha paz,"),
    ("you are my peace.", "és minha paz."),
    ("You are my home,", "És o meu lar,"),
    ("you are my sea,", "és o meu mar,"),
    ("my voyage far,", "meu navegar,"),
    ("my guiding polar star.", "minha estrela polar."),
]


def main():
    assert len(TEXTOS) == len(subtitulos.LINEAS), (len(TEXTOS), len(subtitulos.LINEAS))
    idiomas = {
        "es": [t for _, _, t in subtitulos.LINEAS],
        "en": [en for en, _ in TEXTOS],
        "pt-BR": [pt for _, pt in TEXTOS],
    }
    for codigo, textos in idiomas.items():
        bloques = [f"{i}\n{subtitulos.reloj(a)} --> {subtitulos.reloj(b)}\n{t}\n"
                   for i, ((a, b, _), t) in enumerate(zip(subtitulos.LINEAS, textos), 1)]
        salida = subtitulos.AQUI / f"canto_de_sirena.{codigo}.srt"
        salida.write_text("\n".join(bloques), encoding="utf-8")
        print(len(bloques), "subtitulos ->", salida.name)


if __name__ == "__main__":
    main()
