"""Guarda en _trabajo/imagenes/ las imagenes generadas (una por clave de toma) y hojas de contacto para revisarlas."""
import json
import urllib.request
from pathlib import Path

from PIL import Image, ImageDraw

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
DESTINO = RAIZ / "_trabajo" / "imagenes"
BASE = "https://cdn.artistly.ai/user-assets/app/2026/11/{dia}/ai-image-designer-v6/prompt-to-image-"

IDS = """
i1=00f10d44330347069aa2236f037ee1a8 i2=615a721d0b574ca6a5299b718f0fac2d i2b=0bd9e73a27b84d6d89bd0ab257550be3
i3=f524face40f840fcaea0c9bcf8de93cd 01=6382483462394d7693254e9e7d105de8 02=d575496c6dc343e1acce6ebc65cf6ae2
03=2ef0f63d618a4aaa98c19efd531e2898 05=ca5faf75a50a4a1f9ae42e77582e3a24 06=10ed6fec06924494959372bd19e49c5f
09=92c4ad8f33684c82bd879306d6615c9e 10=17a710a296ec4092aafc761721ded973 11=26f623721a7842adb7b96ba047f2e509
12=982f6bdda7834c909d76821d1327ed2b 13=42caaab2e4b64f468496c30444843e54 14=610619f2a15f4c9690d92ee88e4e39c9
15=a10215031a8942b1a434ef7bd99b75e5 16=be5c6bc127594ed7a724bebbd58b3bf5 17=065af26198a14a05a98e395ca5af1afa
18=28d85165b0ba432592cbf7f9fa7b04a5 19=508b500f2300436cac7fc3aa821265b0 20=401a1864310b4925966abd81e1b78ea9
21=50e1e5684381427c8500b0e2c79f6304 22=36bf96d3b4464324b07a682892f931f2 23=a0037fb095b04317b2d80904be73ae96
24=20fae3c5e79c4d5e908841028f811497 25=75faab861ede45a59f45a5cbcf386f3c 26=9924527f52904996b034546a67ff9dc9
27=ae388962bb73483e92a6a6a26ee0cd93 28=b6636d3dd4ec49c3abdd68a3b4e71431 29=919669a6919840caa9d9a85f986e3870
30=059a4e18d5e142218bb325b21868bf2a 31=096d0acc5e9c4f889ffc8a2bed46bb03 32=8b9ba04c9a7d487ea9f4d2ece45c8a03
33=cb8aa0ededc546e1940f45adefda90b1 34=440afc54530d4d98a0089afcc6c70846 36=aa298cb49a2f40ac99bff45b7e85c434
00=1759ba24a3494b8fa58db6e87ba62581 i4=8390816168824428bb0e2687c9b86470 i5=a47a9ee3eb5c4ceba3a42b05e42220e7
i6=d4e45ee5d8e34d708b4c1f0c4752fc66 r1=f67c93bdaff2411fa1c8473fe1b1d0ec r2=738e35b19b1e4d22b61dd20d1621de69
r3=3168cba73fa14a20997d1fc6a6e98a7e r4=895a551909ec41d2b57bc5a86a3ee9c5 i2c=a2e19a54cd5a4581abf70e9d4563a124
01c=ca498170129c427b9924205d241811bf 02c=a6bf9d7022784f9abc26c4ba48595a31 09c=837b81e55f994a6990bb2a5df0ea5844
15c=e34b01e040d644e3b40acbae938bf7a2 24c=87f3b279aa57446aa6ba7151c4777bfe 27c=98fb31f16e1442b4bee53999a7997f1e
33c=2fce1610f519442fbf68058e18b048c5
24x=d569e5a792e74cb1b72c2eb8d6a4cc37 24y=75d242178c6d4ae98b2a97dc85bd2151 25x=ec52f29bb9a74bb3b95f85cf8ec35d8b 25y=c81fdf4b5f5645568b36b6b424f559a4 26x=49a6df5f4879427e88109ec0fd550c3b 26y=619bd733dbcf4470ba5a7e2b0d714bd2 27x=50d4232cc894421c96ff074d78ef6f78 27y=702a8154230e4208a804939f5ba391e7 32x=345630292f1f48b08ecfdd7fe7e9c494 32y=b6755e3ff1334821ad8cb6b086722702 33x=7260e656cf0a4e88a72dce1a988e6c7a 33y=dc727b1afcbb44248ac02795d7356fb3 i2x=d337472bd27f47aeb4ba2b88118b5831 i2y=b82fdc2e4c5641fbb41c209ab0d68915 02x=6fa883558a2a4aa5b73066ddb0368b46 02y=fea0bcf8a9024c348f5d5cda835f03cb 09x=5e682b1091884192921cb77665e5a4ad 09y=d5ac7ec48a854396bc2aa5f8985684c8
i5x=d42032615f2d4f93b1e347b9a31a290d i5y=378795ec150d4183ad60bcf2d2b8e50b 24v=6d8565466f3e4b5b8b2aafa6ff8a1567 24w=de37a2826e7f41de86e9f3db8753d8d7 02v=0890374567e84fa6bc59ed45c3c5b5d2 15v=ea41557bdfac4364a2ae22c514450d7f 22v=528ab72bb2cb4db59b296a8fdcb81c1e
27v=0bad6734c9e241b8923834e59b60623a 33v=f273777291cf4e2a98874c139b862b8c 02z=c4596900e42041bf85a60c13845ce444 09z=44ca87ae813a48d199fc5b67a71d7a1d 15z=eb725f2cba504e1faff14ef21289e643 27z=6b069142b65445e1a2262549be67b11f 33z=57d724d7380649ce9aaabeeb70f98342 i2z=83dd625ab1c043169331c2b51eead77a 24z=b32ab32785a64d95900abe612958333d
"""


def bajar(h):
    uuid = f"{h[:8]}-{h[8:12]}-{h[12:16]}-{h[16:20]}-{h[20:]}"
    error = None
    for dia in ("28", "29"):
        pedido = urllib.request.Request(BASE.format(dia=dia) + uuid + ".jpg", headers={"User-Agent": "Mozilla/5.0"})
        try:
            with urllib.request.urlopen(pedido, timeout=60) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            error = e
    raise error


def main():
    DESTINO.mkdir(parents=True, exist_ok=True)
    claves = []
    for par in IDS.split():
        clave, h = par.split("=")
        archivo = DESTINO / f"{clave}.jpg"
        if not archivo.exists():
            archivo.write_bytes(bajar(h))
        claves.append(clave)
    w, a, columnas = 480, 274, 3
    for n in range(0, len(claves), 12):
        grupo = claves[n:n + 12]
        hoja = Image.new("RGB", (w * columnas, a * 4), "black")
        d = ImageDraw.Draw(hoja)
        for k, clave in enumerate(grupo):
            x, y = (k % columnas) * w, (k // columnas) * a
            hoja.paste(Image.open(DESTINO / f"{clave}.jpg").resize((w, a), Image.LANCZOS), (x, y))
            d.rectangle([x, y, x + 40, y + 18], fill="black")
            d.text((x + 5, y + 3), clave, fill="yellow")
        hoja.save(RAIZ / "_trabajo" / f"hoja_{n // 12}.jpg", quality=88)
    print(len(claves), "imagenes en", DESTINO)


if __name__ == "__main__":
    main()
