"""Herramientas por video: seleccion de imagenes, firmas falsas, clips y planos del montaje.

Cada funcion recibe la carpeta del video (youtube/<cancion>/) y lee sus datos de guion/*.json.
Se usan a traves de video.py (o `just video-...`).
"""
import io
import json
import shutil
import subprocess
import time
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

MUESTRAS = [0, 1.3, 2.6, 3.9, 4.95]  # segundos que se miran de cada clip


def leer(ruta, defecto=None):
    if not ruta.is_file():
        if defecto is not None:
            return defecto
        raise SystemExit(f"falta {ruta}")
    return json.loads(ruta.read_text(encoding="utf-8"))


def montaje_de(raiz):
    return leer(raiz / "guion" / "montaje.json")


def ids_de(raiz):
    return [t["id"] for t in montaje_de(raiz)["tomas"]]


def hoja(imagenes, destino, ancho=384, alto=219, columnas=6):
    """Hoja de contacto de [(etiqueta, imagen)]."""
    filas = -(-len(imagenes) // columnas)
    lienzo = Image.new("RGB", (ancho * columnas, alto * max(filas, 1)), "black")
    d = ImageDraw.Draw(lienzo)
    for k, (etiqueta, im) in enumerate(imagenes):
        x, y = (k % columnas) * ancho, (k // columnas) * alto
        lienzo.paste(im.convert("RGB").resize((ancho, alto), Image.LANCZOS), (x, y))
        d.rectangle([x, y, x + 8 + 7 * len(etiqueta), y + 17], fill="black")
        d.text((x + 4, y + 3), etiqueta, fill="yellow")
    destino.parent.mkdir(parents=True, exist_ok=True)
    lienzo.save(destino, quality=88)
    print("hoja:", destino)


def descargar(raiz):
    """Baja a _trabajo/imagenes/<clave>.jpg lo anotado en guion/imagenes.json ({clave: url https})."""
    destino = raiz / "_trabajo" / "imagenes"
    destino.mkdir(parents=True, exist_ok=True)
    pendientes = leer(raiz / "guion" / "imagenes.json")
    for clave, url in pendientes.items():
        assert Path(clave).name == clave and urllib.parse.urlsplit(url).scheme == "https", (clave, url)
        archivo = destino / f"{clave}.jpg"
        if archivo.exists():
            continue
        pedido = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(pedido, timeout=60) as r:
            datos = r.read()
        Image.open(io.BytesIO(datos)).verify()
        archivo.write_bytes(datos)
    claves = list(pendientes)
    for n in range(0, len(claves), 12):
        hoja([(c, Image.open(destino / f"{c}.jpg")) for c in claves[n:n + 12]],
             raiz / "_trabajo" / f"hoja_{n // 12}.jpg", 480, 274, 3)
    print(len(claves), "imagenes en", destino)


def elegir(raiz, forzar=False):
    """media/t<id>.jpg = version elegida (guion/seleccion.json, {id: clave}; por defecto la clave es el id)."""
    origen, media = raiz / "_trabajo" / "imagenes", raiz / "media"
    version = leer(raiz / "guion" / "seleccion.json", {})
    media.mkdir(exist_ok=True)
    retocadas = set(leer(raiz / "guion" / "firmas.json", {}))
    for toma in ids_de(raiz):
        fuente, destino = origen / f"{version.get(toma, toma)}.jpg", media / f"t{toma}.jpg"
        if not fuente.is_file():
            continue
        if destino.is_file() and destino.read_bytes() != fuente.read_bytes():
            if not forzar:
                if toma not in retocadas:
                    print(f"  se conserva {destino.name} (difiere de {fuente.name}; usar --forzar)")
                continue
        shutil.copyfile(fuente, destino)
    if forzar and retocadas:
        firmas(raiz)
    revisar_imagenes(raiz)


def revisar_imagenes(raiz):
    """Hoja de la seleccion y esquinas a tamano real (firmas inventadas)."""
    rutas = [(t, raiz / "media" / f"t{t}.jpg") for t in ids_de(raiz)]
    presentes = [(t, Image.open(p).convert("RGB")) for t, p in rutas if p.is_file()]
    if not presentes:
        print("no hay imagenes en media/")
        return
    hoja(presentes, raiz / "_trabajo" / "seleccion.jpg")
    recortes = []
    for t, im in presentes:
        W, H = im.size
        par = Image.new("RGB", (672, 130), "white")
        par.paste(im.crop((0, H - 130, 335, H)), (0, 0))
        par.paste(im.crop((W - 336, H - 130, W, H)), (336, 0))
        recortes.append((t, par))
    hoja(recortes, raiz / "_trabajo" / "esquinas.jpg", 672, 130, 4)


def _difundir(im, caja):
    """Zona lisa: se rellena con el color de los bordes y se le devuelve grano."""
    x0, y0, x1, y1 = caja
    zona = np.asarray(im.crop((x0 - 2, y0 - 2, x1 + 2, y1 + 2)), np.float32).copy()
    zona[2:-2, 2:-2] = zona[1:2, 2:-2].mean(axis=1, keepdims=True)
    for _ in range(1500):
        zona[1:-1, 1:-1] = (zona[:-2, 1:-1] + zona[2:, 1:-1] + zona[1:-1, :-2] + zona[1:-1, 2:]) / 4
    zona += np.random.default_rng(3).normal(0, 3.5, zona.shape[:2])[..., None]
    capa = im.copy()
    capa.paste(Image.fromarray(np.clip(zona, 0, 255).astype(np.uint8)), (x0 - 2, y0 - 2))
    return capa


def firmas(raiz):
    """Tapa las cajas de guion/firmas.json: {id: {"caja": [x0,y0,x1,y1], "desde": [dx,dy] | null}}."""
    datos = leer(raiz / "guion" / "firmas.json")
    version = leer(raiz / "guion" / "seleccion.json", {})
    comparar = []
    for toma, d in datos.items():
        caja = tuple(d["caja"])
        # siempre desde el original, para que repetir no acumule retoques
        im = Image.open(raiz / "_trabajo" / "imagenes" / f"{version.get(toma, toma)}.jpg").convert("RGB")
        if d.get("desde"):
            dx, dy = d["desde"]
            capa = im.copy()
            capa.paste(im.crop((caja[0] + dx, caja[1] + dy, caja[2] + dx, caja[3] + dy)), caja[:2])
        else:
            capa = _difundir(im, caja)
        mascara = Image.new("L", im.size, 0)
        ImageDraw.Draw(mascara).rounded_rectangle(caja, 14, fill=255)
        limpia = Image.composite(capa, im, mascara.filter(ImageFilter.GaussianBlur(4)))
        limpia.save(raiz / "media" / f"t{toma}.jpg", quality=95)
        marco = (max(caja[0] - 60, 0), max(caja[1] - 60, 0), caja[2] + 60, min(caja[3] + 60, im.height))
        comparar += [(f"{toma} antes", im.crop(marco)), (f"{toma} despues", limpia.crop(marco))]
    if comparar:
        hoja(comparar, raiz / "_trabajo" / "firmas.jpg", 600, 300, 2)


def _cuadro(clip, t, ancho=None):
    filtro = ["-vf", f"scale={ancho}:-2"] if ancho else []
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", str(clip), "-frames:v", "1", *filtro,
                        "-f", "image2pipe", "-c:v", "png", "-"], check=True, capture_output=True)
    return Image.open(io.BytesIO(r.stdout))


