"""Textos del canal y de la playlist publica «Mis canciones» en español (México), inglés (EE. UU.) y portugués (Brasil).

Uso:  python textos_canal.py [carpeta]   -> comprueba los límites y, si se indica carpeta, escribe un .txt por texto.
Palabras clave elegidas con las sugerencias de búsqueda de YouTube para MX, US y BR (2026-11-30).
El nombre del canal no se traduce. No se nombran herramientas.
"""
import sys
from pathlib import Path

CANAL = {
    "es": """Canciones en español originales: pop, indie folk y baladas con letra, canciones que cuentan historias para sentirte acompañado.

Soy JPMarichal. Escribo cada letra y compongo la melodía. Aquí hay canciones de amor y de espera, de nostalgia y de esperanza, canciones para reflexionar sobre la familia, sobre lo que guardamos en un cajón, sobre las mujeres que se creen pequeñas y los ríos que se secan y vuelven a llenarse. A veces con humor, siempre con historias que quizá también sean las tuyas.

Escucha «Canto de sirena», «Mentira que te mentí», «Yo siento amor infinito por ti», «Trae contigo la lluvia», «Mi dulce Marie» y «Pequeña era».

Generalmente grabo con mi propia voz y después la mejoro o la cambio con software. Produzco con DAWs, programas especializados y herramientas de inteligencia artificial.

Suscríbete para escuchar las canciones nuevas. Si una te hizo pensar en algo o en alguien, cuéntamelo en los comentarios.""",
    "en": """Original songs in Spanish: pop, indie folk and ballads, story songs with meaningful lyrics, to keep you company.

I am JPMarichal. I write every lyric and compose the melody. Here you will find Spanish love songs, songs about waiting, nostalgia and hope, about family, about what we keep in a drawer, about women who believe they are small, and rivers that run dry and fill up again. Sometimes with humor, always with stories that may be yours too.

Listen to «Canto de sirena» (Siren Song), «Mentira que te mentí», «Yo siento amor infinito por ti», «Trae contigo la lluvia», «Mi dulce Marie» and «Pequeña era».

I usually record with my own voice and then enhance or change it with software. I produce with DAWs, specialized programs and artificial intelligence tools.

Subscribe to hear the new songs. If one made you think of something or someone, tell me in the comments.""",
    "pt": """Músicas originais em espanhol: pop, indie folk e baladas, canções que contam histórias, com letras para te fazer companhia.

Sou JPMarichal. Escrevo cada letra e componho a melodia. Aqui há músicas românticas em espanhol, canções sobre espera, saudade e esperança, sobre a família, sobre o que guardamos numa gaveta, sobre mulheres que se acham pequenas e rios que secam e voltam a encher. Às vezes com humor, sempre com histórias que talvez também sejam suas.

Ouça «Canto de sirena» (Canto de Sereia), «Mentira que te mentí», «Yo siento amor infinito por ti», «Trae contigo la lluvia», «Mi dulce Marie» e «Pequeña era».

Em geral gravo com a minha própria voz e depois a aprimoro ou modifico com software. Produzo com DAWs, programas especializados e ferramentas de inteligência artificial.

Inscreva-se para ouvir as músicas novas. Se alguma te fez pensar em algo ou em alguém, conte nos comentários.""",
}

PLAYLIST_TITULO = {
    "es": "Canciones en español originales de JPMarichal | Pop, indie folk y baladas con historia",
    "en": "Original Songs in Spanish by JPMarichal | Spanish Pop, Indie Folk and Ballads",
    "pt": "Músicas Originais em Espanhol de JPMarichal | Pop, Indie Folk e Baladas",
}

