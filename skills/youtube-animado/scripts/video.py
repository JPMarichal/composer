"""Un solo mando para los videos animados: crea la carpeta, ejecuta cada etapa y muestra su checklist.

  python video.py nuevo <cancion> "<Titulo>" "<audio>"
  python video.py estado [<cancion>]
  python video.py check <cancion> <etapa>
  python video.py ok <cancion> <etapa> <id,id,...> [--autor "palabras del autor"]
  python video.py transcribir|alinear|descargar|elegir|firmas|revisar|planos|portada|montar|previa|respaldar <cancion>
  python video.py clips <cancion> <paquete.zip>

Las listas viven en ../checklists.json; lo marcado de cada video, en youtube/<cancion>/checklist.json.
Los puntos automaticos se comprueban cada vez; los manuales se marcan con `ok`. Los que requieren al autor
exigen citar su respuesta. Referencia: ../SKILL.md
"""
import argparse
import datetime
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))

import repositorio  # noqa: E402
import tomas  # noqa: E402
from montar import duracion, leer_srt  # noqa: E402
from respaldar import DESTINO, es_fuente, huella  # noqa: E402

REPO = AQUI.parents[2]
YOUTUBE = REPO / "youtube"
LISTAS = json.loads((AQUI.parent / "checklists.json").read_text(encoding="utf-8"))
PY_AUDIO = Path(r"D:\myapps\audio-venv\Scripts\python.exe")
HUECO = "[Confirmar"  # marca de dato pendiente en las plantillas

PUBLICACION = """# «{titulo}» — ficha de publicación

**Estado:** en producción. Nada se sube ni se programa sin un sí del autor.

## Sentido (contado por el autor)

[Confirmar: sentido de la canción]

## Origen (contado por el autor)

[Confirmar: cuándo y cómo nació]

## Título

`{titulo} – JPMarichal (Video oficial)`

## Descripción

```
[Confirmar: hook, tesis, simbolismo, «Si alguna vez has…», cierre (máx. 2 párrafos)]

CAPÍTULOS
0:00 Inicio

LETRA
[Confirmar: letra completa]

CRÉDITOS
Letra: Juan Pablo Marichal
[Confirmar: tonada, voz y arreglo]
Video: imágenes y animación generadas con herramientas de IA y edición digital

Este video usa contenido generado o alterado con IA.
```

## Comentario fijado

[Confirmar: comentario]

## Estreno

[Confirmar: fecha y hora aprobadas]
"""

REGLAS = """# «{titulo}» — reglas visuales

- Metáfora que no puede romperse: [Confirmar]
- Decoro y personajes: [Confirmar]
- No debe aparecer: [Confirmar]
- Luz y hora por fase: [Confirmar]
- Agregado por el guion (no está en la letra): [Confirmar]
"""


def carpeta(slug):
    raiz = YOUTUBE / slug
    if Path(slug).name != slug or not raiz.is_dir():
        raise SystemExit(f"no existe youtube/{slug}")
    return raiz


def datos(raiz):
    """nombre, titulo, audio, fin... de proyecto.json o, antes de montar, de guion/montaje.json."""
    for ruta in (raiz / "proyecto.json", raiz / "guion" / "montaje.json"):
        if ruta.is_file():
            return json.loads(ruta.read_text(encoding="utf-8"))
    raise SystemExit("falta guion/montaje.json")


def ruta_de(raiz, texto):
    p = Path(texto)
    return p if p.is_absolute() else raiz / p


# ─── comprobaciones automaticas: devuelven (correcto, detalle) ───

def c_audio(r):
    a = datos(r).get("audio", "")
    return bool(a) and ruta_de(r, a).is_file(), a or "sin audio"


def c_letra_txt(r):
    p = r / "letra" / "letra.txt"
    return p.is_file() and p.stat().st_size > 0, ""


def c_sentido(r):
    p = r / "PUBLICACION.md"
    if not p.is_file():
        return False, "no hay PUBLICACION.md"
    t = p.read_text(encoding="utf-8")
    return "## Sentido" in t and "[Confirmar: sentido" not in t, ""