def _huella(im):
    return np.asarray(im.convert("RGB").resize((48, 27), Image.LANCZOS), dtype=float)


def ordenar_clips(raiz, paquete):
    """Extrae el zip de clips en una carpeta nueva y renombra cada uno por su primer cuadro."""
    carpeta = raiz / "_trabajo" / f"clips_{time.strftime('%Y%m%d_%H%M%S')}"
    carpeta.mkdir(parents=True, exist_ok=False)
    imagenes = {t: _huella(Image.open(p)) for t in ids_de(raiz)
                if (p := raiz / "media" / f"t{t}.jpg").is_file()}
    assert len(imagenes) > 1, "primero hacen falta las imagenes elegidas en media/"
    registro = {}
    with zipfile.ZipFile(paquete) as z:
        for n, info in enumerate(i for i in z.infolist() if i.filename.lower().endswith(".mp4")):
            destino = carpeta / f"c{n:02d}.mp4"  # nombre propio: no se usa el del paquete
            with z.open(info) as origen, open(destino, "wb") as salida:
                shutil.copyfileobj(origen, salida)
            h = _huella(_cuadro(destino, 0))
            errores = sorted((float(np.abs(h - v).mean()), t) for t, v in imagenes.items())
            registro[destino.name] = {"toma": errores[0][1], "error": round(errores[0][0], 2),
                                      "segundo": [errores[1][1], round(errores[1][0], 2)]}
    dudosos = {n: d for n, d in registro.items() if d["error"] > 12 or d["error"] > d["segundo"][1] * 0.7}
    por_toma = {}
    for nombre, d in registro.items():
        if nombre not in dudosos:
            por_toma.setdefault(d["toma"], []).append(nombre)
    for toma, nombres in sorted(por_toma.items()):
        for k, nombre in enumerate(nombres):
            destino = raiz / "media" / f"t{toma}.mp4"
            if k or (destino.is_file() and destino.read_bytes() != (carpeta / nombre).read_bytes()):
                destino = raiz / "media" / "descartadas" / f"t{toma}_{carpeta.name}_{nombre}"
                destino.parent.mkdir(exist_ok=True)
                print(f"  repetida o ya existente: {nombre} -> {destino.relative_to(raiz)}")
            shutil.copyfile(carpeta / nombre, destino)
    (raiz / "guion" / "clips.json").write_text(json.dumps(registro, indent=1), encoding="utf-8")
    print(len(registro), "clips;", len(por_toma), "tomas asignadas")
    if dudosos:
        print("DUDOSOS, sin asignar (revisar a mano en", carpeta, "):", dudosos)


