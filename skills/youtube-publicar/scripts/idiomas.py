"""Version en varios idiomas de un video: subtitulos, ficha (titulo, descripcion, letra, hashtags) y etiquetas.

Estructura por video, en youtube/<slug>/idiomas/:
  letra.srt        tiempos canonicos en español (salen del montaje; ver ficha.json "fuente_tiempos")
  letra.en.txt     una linea por subtitulo, version cantable
  letra.pt-BR.txt  idem
  ficha.json       id de YouTube, titulos, textos antes y despues de la letra, estrofas, etiquetas y miniaturas
  subtitulos/      GENERADO: <slug>.{es-419,en,pt-BR}.srt   (lo que se sube a Studio)
  studio/          GENERADO (fuera de git): <idioma>.titulo.txt, <idioma>.descripcion.txt, etiquetas.txt

Uso:
  python idiomas.py tiempos <slug> <archivo.fcpxml|archivo.srt>   crea letra.srt desde el montaje
  <python con stable_whisper> idiomas.py alinear <slug> <audio>    sin montaje: letra.es.txt -> letra.alineada.srt
  python idiomas.py generar <slug>                                 valida y escribe subtitulos/ y studio/
  python idiomas.py miniaturas <slug>                              segun idiomas/miniaturas.json -> miniaturas_idiomas/
  python idiomas.py estado                                         que tiene cada video
"""
import json
import re
import sys
import xml.etree.ElementTree as ET
from fractions import Fraction
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3] / "youtube"
IDIOMAS = ("es-419", "en", "pt-BR")


def reloj(t):
    ms = round(t * 1000)
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def segundos(marca):
    h, m, s = marca.strip().replace(",", ".").split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


def lee_srt(ruta):
    cuerpo = Path(ruta).read_text(encoding="utf-8-sig").replace("\r\n", "\n").strip()
    cues = []
    for bloque in re.split(r"\n\s*\n", cuerpo):
        lineas = bloque.split("\n")
        i = next(n for n, linea in enumerate(lineas) if "-->" in linea)
        a, b = lineas[i].split("-->")
        cues.append((segundos(a), segundos(b), " ".join(lineas[i + 1:]).strip()))
    return cues


def lee_fcpxml(ruta):
    """Titulos de un FCPXML con su tiempo absoluto: offset del clip padre + (offset del titulo - start del padre)."""
    def t(v):
        return float(Fraction(v.rstrip("s"))) if v else 0.0

    cues = []

    def recorre(nodo, base, inicio):
        for hijo in nodo:
            if hijo.get("offset") is None:
                recorre(hijo, base, inicio)
                continue
            absoluto = base + t(hijo.get("offset")) - inicio
            if hijo.tag == "title":
                texto = hijo.get("name") or "".join(hijo.itertext()).strip()
                cues.append((absoluto, absoluto + t(hijo.get("duration")), texto.strip()))
            recorre(hijo, absoluto, t(hijo.get("start")))

    espina = ET.parse(ruta).getroot().find(".//spine")
    recorre(espina, 0.0, 0.0)
    return sorted(cues)


def escribe_srt(ruta, cues):
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_text("\n".join(f"{i}\n{reloj(a)} --> {reloj(b)}\n{x}\n" for i, (a, b, x) in enumerate(cues, 1)),
                    encoding="utf-8")


def alinear(slug, audio):
    """Alinea letra.es.txt (una linea por subtitulo) con el audio. Requiere el python con stable_whisper."""
    import stable_whisper

    base = RAIZ / slug / "idiomas"
    lineas = [x.strip() for x in (base / "letra.es.txt").read_text(encoding="utf-8").splitlines() if x.strip()]
    modelo = stable_whisper.load_model("medium", device="cpu")
    r = modelo.align(audio, chr(10).join(lineas), language="es", original_split=True)
    cues = [(s.start, s.end, s.text.strip()) for s in r.segments]
    escribe_srt(base / "letra.alineada.srt", cues)
    dudosos = [(reloj(a), x) for a, b, x in cues if b - a < 0.7 or b - a > 12]
    print(slug, len(cues), "de", len(lineas), "lineas; a revisar:", len(dudosos))
    for d in dudosos:
        print("  ", *d)


def revisa(cues):
    for (a, b, x), siguiente in zip(cues, cues[1:] + [(1e9, 1e9, "")]):
        assert a < b, f"duracion nula en {x!r} ({a})"
        assert b <= siguiente[0] + 0.011, f"traslape: {x!r} termina {b:.2f} y la siguiente empieza {siguiente[0]:.2f}"


