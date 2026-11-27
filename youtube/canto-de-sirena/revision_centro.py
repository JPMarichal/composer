"""Hoja de revision de la parte central (tomas 17-54): revision_centro.html.

Las imagenes se ven directo desde Artistly (no se descargan). Se conservan un año alli.
Uso:  python revision_centro.py
"""
import html
import json
from pathlib import Path

AQUI = Path(__file__).parent
BASE = "https://cdn.artistly.ai/user-assets/app/2026/11/"
N = "27/ai-image-designer-v6/prompt-to-image-{}.jpg"
S = "01/music-storyboard/prompt-to-image-{}.jpg"

IDS = {
    17: "ab0ec783-86a0-4d60-bcbb-6d4ad39e8e26", 18: "8ee991ea-884d-4b07-b763-307b0fa040ab",
    19: "cabd3f12-5f95-43b4-8bbc-ed728600134b", 20: "fb084199-4132-4714-91f7-5716363823ee",
    21: "f356e3dd-dd0d-4b38-aaf2-5cac7f6433c9", 22: "0546f1a7-65fc-4a21-a84b-01a364d24b3a",
    23: "332443b0-a345-46b7-bce3-6af5e67bdadb", 24: "9ebedd7d-0b96-41dc-832e-ef8057777992",
    25: "f292fe28-3a20-4bf9-a5c2-a71044c33cb8", 26: "8ec2662d-f13b-472b-b907-8469d9e1e4b1",
    27: "f504de45-f0cd-4b76-a356-e64782a053a6", 28: "e2bcb5b4-b01f-455d-b7c2-64a07e1b9c58",
    29: "688d16a2-0d07-4188-97ac-5b607d4c2653", 30: "1209be10-d804-4fa0-9439-59a053113c5f",
    31: "cd1a42eb-41ed-4060-b500-147506d407e0", 33: "c32fa28a-8bee-45a9-a97c-2b90fb76e52d",
    34: "c9751637-19d3-43bc-86e5-097ac28d6c60", 35: "b8bb76e8-7167-4a24-967b-e29addce1bb7",
    36: "3970b8b0-1ddc-4cf5-bd35-c954425ea560", 37: "335b0e66-5737-400a-b557-67a2afb82853",
    38: "9e860c2c-4de4-4b3a-ae50-97a26ef4784c", 39: "a8044d68-5b08-482f-a532-96f6787d7957",
    40: "b48e730e-3554-4047-9a4d-8bd03756425b", 41: "5dcb7fba-fbac-4a15-af8b-a7cb328214b4",
    43: "73e68b74-8355-45df-8370-3c5b75e27555", 44: "a583f597-23fa-43f0-b22a-7134222ef6ce",
    45: "c9c8f869-a7c7-4eef-b7c9-ec8fb4647134", 46: "ef620c75-4e1f-4d9a-bba2-ca36b31b4d76",
    47: "8a3e00d3-d9e4-4f22-899a-8ed22a413b77", 48: "973c011a-f97f-4ab3-bddf-8f89240c8b55",
    49: "ee9f413f-54c6-4805-8f53-66e4a91e4b5a", 50: "c2ba3996-aedd-4596-8560-f9dd07a8c64d",
    51: "29c6382d-f460-406e-9265-ae3741eb65d4", 52: "6103b131-7cc3-43f2-a53e-1c459453ac2a",
    53: "72c57e16-4ae3-4e85-a1e8-4601d5f2fb4c", 54: "19c32274-d433-4827-9d96-3a8ae436bb7e",
}
STORYBOARD = {32: "630d4efd-c79a-430d-810d-e02b13aeddf5", 42: "2e8854eb-2b40-4443-8bf3-9861b8262c31"}
# que se propone animar
ANIMAR = {17, 19, 21, 23, 26, 35, 39, 40, 43, 45, 46, 48, 52, 54}
OJO = {48: "silueta con el contorno del cuerpo visible", 52: "silueta con el contorno del cuerpo visible",
       32: "del storyboard", 42: "del storyboard"}


def main():
    guion = {int(x["id"]): x for x in json.loads((AQUI / "guion_v4.json").read_text(encoding="utf-8"))}
    filas, datos = [], []
    for n in range(17, 55):
        url = BASE + (S.format(STORYBOARD[n]) if n in STORYBOARD else N.format(IDS[n]))
        g = guion[n]
        m, s = divmod(int(g["t"]), 60)
        marcas = (["animar"] if n in ANIMAR else []) + ([OJO[n]] if n in OJO else [])
        datos.append(dict(toma=n, t=g["t"], letra=g["letra"], url=url, animar=n in ANIMAR))
        filas.append(
            f'<figure><a href="{url}" target="_blank"><img src="{url}" alt="Toma {n}"></a>'
            f'<figcaption><b>{n}</b> · {m}:{s:02d} · {html.escape(g["letra"])}'
            + (f' <em>({html.escape(", ".join(marcas))})</em>' if marcas else "") + "</figcaption></figure>")
    pagina = ('<!doctype html><html lang="es"><meta charset="utf-8"><title>Canto de sirena: parte central</title>'
              '<style>body{margin:0;padding:16px;background:#101418;color:#e8e8e8;font:15px system-ui}'
              'main{display:grid;gap:16px;grid-template-columns:repeat(auto-fill,minmax(360px,1fr))}'
              'figure{margin:0}img{width:100%;border-radius:6px}figcaption{padding:4px 2px}em{color:#e5c07b}</style>'
              '<h1>Canto de sirena · fascinación (tomas 17 a 54)</h1><main>' + "".join(filas) + "</main></html>")
    (AQUI / "revision_centro.html").write_text(pagina, encoding="utf-8")
    (AQUI / "imagenes_centro.json").write_text(json.dumps(datos, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(filas), "tomas;", len(ANIMAR), "propuestas para animar")


if __name__ == "__main__":
    main()
