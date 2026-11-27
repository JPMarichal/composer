# Estilo de miniaturas del canal (v1, 2026-11-11)

Objetivo: reconocibles como una familia sin ser plantilla repetida (YouTube castiga lo idéntico). Lo fijo es la jerarquía; la imagen y el concepto cambian por canción.

Fijo en todas
- 1280×720, título en una sola línea, serif en negritas (Cambria Bold), crema (255,246,226), contorno oscuro de 3 px y sombra suave. Máx. 3-4 palabras, en mayúsculas.
- Debajo, siempre «canción por JPMarichal» (misma fuente, ~56 px), centrada a ~80 % de la altura.
- Degradado oscuro desde ~52 % hacia abajo para que el texto se lea en cualquier imagen.
- Rostros o punto focal en el tercio superior; el texto nunca tapa los ojos.
- Color más vivo (+12 % contraste, +18 % saturación), tono cálido.
- Sin letra pequeña. A tamaño de lista (~170 px de ancho) debe leerse el título.

Cambia por canción
- Concepto de la imagen: contraste antes/después (Trae contigo la lluvia: sequía | río), cara a cara con luz (Mi dulce Marie), triunfo luminoso (Pequeña era).
- Recorte de la imagen original (los fotogramas con subtítulos quemados se recortan por encima del texto).

Scripts: `miniatura_split.py` (contraste de dos imágenes) y `miniatura_estilo.py` (foto única con recorte).

## Zona de la duración (regla añadida 2026-11-11)
En la lista de videos de YouTube la duración tapa la esquina inferior derecha (≈ x 72–95 %, y 70–88 % de la miniatura). Por eso: título (una o dos líneas) entre 26 % y 59 % de la altura; «canción por JPMarichal» a ≈ 66,5 % (tamaño 44 px) y nunca debajo de 69 %. `miniatura_estilo.py` y `miniatura_split.py` ya traen estos valores. Comprobar siempre con un recuadro simulado de duración.

## Vigente (reafirmado por el autor, 2026-11-27)
Este estilo se había perdido en «Mentira que te mentí» y «Canto de sirena». Es el estándar de portada (primer cuadro),
miniatura y tarjeta final, con «Canción por Juan Pablo Marichal». Lo aplican `youtube/cover.py` y `youtube/endcard.py`.
