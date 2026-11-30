"""Ficha de YouTube en ingles (EE. UU.) y portugues (Brasil): titulo, descripcion con letra y hashtags, y tags.

Uso:  python ficha_idiomas.py   -> _ficha/{en,pt}.txt (primera linea: titulo) y _ficha/tags.txt
La letra es la misma version cantable de los subtitulos (subtitulos_idiomas.TEXTOS).
Palabras clave elegidas con las sugerencias de busqueda de YouTube para US y BR (2026-11-30).
"""
import subtitulos
from subtitulos_idiomas import TEXTOS

# estrofas como en la descripcion en español (numeros de subtitulo, inclusive)
ESTROFAS = [(1, 5), (6, 10), (11, 14), (15, 18), (19, 22), (23, 27), (28, 31),
            (32, 35), (36, 39), (40, 43), (44, 47), (48, 51), (52, 54)]

TITULOS = {
    "en": "Siren Song (Canto de sirena) – JPMarichal | Spanish Song with English Subtitles",
    "pt": "Canto de Sereia (Canto de sirena) – JPMarichal | Música em Espanhol com Tradução",
}

ANTES = {
    "en": """Siren Song («Canto de sirena») is an original song in Spanish by Juan Pablo Marichal, with a story-driven music video and English subtitles: a love song about a sea captain, a galleon, a kraken and the one voice he could not resist.

This song began at a bus stop: a «bobobom bom bobobom» suddenly came to me, and I recorded it right there, in the middle of the line. From that hummed bass line came the harmony and part of the melody, and I knew I had to sing it myself. It is about the clash between the unbeatable and the subtle thing that disarms it: a captain who has conquered storms and krakens sails, full of bravado, into a forbidden sea, and what defeats him is a voice.

The galleon and the monsters are his pride; she, far away and barely visible on a rock, stands for all women and for the strength of simple things, the ones that «can break to splinters even the most hardened heart». If you ever believed you were invincible and something small and beautiful left you defenseless, this song is for you. In the end there is no defeat to mourn: what captured him turns out to be his peace, his home and his polar star. Tell me in the comments what simple thing disarmed you, and subscribe to the channel.

Turn on the subtitles (CC) to follow the lyrics in English while you listen in Spanish.

CHAPTERS
0:00 Intro
0:16 The Bravado
1:04 Siren Song
1:36 The Simple Things
2:08 Hypnotized
2:40 Interlude
2:57 The Surrender
3:29 My Polar Star
3:51 Outro

LYRICS IN ENGLISH (singable version)""",
    "pt": """Canto de Sereia («Canto de sirena») é uma música original em espanhol de Juan Pablo Marichal, com clipe que conta uma história e legendas em português: uma canção de amor sobre um capitão do mar, um galeão, um kraken e a única voz a que ele não resistiu.

Essa música começou num ponto de ônibus: um «bobobom bom bobobom» me veio de repente e eu gravei ali mesmo, no meio da fila. Desse baixo cantarolado nasceram a harmonia e parte da melodia, e eu soube que precisava cantá-la. Ela fala do choque entre o imbatível e a sutileza que desarma: um capitão que já venceu tempestades e krakens entra, cheio de coragem, num mar proibido, e o que o derrota é uma voz.

O galeão e os monstros são a sua soberba; ela, distante e quase invisível sobre uma rocha, representa todas as mulheres e a força das coisas simples, aquelas que «estilhaçam o mais duro coração». Se você já se achou invencível e algo pequeno e bonito te deixou sem defesas, essa música é pra você. No fim não há derrota para lamentar: o que o prendeu é a sua paz, o seu lar e a sua estrela polar. Conta nos comentários qual coisa simples te desarmou e inscreva-se no canal.

Ative as legendas (CC) para acompanhar a letra em português enquanto ouve em espanhol.

CAPÍTULOS
0:00 Abertura
0:16 A Coragem
1:04 Canto de Sereia
1:36 As Coisas Simples
2:08 Hipnotizado
2:40 Interlúdio
2:57 A Rendição
3:29 Minha Estrela Polar
3:51 Encerramento

LETRA EM PORTUGUÊS (versão cantável)""",
}

DESPUES = {
    "en": """CREDITS
Lyrics, melody and harmony: Juan Pablo Marichal
Voice: Juan Pablo Marichal, digitally enhanced
Arrangement and instruments: produced with AI tools under the author's direction
Video: images and animation generated with AI tools, plus digital editing

This video uses AI-generated or altered content.

#SirenSong #SpanishSong #SpanishMusic #LoveSong #JPMarichal""",
    "pt": """CRÉDITOS
Letra, melodia e harmonia: Juan Pablo Marichal
Voz: Juan Pablo Marichal, com aprimoramento digital
Arranjo e instrumentos: produzidos com ferramentas de IA sob a direção do autor
Vídeo: imagens e animação geradas com ferramentas de IA e edição digital

Este vídeo usa conteúdo gerado ou alterado por IA.

#CantoDeSereia #MusicaEmEspanhol #MusicaRomantica #CancaoDeAmor #JPMarichal""",
}

# tags del video (unicas para todos los idiomas): las 8 de la ficha en español mas ingles y portugues
TAGS = ["canto de sirena", "JPMarichal", "canción en español", "canción de amor", "sirena", "capitán",
        "galeón", "kraken",
        "siren song", "spanish song", "spanish songs with english subtitles", "spanish love song",
        "spanish indie", "mermaid song", "pirate song",
        "canto de sereia", "canto da sereia", "música em espanhol", "música romântica em espanhol",
        "musica em espanhol com tradução", "música de sereia", "música de pirata"]


def letra(columna):
    def frase(n):
        t = TEXTOS[n - 1][columna].rstrip(",;.")
        return t[0].upper() + t[1:]
    return "\n\n".join("\n".join(frase(n) for n in range(a, b + 1)) for a, b in ESTROFAS)


def main():
    salida = subtitulos.AQUI / "_ficha"
    salida.mkdir(exist_ok=True)
    for columna, idioma in enumerate(("en", "pt")):
        titulo = TITULOS[idioma]
        texto = f"{ANTES[idioma]}\n{letra(columna)}\n\n{DESPUES[idioma]}"
        assert len(titulo) <= 100, (idioma, len(titulo))
        assert len(texto) <= 5000 and "<" not in texto and ">" not in texto, (idioma, len(texto))
        (salida / f"{idioma}.txt").write_text(f"{titulo}\n{texto}\n", encoding="utf-8")
        print(idioma, "titulo", len(titulo), "descripcion", len(texto))
    # YouTube cuenta las comas y dos comillas por cada tag con espacios
    total = sum(len(t) + (2 if " " in t else 0) for t in TAGS) + len(TAGS) - 1
    assert total <= 500, total
    (salida / "tags.txt").write_text(",".join(TAGS) + "\n", encoding="utf-8")
    print("tags", len(TAGS), "caracteres", total)


if __name__ == "__main__":
    main()