def tiempos(slug, origen):
    cues = lee_fcpxml(origen) if origen.lower().endswith("xml") else lee_srt(origen)
    revisa(cues)
    escribe_srt(RAIZ / slug / "idiomas" / "letra.srt", cues)
    print(len(cues), "subtitulos;", reloj(cues[0][0]), "->", reloj(cues[-1][1]))


def generar(slug):
    base = RAIZ / slug / "idiomas"
    ficha = json.loads((base / "ficha.json").read_text(encoding="utf-8"))
    cues = lee_srt(base / "letra.srt")
    revisa(cues)
    letras = {"es-419": [x for _, _, x in cues]}
    for idioma in IDIOMAS[1:]:
        lineas = (base / f"letra.{idioma}.txt").read_text(encoding="utf-8").strip("\n").split("\n")
        assert len(lineas) == len(cues), f"{idioma}: {len(lineas)} lineas para {len(cues)} subtitulos"
        letras[idioma] = [x.strip() for x in lineas]
    for idioma, lineas in letras.items():
        escribe_srt(base / "subtitulos" / f"{slug}.{idioma}.srt", [(a, b, x) for (a, b, _), x in zip(cues, lineas)])

    def estrofa(lineas, a, b):
        limpias = [lineas[n - 1].rstrip(",;.") for n in range(a, b + 1)]
        return "\n".join(x[:1].upper() + x[1:] for x in limpias)

    salida = base / "studio"
    salida.mkdir(exist_ok=True)
    for idioma, datos in ficha.get("textos", {}).items():
        letra = "\n\n".join(estrofa(letras[idioma], a, b) for a, b in ficha["estrofas"])
        descripcion = f"{datos['antes']}\n{letra}\n\n{datos['despues']}"
        assert len(datos["titulo"]) <= 100, f"{idioma}: titulo de {len(datos['titulo'])}"
        assert len(descripcion) <= 5000 and not set("<>") & set(descripcion), f"{idioma}: descripcion no valida"
        assert len(re.findall(r"#\w+", descripcion)) <= 15, f"{idioma}: mas de 15 hashtags"
        (salida / f"{idioma}.titulo.txt").write_text(datos["titulo"], encoding="utf-8")
        (salida / f"{idioma}.descripcion.txt").write_text(descripcion, encoding="utf-8")
        print(idioma, "titulo", len(datos["titulo"]), "descripcion", len(descripcion))
    etiquetas = ficha.get("etiquetas", [])
    total = sum(len(x) + (2 if " " in x else 0) for x in etiquetas) + max(len(etiquetas) - 1, 0)
    assert total <= 500, f"etiquetas: {total} caracteres"
    (salida / "etiquetas.txt").write_text(",".join(etiquetas) + ",", encoding="utf-8")
    print(len(cues), "subtitulos x", len(letras), "idiomas;", len(etiquetas), "etiquetas,", total, "caracteres")


def miniaturas(slug):
    """Genera las miniaturas con la receta de idiomas/miniaturas.json (pesadas: nacen en P:)."""
    import subprocess

    from PIL import Image
    sys.path.insert(0, str(RAIZ.parent / "skills" / "youtube-animado" / "scripts"))
    import repositorio

    video = RAIZ / slug
    destino = video / "miniaturas_idiomas"
    if not destino.exists():
        video.mkdir(exist_ok=True)
        repositorio.crear(video, ("miniaturas_idiomas",))
    receta = json.loads((video / "idiomas" / "miniaturas.json").read_text(encoding="utf-8"))
    for idioma, args in receta.items():
        carpeta = destino / idioma
        carpeta.mkdir(exist_ok=True)
        salida = carpeta / "miniatura.png"
        argv = [a.replace("{carpeta}", str(carpeta)).replace("{salida}", str(salida)) for a in args]
        subprocess.run([sys.executable, *argv], cwd=RAIZ, check=True, stdout=subprocess.DEVNULL)
        hecha = carpeta / "miniatura_1280x720.png" if "{carpeta}" in args else salida
        Image.open(hecha).convert("RGB").save(destino / f"{slug}.{idioma}.jpg", quality=93, subsampling=0)
    print(slug, "miniaturas:", ", ".join(receta))


def estado():
    for carpeta in sorted(p for p in RAIZ.iterdir() if (p / "idiomas").is_dir()):
        base = carpeta / "idiomas"
        tiene = [n for n in ("letra.srt", "letra.en.txt", "letra.pt-BR.txt", "ficha.json") if (base / n).exists()]
        print(f"{carpeta.name:32} {', '.join(tiene)}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    orden = {"miniaturas": miniaturas, "tiempos": tiempos, "alinear": alinear, "generar": generar, "estado": estado}
    if len(sys.argv) < 2 or sys.argv[1] not in orden:
        sys.exit(__doc__)
    orden[sys.argv[1]](*sys.argv[2:])