def c_transcripcion(r):
    return (r / "letra" / "transcripcion.json").is_file(), "just video-transcribir"


def c_reglas(r):
    p = r / "guion" / "reglas.md"
    if not p.is_file():
        return False, "no hay guion/reglas.md"
    return HUECO not in p.read_text(encoding="utf-8"), "quedan huecos"


def c_pruebas(r):
    n = len([p for p in (r / "pruebas").glob("*") if p.suffix.lower() in (".jpg", ".png")])
    return n >= 3, f"{n} imágenes"


def c_imagenes(r):
    if (r / "guion" / "montaje.json").is_file():
        faltan = [t for t in tomas.ids_de(r) if not (r / "media" / f"t{t}.jpg").is_file()]
        return bool(tomas.ids_de(r)) and not faltan, f"faltan {faltan}" if faltan else "sin tomas en montaje.json"
    return c_fuentes(r)


def c_sin_repetidas(r):
    vistas, repes = {}, []
    for p in sorted((r / "media").glob("t*.jpg")):
        h = hashlib.sha1(p.read_bytes()).hexdigest()
        if h in vistas:
            repes.append(f"{vistas[h]}={p.name}")
        vistas[h] = p.name
    return not repes, ", ".join(repes)


def c_clips(r):
    if (r / "guion" / "montaje.json").is_file():
        faltan = [t["id"] for t in tomas.montaje_de(r)["tomas"]
                  if "zoom" not in t and not (r / "media" / f"t{t['id']}.mp4").is_file()]
        return not faltan, f"faltan {faltan}"
    return c_fuentes(r)


def c_proyecto(r):
    p = r / "proyecto.json"
    if not p.is_file():
        return False, "just video-planos"
    if not (r / "guion" / "montaje.json").is_file():
        return True, "hecho sin guion/montaje.json"
    return json.loads(p.read_text(encoding="utf-8")) == tomas.proyecto_de(r), "desactualizado: just video-planos"


def c_fuentes(r):
    p = r / "proyecto.json"
    if not p.is_file():
        return False, "no hay proyecto.json"
    faltan = [x["fuente"] for x in json.loads(p.read_text(encoding="utf-8"))["planos"]
              if not (r / x["fuente"]).is_file()]
    return not faltan, f"faltan {faltan}"


def c_srt(r):
    d = datos(r)
    p = r / d.get("letra", f"letra/{d.get('nombre')}.es.srt")
    if not p.is_file():
        return False, f"no está {p.name}"
    lineas = leer_srt(p)
    return bool(lineas) and lineas[-1][1] <= d["fin"], f"{len(lineas)} líneas"


def c_plano_portada(r):
    p = datos(r).get("planos", [])
    return len(p) > 1 and bool(p[0].get("fijo")) and p[1]["t"] >= 3, ""


def c_plano_tarjeta(r):
    d = datos(r)
    if not d.get("planos"):
        return False, "no hay planos"
    ultimo = d["planos"][-1]
    largo = d["fin"] - ultimo["t"]
    return "tarjeta" in ultimo["fuente"] and 5 <= largo <= 20, f"{largo:.1f} s"


def final_de(r):
    d = datos(r)
    for p in (r / d.get("salida", "entrega") / f"{d['nombre']}_final.mp4", r / f"{d['nombre']}_final.mp4"):
        if p.is_file():
            return p
    return None


def c_video(r):
    v = final_de(r)
    if not v:
        return False, "no hay video final"
    s = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                        "-of", "csv=p=0", str(v)], check=True, capture_output=True, text=True).stdout.strip()
    largo, fin = duracion(v), datos(r)["fin"]
    return s == "1920,1080" and abs(largo - fin) < 0.5, f"{s}, {largo:.2f} s (previsto {fin})"


