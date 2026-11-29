"""Empareja cada imagen importada en la herramienta de video con su toma, comparando miniaturas. -> biblioteca.json"""
import io
import json
import urllib.request
from pathlib import Path

import numpy as np
from PIL import Image

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
BASE = "https://cdn-ny-b.videoexpress.ai/thumbnail/"

IMPORTADAS = """
50752813:1795870034_6b0acd523ef59 50752812:1795870032_6b0acd50bb770 50752811:1795870031_6b0acd4f3243d
50752806:1795870029_6b0acd4dbc310 50752805:1795870028_6b0acd4c582a8 50752802:1795870027_6b0acd4b26749
50752798:1795870026_6b0acd4a0eea1 50752795:1795870025_6b0acd491ae8b 50752794:1795870023_6b0acd47e62bc
50752791:1795870022_6b0acd46b6cff 50752788:1795870021_6b0acd4581ab2 50752785:1795870020_6b0acd44425d6
50752782:1795870018_6b0acd42aa3f6 50752778:1795870017_6b0acd41800ca 50752776:1795870015_6b0acd3f76f00
50752773:1795870014_6b0acd3e42e2f 50752770:1795870012_6b0acd3ccb047 50752769:1795870011_6b0acd3b98c08
50752767:1795870010_6b0acd3a53f79 50752761:1795870007_6b0acd37a033b 50752759:1795870006_6b0acd3633a8f
50752757:1795870004_6b0acd34ea29b 50752753:1795870003_6b0acd33aedba 50752751:1795870002_6b0acd3285dbf
50752750:1795870001_6b0acd3147492 50752748:1795869999_6b0acd2fe9f24 50752744:1795869996_6b0acd2cad282
50752735:1795869995_6b0acd2b7b1f4 50752731:1795869994_6b0acd2a3bde7 50752728:1795869992_6b0acd28ef311
50752726:1795869991_6b0acd27953b1 50752724:1795869989_6b0acd25ce4b7 50752721:1795869988_6b0acd2486c17
50752718:1795869987_6b0acd236849d 50752713:1795869986_6b0acd220b907 50752709:1795869984_6b0acd204a7c2
50752704:1795869983_6b0acd1f24ece 50752702:1795869981_6b0acd1daa784 50752696:1795869980_6b0acd1c82aef
50752694:1795869978_6b0acd1aef284
"""


def huella(im):
    return np.asarray(im.convert("RGB").resize((48, 27), Image.LANCZOS), dtype=float)


def main():
    locales = {p.stem[1:]: huella(Image.open(p)) for p in sorted((RAIZ / "media").glob("t*.jpg"))}
    locales["00"] = huella(Image.open(RAIZ / "portada" / "base.jpg"))
    mapa = {}
    for par in IMPORTADAS.split():
        ident, nombre = par.split(":")
        pedido = urllib.request.Request(f"{BASE}{nombre}_small.jpg", headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(pedido, timeout=60) as r:
            h = huella(Image.open(io.BytesIO(r.read())))
        errores = sorted((float(np.abs(h - v).mean()), k) for k, v in locales.items())
        (e1, toma), (e2, _) = errores[:2]
        assert toma not in mapa and e1 < 12 and e1 < e2 * 0.6, f"dudoso: {ident} {errores[:3]}"
        mapa[toma] = {"ident": ident, "error": round(e1, 2), "segundo": round(e2, 2)}
    (AQUI / "biblioteca.json").write_text(json.dumps(dict(sorted(mapa.items())), indent=1), encoding="utf-8")
    print(len(mapa), "emparejadas; peor error", max(v["error"] for v in mapa.values()))
    print(" ".join(f"'{k}':{v['ident']}" for k, v in sorted(mapa.items())))


if __name__ == "__main__":
    main()
