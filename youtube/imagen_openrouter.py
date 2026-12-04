"""Edita una imagen de referencia con un modelo de OpenRouter.

Uso: python imagen_openrouter.py <modelo> <referencia.jpg[,otra.jpg]> "<prompt>" <salida sin extensión> [1K|2K]
Lee OPENROUTER_API_KEY del .env de la raíz del proyecto; nunca la imprime.
"""
import base64
import json
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path


def clave():
    env = Path(__file__).resolve().parent.parent / ".env"
    for linea in env.read_text(encoding="utf-8-sig").splitlines():
        if linea.startswith("OPENROUTER_API_KEY="):
            return linea.split("=", 1)[1].strip().strip('"')
    sys.exit("Falta OPENROUTER_API_KEY en .env")


def main():
    modelo, referencia, prompt, salida = sys.argv[1:5]
    resolucion = sys.argv[5] if len(sys.argv) > 5 else None
    refs = []
    for ruta in referencia.split(","):
        tipo = {".webp": "webp", ".png": "png"}.get(Path(ruta).suffix.lower(), "jpeg")
        datos = base64.b64encode(Path(ruta).read_bytes()).decode()
        refs.append({"type": "image_url", "image_url": {"url": f"data:image/{tipo};base64,{datos}"}})
    cuerpo = {
        "model": modelo,
        "prompt": prompt,
        "aspect_ratio": "16:9",
        "input_references": refs,
    }
    if resolucion:
        cuerpo["resolution"] = resolucion
    pedido = urllib.request.Request(
        "https://openrouter.ai/api/v1/images",
        data=json.dumps(cuerpo).encode(),
        headers={"Authorization": "Bearer " + clave(), "Content-Type": "application/json"},
    )
    inicio = time.time()
    try:
        with urllib.request.urlopen(pedido, timeout=240) as r:
            res = json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"HTTP {e.code}: {e.read().decode(errors='replace')[:600]}")
    try:
        imagen = base64.b64decode(res["data"][0]["b64_json"])
    except (KeyError, IndexError, TypeError):
        sys.exit("Sin imagen: " + json.dumps(res)[:600])
    ext = ".png" if imagen[:4] == b"\x89PNG" else ".webp" if imagen[8:12] == b"WEBP" else ".jpg"
    destino = Path(salida + ext)
    destino.write_bytes(imagen)
    print(f"{destino.name} | {time.time() - inicio:.0f} s | costo USD {res.get('usage', {}).get('cost')}")


if __name__ == "__main__":
    main()