def c_decodifica(r):
    v = final_de(r)
    if not v:
        return False, "no hay video final"
    # se guarda el resultado por tamano y fecha: decodificar tarda
    marca = f"{v.stat().st_size}:{int(v.stat().st_mtime)}"
    cache = r / "_trabajo" / "decodificado.txt"
    if cache.is_file() and cache.read_text() == marca:
        return True, ""
    e = subprocess.run(["ffmpeg", "-v", "error", "-i", str(v), "-f", "null", "-"], capture_output=True, text=True)
    if e.returncode or e.stderr.strip():
        return False, e.stderr.strip()[:200]
    cache.parent.mkdir(exist_ok=True)
    cache.write_text(marca)
    return True, ""


def c_miniatura(r):
    import io

    import numpy as np
    from PIL import Image

    d = datos(r)
    if not d.get("planos"):
        return False, "no hay planos"
    primera = r / d["planos"][0]["fuente"]
    mini = next((p for p in (primera.parent / "miniatura_1280x720.png", r / "portada" / "miniatura_1280x720.png")
                 if p.is_file()), None)
    v = final_de(r)
    if not mini or not v:
        return False, "falta la miniatura o el video"
    if Image.open(mini).size != (1280, 720):
        return False, "no mide 1280×720"
    cuadro = subprocess.run(["ffmpeg", "-v", "error", "-ss", "1", "-i", str(v), "-frames:v", "1", "-f", "image2pipe",
                             "-c:v", "png", "-"], check=True, capture_output=True).stdout
    a, b = (np.asarray(Image.open(x).convert("L").resize((160, 90)), float) for x in (io.BytesIO(cuadro), mini))
    dif = float(np.abs(a - b).mean())
    return dif < 6, f"diferencia {dif:.1f}"


def c_ficha(r):
    p = r / "PUBLICACION.md"
    if not p.is_file():
        return False, "no hay PUBLICACION.md"
    n = p.read_text(encoding="utf-8").count(HUECO)
    return n == 0, f"{n} datos por confirmar"


def c_respaldo(r):
    registro = DESTINO / r.name / "respaldo.json"
    if not registro.is_file():
        return False, "sin respaldo (o P: no montada)"
    guardado = {a["archivo"]: a["sha256"] for a in json.loads(registro.read_text(encoding="utf-8"))["archivos"]}
    viejos = [p.relative_to(r).as_posix() for p in r.rglob("*")
              if p.is_file() and es_fuente(p.relative_to(r)) and p.name != "checklist.json"
              and guardado.get(p.relative_to(r).as_posix()) != huella(p)]
    return not viejos, f"{len(viejos)} sin respaldar: {viejos[:4]}" if viejos else ""


# ─── checklists ───

def marcas_de(r):
    p = r / "checklist.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else {}


def evaluar(r, etapa, rapido=False):
    """[(item, correcto, detalle)] de una etapa. rapido: sin las comprobaciones lentas."""
    marcas = marcas_de(r).get(etapa, {})
    resultado = []
    for item in LISTAS[etapa]["items"]:
        auto = item.get("auto")
        if auto:
            if rapido and auto in ("decodifica", "respaldo", "miniatura"):
                resultado.append((item, None, "no comprobado aquí"))
                continue
            try:
                bien, detalle = globals()[f"c_{auto}"](r)
            except (Exception, SystemExit) as e:  # un dato que falta es un punto pendiente, no un fallo
                bien, detalle = False, str(e)[:160]
        else:
            m = marcas.get(item["id"])
            bien, detalle = bool(m), (m or {}).get("autor", "")
        resultado.append((item, bien, "" if bien else detalle))
    return resultado


