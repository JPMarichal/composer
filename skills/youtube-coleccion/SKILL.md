---
name: youtube-coleccion
description: Producir y publicar en YouTube una colección de piezas instrumentales (muchos videos con imagen y estilo comunes, álbum completo, playlist, tres idiomas). Basado en «Metales Raros» (25 piezas, publicado el 31-dic-2026).
---

# Colección de piezas instrumentales en YouTube

Modelo: `youtube/metales-raros/` (scripts) y `P:\Canciones\video\metales-raros\` (pesados).
Lista publicada: https://www.youtube.com/playlist?list=PLe9FCe99c-hU

## Acordar antes de producir

1. Metáfora común y motivo distinto por pieza (en Metales: una gruta, una cámara por metal). Paz,
   exploración y descubrimiento; nada lóbrego; acentos sutiles verde y morado.
2. No cambiar de motivos a media serie: las 14 variantes nuevas, aunque gustaron, rompían la
   consistencia y se guardaron para otro proyecto (`fotogramas/gruta_motivos_otro_proyecto`).
3. Cuatro textos fijos: título (abajo izquierda), «Melodía por Juan Pablo Marichal», «Colección … - N»
   (arriba derecha, más visible) y el propósito. Nombres de pieza en inglés.
4. Primer cuadro con letra grande: es la miniatura y no necesita aprobación aparte.
5. Tarjeta final de 12 s (no 20).
6. Tres pilotos aprobados y después producir el resto sin preguntar.
7. Pedir al autor el **origen** de la colección con sus palabras (va en descripciones y playlist).

## Producción (todo reanudable: cada paso omite lo que ya existe)

| Paso | Archivo | Nota |
|---|---|---|
| Escenas | `escenas_resto.py` → `scenes_resto.json` | estilo común + escena, título, número, audio, semilla |
| Imágenes | `generar_flux.py carpeta` | FLUX Klein económico, ≈ 0,29 USD por 20; `generar_resto.py` es la vía local |
| Animación | VideoExpress (imagen a video) | un video a la vez en la cuenta Basic; no comprar la ampliación |
| Ciclo | `bucle.py clip ciclo 2 --vaiven` | ida y vuelta, sin salto |
| Montaje | `montar.py` / `montar_resto.py` | rótulo, portada, tarjeta final y pista; decodifica cada salida completa |
| Fichas | `fichas.py` → `fichas.csv`, `PUBLICACION.md` | es, en, pt |
| Subida | `preparar_subida.py` | copias numeradas, álbum completo sin tarjetas intermedias y capítulos |
| Portadas | `miniatura_album.py`, `portada_playlist.py` (16:9), `portada_cuadrada.py` (publicación) |

Lecciones:

- **Vigilar las generaciones cada pocos minutos**; borrar y repetir lo atorado. La generación local se
  colgó toda una noche: usar el modelo económico en la nube.
- Antes de detener un proceso, informar qué está hecho y qué programado.
- Un solo montaje a la vez, en prioridad baja. Revisar cada clip: hubo humo que tapaba la base y luces
  que se apagaban (se repiten).
- Los montajes se pueden preparar mientras se piden las animaciones.

## Publicación

### Títulos

`01 · Cerium · Metales Raros | Música para estudiar y relajarse` (dos dígitos al principio, pieza,
colección, propósito). Igual en inglés (`Rare Metals | Calm Music for Study and Relaxation`) y portugués
(`Metais Raros | Música calma para estudar e relaxar`). El álbum: `Metales Raros · Álbum completo | …`.

### Orden de trabajo

1. Carpeta de subida lista (MP4 numerados, miniaturas, fichas).
2. Playlist en orden manual; valores predeterminados de carga: Privado, Música, Español (Latinoamérica)
   (el autor decidió conservarlos).
3. El autor arrastra los archivos (en tandas).
4. Por video: título, descripción, etiquetas, miniatura, «no es para niños», **contenido alterado: Sí**
   (la pregunta de YouTube incluye crear música como enfoque principal), idioma del video
   Español (Latinoamérica), traducciones en/pt, playlist y pantalla final.
5. **Sin avisar a suscriptores** en las piezas; solo el álbum completo.
6. Revisar 0 avisos y **pedir el sí del autor** antes de hacer público.
7. Playlist pública, portada propia (lápiz sobre la miniatura en youtube.com, no en Studio), y sus
   **título y descripción en en/pt** (pestaña Idiomas de la playlist).
8. Anuncio en Publicaciones del canal, con enlace `watch?v=<pieza 01>&list=<playlist>` e imagen
   **cuadrada** (la 16:9 se recorta y corta las letras). Requiere su propio sí.

### Trampas de Studio (ver `studio.md`)

- Agregar muchos videos a la vez a una playlist los deja en desorden: reordenar en youtube.com con
  «Mover al último lugar» del 01 al 25 y comprobar tras recargar.
- La pantalla final se hace a mano en una pieza y se **importa** en las demás. Una por tanda; si la
  pestaña se congela, cerrarla y abrir otra.
- Etiquetas: escribir de verdad la coma final para que se conviertan en fichas.
- En «¿Guardando…?» eterno, recargar y revisar que el borrador conserve los datos.
- Cambiar visibilidad en bloque pide marcar «Comprendo las consecuencias».
- Usar solo la interfaz; no llamar a las API internas con la sesión.

## Idiomas: miniaturas y playlist

- `miniaturas_idiomas.py` genera las 52 (25 piezas y álbum, en y pt) sobre los fondos de `clips/capas`.
- **La miniatura principal va primero.** Si un video no la tiene, «Agregar» miniatura traducida sale
  desactivado (pasó con Iridium, que la perdió al atorarse un guardado). Comprobar la lista completa.
- Playlist: poner primero su idioma (Español Latinoamérica) en Detalles y luego «Agregar idioma» en la
  pestaña Idiomas; la URL directa de esa pestaña da error, entrar desde el menú.
- Para cargar muchas miniaturas, ver `studio.md`.