PLAYLIST = {
    "es": """Todas mis canciones originales en español, en video oficial: pop, indie folk, folk narrativo y baladas con letra. Canciones de amor, de espera y de esperanza que cuentan historias.

• Canto de sirena: un capitán que ha vencido tempestades y krakens cae ante una voz.
• Mentira que te mentí: ella dice «mentiroso» y él la convence; un coqueteo alegre y percusivo.
• Yo siento amor infinito por ti: la persona amada se reconoce en todo lo bello de la naturaleza.
• Trae contigo la lluvia: un río seco rumbo a Chilpancingo y la espera de quien lo hace reverdecer.
• Mi dulce Marie: un preso espera la decisión de un juez y solo piensa en ella.
• Pequeña era: homenaje a las mujeres que alguna vez se han sentido pequeñas.

Escribo cada letra y compongo la melodía. Dale play a toda la lista, guárdala y suscríbete para escuchar las canciones nuevas. Cuéntame en los comentarios cuál sientes tuya.

#CancionesEnEspañol #PopEnEspañol #IndieEnEspañol #JPMarichal""",
    "en": """All my original songs in Spanish, as official music videos: Spanish pop, indie folk, narrative folk and ballads. Love songs about waiting and hope that tell stories.

• Canto de sirena (Siren Song): a captain who has beaten storms and krakens falls to a voice.
• Mentira que te mentí: she says «liar» and he wins her over; a cheerful, percussive flirtation.
• Yo siento amor infinito por ti: the loved one is recognized in everything beautiful in nature.
• Trae contigo la lluvia: a dry river on the road to Chilpancingo, and waiting for the one who makes it green again.
• Mi dulce Marie: a prisoner awaits a judge's decision and thinks only of her.
• Pequeña era: a tribute to every woman who has ever felt small.

I write every lyric and compose the melody. Play the whole list, save it and subscribe to hear the new songs. Tell me in the comments which one feels like yours.

#SpanishMusic #SpanishSongs #SpanishIndie #JPMarichal""",
    "pt": """Todas as minhas músicas originais em espanhol, em clipe oficial: pop, indie folk, folk narrativo e baladas. Músicas de amor, espera e esperança que contam histórias.

• Canto de sirena (Canto de Sereia): um capitão que venceu tempestades e krakens se rende a uma voz.
• Mentira que te mentí: ela diz «mentiroso» e ele a convence; uma paquera alegre e percussiva.
• Yo siento amor infinito por ti: a pessoa amada é reconhecida em tudo o que há de belo na natureza.
• Trae contigo la lluvia: um rio seco no caminho de Chilpancingo e a espera de quem o faz reverdecer.
• Mi dulce Marie: um preso espera a decisão de um juiz e só pensa nela.
• Pequeña era: homenagem às mulheres que já se sentiram pequenas.

Escrevo cada letra e componho a melodia. Dê play na lista inteira, salve e inscreva-se para ouvir as músicas novas. Conte nos comentários qual delas parece sua.

#MusicaEmEspanhol #MusicaLatina #IndieFolk #JPMarichal""",
}

# palabras clave del canal (una sola lista, 500 caracteres)
CLAVES = ["Música", "Música pop", "Música latina", "Música con mensaje", "Canciones con sentido", "Pop latino",
          "Pop en español", "canciones en español", "canciones originales", "indie en español",
          "indie folk en español", "baladas en español", "canciones de amor", "canciones que cuentan historias",
          "canciones para reflexionar", "JPMarichal", "spanish songs", "spanish indie", "spanish love songs",
          "música em espanhol",
          "canciones nuevas en español", "songs in spanish with lyrics", "músicas em espanhol", "música autoral"]


def main():
    total = sum(len(c) + (2 if " " in c else 0) for c in CLAVES) + len(CLAVES) - 1
    assert total <= 500, ("claves", total)
    print("claves", len(CLAVES), total)
    textos = {}
    for idioma in ("es", "en", "pt"):
        for nombre, valor, limite in (("canal", CANAL[idioma], 1000), ("playlist_titulo", PLAYLIST_TITULO[idioma], 150),
                                      ("playlist", PLAYLIST[idioma], 5000)):
            assert len(valor) <= limite and "<" not in valor and ">" not in valor, (idioma, nombre, len(valor))
            print(idioma, nombre, len(valor), "/", limite)
            textos[f"{nombre}_{idioma}"] = valor
    textos["claves"] = ",".join(CLAVES)
    if len(sys.argv) > 1:
        destino = Path(sys.argv[1]); destino.mkdir(parents=True, exist_ok=True)
        for nombre, valor in textos.items():
            (destino / f"{nombre}.txt").write_text(valor, encoding="utf-8")


if __name__ == "__main__":
    main()