def mostrar(r, etapa):
    filas = evaluar(r, etapa)
    print(f"\n== {LISTAS[etapa]['titulo']} — {r.name}")
    for item, bien, detalle in filas:
        tipo = "auto " if item.get("auto") else "AUTOR" if item.get("autor") else "     "
        print(f"  [{'x' if bien else ' '}] {tipo} {item['id']:12s} {item['texto']}"
              + (f"  ({detalle})" if detalle else ""))
    manuales = [i["id"] for i, bien, _ in filas if not bien and not i.get("auto") and not i.get("autor")]
    if manuales:
        print(f"  Marcar tras revisar:  just video-ok {r.name} {etapa} {','.join(manuales)}")
    autor = [i["id"] for i, bien, _ in filas if not bien and i.get("autor")]
    if autor:
        print(f"  Con la respuesta del autor:  just video-autor {r.name} {etapa} {autor[0]} \"sus palabras\"")
    return all(bien for _, bien, _ in filas)


def marcar(r, etapa, ids, autor):
    items = {i["id"]: i for i in LISTAS[etapa]["items"]}
    marcas = marcas_de(r)
    for ident in ids.split(","):
        item = items.get(ident.strip())
        if not item:
            raise SystemExit(f"no existe '{ident}' en {etapa}: {list(items)}")
        if item.get("auto"):
            raise SystemExit(f"'{ident}' se comprueba solo; no se marca a mano")
        if item.get("autor") and not autor:
            raise SystemExit(f"'{ident}' requiere --autor con las palabras del autor")
        if autor and not item.get("autor"):
            raise SystemExit(f"'{ident}' no es un punto del autor")
        marca = {"fecha": datetime.date.today().isoformat()}
        if autor:
            marca["autor"] = autor
        marcas.setdefault(etapa, {})[item["id"]] = marca
    (r / "checklist.json").write_text(json.dumps(marcas, ensure_ascii=False, indent=1), encoding="utf-8")


def avisar_previas(r, etapa):
    for previa in list(LISTAS)[:list(LISTAS).index(etapa)]:
        faltan = [i["id"] for i, bien, _ in evaluar(r, previa, rapido=True) if bien is False]
        if faltan:
            print(f"aviso: etapa '{previa}' incompleta: {', '.join(faltan)}")


def estado(slug=None):
    carpetas = [carpeta(slug)] if slug else sorted(
        p for p in YOUTUBE.iterdir() if (p / "proyecto.json").is_file() or (p / "guion" / "montaje.json").is_file())
    for r in carpetas:
        print(r.name)
        for etapa in LISTAS:
            filas = evaluar(r, etapa, rapido=True)
            hechos = sum(bien is True for _, bien, _ in filas)
            total = sum(bien is not None for _, bien, _ in filas)
            faltan = [i["id"] for i, bien, _ in filas if bien is False]
            print(f"  {etapa:12s} {hechos}/{total}" + (f"  falta: {', '.join(faltan)}" if slug and faltan else ""))


# ─── ordenes ───

def nuevo(slug, titulo, audio):
    assert re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", slug), "nombre en minúsculas, con guiones y sin acentos"
    r = YOUTUBE / slug
    if r.exists():
        raise SystemExit(f"ya existe {r}")
    if not repositorio.DESTINO.is_dir():
        raise SystemExit(f"no esta montada {repositorio.DESTINO}")
    for d in ("guion", "letra"):
        (r / d).mkdir(parents=True)
    repositorio.crear(r, ("media", "portada", "pruebas", "entrega", "_trabajo"))
    nombre = slug.replace("-", "_")
    (r / "guion" / "montaje.json").write_text(json.dumps(
        {"nombre": nombre, "titulo": titulo, "audio": audio, "fin": 0, "tarjeta_desde": 0, "fundido": 0.8,
         "tomas": []}, ensure_ascii=False, indent=1), encoding="utf-8")
    (r / "guion" / "reglas.md").write_text(REGLAS.format(titulo=titulo), encoding="utf-8")
    (r / "PUBLICACION.md").write_text(PUBLICACION.format(titulo=titulo), encoding="utf-8")
    print("creado", r)
    mostrar(r, "inicio")


def python(script, *args, interprete=None):
    subprocess.run([str(interprete or sys.executable), str(script), *map(str, args)], check=True)


