# Metales raros: estado

**Publicado el 31-dic-2026.** Cómo se hizo y lo pendiente: `skills/youtube-coleccion/SKILL.md`.
Lo que sigue son las notas de producción, como quedaron.

El 2026-12-30 el autor aprobó los videos de Cerium, Europium y Gallium como modelo y pidió producir
los demás de forma autónoma durante la noche. **Publicar no está aprobado.**

Todo es reanudable: cada paso omite lo que ya existe.

1. Imágenes: `python ../../skills/spotify-canvas/scripts/gen_scenes.py scenes_resto.json P:/Canciones/video/metales-raros/fotogramas/resto metrics.csv`
   (`escenas_resto.py` escribe `scenes_resto.json`, con título, número y audio de cada pieza).
2. Clips: VideoExpress.ai (imagen a video, horizontal, sin galería pública) → `P:\Canciones\video\metales-raros\clips\animaciones\<id>_videoexpress.mp4`.
3. Ciclo: `python bucle.py animaciones/<id>_videoexpress.mp4 ciclos/<id>_bucle.mp4 2 --vaiven` (rutas dentro de `clips`)
4. Montaje: `python montar.py ciclos/<id>_bucle.mp4 <audio>.wav <Titulo> <numero> videos/<id>_v1.mp4`

Gadolinium tiene audio pero no aparece en el álbum del catálogo: se produce aparte, sin número, hasta que el autor decida.

Carpetas de `P:\Canciones\video\metales-raros\clips`: `videos` (finales), `miniaturas`, `animaciones`
(clips de VideoExpress), `ciclos`, `capas` (imágenes intermedias del montaje) y `anteriores` (versiones de prueba de Galio).

Pantalla final: 12 s desde el 2026-12-30 (pedido del autor). Cerium, Europium y Gallium se montaron con 20 s.

Animaciones pedidas en VideoExpress (pendientes de descargar): cobalt, dysprosium.

## Estado al 31-dic-2026, ~11:00
- Imágenes: 22/22 (20 con FLUX Klein vía `generar_flux.py`, ≈ 0,29 USD).
- VideoExpress (cuenta Basic: un video a la vez; no comprar la ampliación). Pendientes de pedir: lutetium, lithium, lanthanum,
  yttrium, ytterbium, iridium, indium, holmium, gadolinium, scandium, erbium; repetir rhenium (humo tapa la base) y
  promethium (se apagan las lámparas y vetas). Niobium pedido a las 10:43 y atorado en «processing».
- Clips descargados: cobalt, dysprosium, thulium, terbium, tantalum, samarium, ruthenium, osmium
  (enlaces en la respuesta de `api/library/get_media/4`).
- Montaje: `python montar_resto.py` (reanudable, prioridad baja). No correr dos a la vez.