def revisar_clips(raiz, filas=7):
    clips = sorted((raiz / "media").glob("t*.mp4"))
    for n in range(0, len(clips), filas):
        cuadros = [(f"{c.stem} {t}s", _cuadro(c, t, 384)) for c in clips[n:n + filas] for t in MUESTRAS]
        hoja(cuadros, raiz / "_trabajo" / f"revision_{n // filas}.jpg", 384, 216, len(MUESTRAS))
    print(len(clips), "clips")


def marca(t):
    ms = round(t * 1000)
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def proyecto_de(raiz):
    """Arma el contenido de proyecto.json desde guion/montaje.json."""
    m = montaje_de(raiz)
    fundido = m.get("fundido", 0.8)
    tomas = m["tomas"]
    assert tomas, "guion/montaje.json no tiene tomas"
    planos = [{"t": 0, "fuente": m.get("portada", "portada/portada_1920x1080.png"), "fijo": True}]
    for k, toma in enumerate(tomas):
        t, ident = toma["t"], toma["id"]
        p = {"t": t, "fuente": f"media/t{ident}.mp4", "fundido": fundido}
        sigue = tomas[k + 1]["t"] if k + 1 < len(tomas) else m["tarjeta_desde"]
        if "zoom" in toma:  # imagen fija con acercamiento o alejamiento
            p.update(fuente=f"media/t{ident}.jpg", zoom=toma["zoom"])
        else:
            desde = toma.get("desde", 0.0)
            util = toma.get("util", 5.0) - desde  # segundos del clip que sirven
            if desde:
                p["desde"] = desde
            if sigue - t + fundido > util:  # camara lenta con cuadros intermedios
                p["estirar"] = util
                p["suave"] = True
        planos.append(p)
    planos.append({"t": m["tarjeta_desde"], "fuente": m.get("tarjeta", "portada/tarjeta_final.png"), "fijo": True,
                   "fundido": 1.5})
    return {"nombre": m["nombre"], "titulo": m["titulo"], "audio": m["audio"], "fps": 24, "fin": m["fin"],
            "transiciones": "pares", "fundido_salida": 1.5, "letra": f"letra/{m['nombre']}.es.srt",
            "salida": "entrega", "trabajo": "_trabajo", "planos": planos}


def planos(raiz):
    proyecto = proyecto_de(raiz)
    (raiz / "proyecto.json").write_text(json.dumps(proyecto, ensure_ascii=False, indent=1), encoding="utf-8")
    p = proyecto["planos"]
    print(len(p), "planos;", sum(bool(x.get("suave")) for x in p), "en camara lenta")