def portada(r, base, forzar):
    d = datos(r)
    base = Path(base) if base else r / "portada" / "base.jpg"
    assert base.is_file(), f"falta la imagen base: {base}"
    hechas = [p for n in ("portada_1920x1080.png", "tarjeta_final.png") if (p := r / "portada" / n).is_file()]
    if hechas and not forzar:
        raise SystemExit(f"ya existen {[p.name for p in hechas]}; usar --forzar para rehacerlas")
    python(YOUTUBE / "cover.py", base, d["titulo"], r / "portada")
    python(YOUTUBE / "endcard.py", base, d["titulo"], r / "portada" / "tarjeta_final.png")
    print("Mirar la miniatura en pequeño:", r / "portada" / "miniatura_1280x720.png")


def previa(r):
    v = final_de(r)
    assert v, "no hay video final"
    destino = v.parent / "vista_previa_720p.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(v), "-vf", "scale=1280:720", "-c:v", "libx264",
                    "-crf", "27", "-preset", "medium", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart",
                    str(destino)], check=True)
    print("LISTO", destino)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("orden", choices=["nuevo", "estado", "check", "ok", "transcribir", "alinear", "descargar",
                                      "elegir", "firmas", "clips", "revisar", "planos", "portada", "montar",
                                      "previa", "respaldar"])
    ap.add_argument("resto", nargs="*")
    ap.add_argument("--autor")
    ap.add_argument("--forzar", action="store_true")
    a = ap.parse_args()
    o, resto = a.orden, [x for x in a.resto if x != ""]
    if o == "nuevo":
        return nuevo(*resto)
    if o == "estado":
        return estado(*resto)
    if not resto:
        ap.error("falta el nombre de la carpeta del video")
    r, extra = carpeta(resto[0]), resto[1:]
    if o == "check":
        return 0 if mostrar(r, extra[0]) else 1
    if o == "ok":
        marcar(r, extra[0], extra[1], a.autor)
        mostrar(r, extra[0])
    elif o == "transcribir":
        d = datos(r)
        (r / "letra").mkdir(exist_ok=True)
        python(AQUI / "transcribir.py", ruta_de(r, d["audio"]), r / "letra" / "transcripcion.json",
               interprete=PY_AUDIO)
        mostrar(r, "inicio")
    elif o == "alinear":
        d = datos(r)
        python(REPO / "scripts" / "align-lyrics.py", r / "letra" / "letra.txt", ruta_de(r, d["audio"]),
               r / "letra" / "letra.srt", interprete=PY_AUDIO)
    elif o == "descargar":
        tomas.descargar(r)
    elif o == "elegir":
        tomas.elegir(r, a.forzar)
        mostrar(r, "imagenes")
    elif o == "firmas":
        tomas.firmas(r)
        tomas.revisar_imagenes(r)
        mostrar(r, "imagenes")
    elif o == "clips":
        tomas.ordenar_clips(r, Path(extra[0]))
        tomas.revisar_clips(r)
        mostrar(r, "clips")
    elif o == "revisar":
        tomas.revisar_clips(r)
        mostrar(r, "clips")
    elif o == "planos":
        tomas.planos(r)
        mostrar(r, "montaje")
    elif o == "portada":
        portada(r, extra[0] if extra else None, a.forzar)
    elif o == "montar":
        avisar_previas(r, "entrega")
        if not mostrar_bloqueo(r):
            return 1
        python(AQUI / "montar.py", r / "proyecto.json")
        previa(r)
        mostrar(r, "entrega")
    elif o == "previa":
        previa(r)
    elif o == "respaldar":
        python(AQUI / "respaldar.py", r / "proyecto.json")
        mostrar(r, "publicacion")


def mostrar_bloqueo(r):
    """No se renderiza con fallos automaticos de montaje."""
    malos = [(i["texto"], d) for i, bien, d in evaluar(r, "montaje") if i.get("auto") and not bien]
    for texto, detalle in malos:
        print(f"NO SE MONTA: {texto} ({detalle})")
    return not malos


if __name__ == "__main__":
    sys.exit(main())
