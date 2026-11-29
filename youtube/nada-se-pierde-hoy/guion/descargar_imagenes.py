"""Guarda en media/ las imagenes generadas para cada toma y anota sus direcciones en imagenes.json."""
import json
import urllib.request
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
BASE = "https://cdn.artistly.ai/user-assets/app/2026/11/28/ai-image-designer-v6/prompt-to-image-"

IDS = """
11=173c23aed1004378a67fcbe38fc22fb6 12=c1d85f0221c546cda5d2f7780267d507 13=9911cf402983433085b80f4301d3ef7f
14=35939c082ca944698fa85d839e74e180 15=7ad612fa2df343e7b81141c754fe9221 16=6a8e9c69201d420e8ff6af85ffcee53c
17=52dde97b4ebd4ac697dcea3388cf8f75 18=0d7233c95364433294ac37caaa7de5f5 19=0e89cc1274fa4cf39731d0d9224d001d
20=20454d16a0504263a44ac5ecd6ae4d7b 22=5056ef74a53c4624a8ba65b4a511457a 23=baee042a978a45ee9d6293c30e286392
24=dd1cfb065a004671953c797acaba5253 25=93c275a646ab4ca5a69df5ab8f042803 26=5703f90b35db4a0eb6c980be626d9a81
27=cb4d99ec7a52497c9100220ad3d9c42e 28=dfb865793fdd47e48d61496f6d6aadb7 30=73033704ce2e4586898d4cb8dfd3b726
32=3d3ef92b5a654f4ab8010d5207527343 33=6b1f92473c184b938772a5faeab21971 34=58c20f1538ed4e7a87b020e967f25b53
35=4f82f1c2025f4c34a3f966532d8894b8 36=585ba7339c994d429f024f3a997fec24 37=ffbe344875e34dd28e0302478a0b690e
38=9fc6308a70ea4cd2bcfea824bc798f09 39=25582055e25a4c4ebde5e2f5807f1c45 40=a99f1e07e6f04b409a1982bb1645cb58
41=735b831fbf064e8ca41e23d02715adc2 42=244c796ace8b4be3b6df224a3860e312 43=f3151bdfb5534894bc19721ffa252578
44=0936ea84e6df480d894f12e0f3dd2e09 00=86d1e7a7ab2542ef93b7014bb8f33272 02=40607db04f164768ad39e2e71c0e7a23
03=5d3717fd1e4646f0ac9ec9457791e156 04=475d03f92b91495eafaf17105d5207ee 05=342f841c19ee4f509ce714e5f7d74e5b
06=ae6316e26f734bf79f58e0efaf116c25 07=cd1872251128443cb3f79a029c2c0ac8 08=ca818fd831514d858664c01820523168
09=f0973be871b648adb8de75780688bd41
"""


def main():
    media = RAIZ / "media"
    media.mkdir(exist_ok=True)
    registro = {}
    for par in IDS.split():
        toma, h = par.split("=")
        uuid = f"{h[:8]}-{h[8:12]}-{h[12:16]}-{h[16:20]}-{h[20:]}"
        url = f"{BASE}{uuid}.jpg"
        destino = RAIZ / "portada" / "base.jpg" if toma == "00" else media / f"t{toma}.jpg"
        destino.parent.mkdir(exist_ok=True)
        if not destino.exists():
            pedido = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(pedido, timeout=60) as r:
                destino.write_bytes(r.read())
        registro[toma] = {"url": url, "archivo": destino.relative_to(RAIZ).as_posix(), "bytes": destino.stat().st_size}
    (AQUI / "imagenes.json").write_text(json.dumps(registro, indent=1), encoding="utf-8")
    print(len(registro), "imagenes,", round(sum(v["bytes"] for v in registro.values()) / 1e6, 1), "MB")


if __name__ == "__main__":
    main()
