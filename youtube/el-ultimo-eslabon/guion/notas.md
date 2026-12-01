# «El último eslabón» — estado (2026-11-28, noche)

**Video aprobado por el autor el 2026-11-29; pendiente de publicación.** Publicar requiere su sí. Sin commit.

- Final: `entrega/el_ultimo_eslabon_final.mp4` (1920×1080, 24 fps, 273.0 s, decodifica sin errores, letra integrada).
- Vista previa: `entrega/vista_previa_720p.mp4`. Miniatura: `portada/miniatura_1280x720.png`. Ficha: `PUBLICACION.md`.
- Audio: `P:\Canciones\audio\bksuno\My_Workspace\El_último_eslabón_847016d2.wav` (coincide con el mp3).
- 47 tomas + portada y tarjeta: 40 clips y 7 imágenes fijas con movimiento. La grabación repite el coro final.
- Rehacer: `guion/guion.py` (prompts), `descargar_imagenes.py`, `elegir.py` (versión elegida por toma),
  `quitar_firmas.py`, `ordenar_clips.py`, `revisar_clips.py`, `proyecto_montaje.py` (tiempos, recortes) y
  `skills/youtube-animado/scripts/montar.py`.
- Tarjeta final nueva (2026-11-30, aro y marco), sobre `media/t36.jpg`; la anterior quedó en
  `portada/tarjeta_final_v1_boton.png` y el video previo en `entrega/anteriores/`. Para rehacerla, desde `youtube/`:
  `python endcard.py el-ultimo-eslabon/media/t36.jpg "El último eslabón" el-ultimo-eslabon/portada/tarjeta_final.png --oscurecer .24 --ytitle .308 --tamano .10 --gap .097`
  (`just video-portada --forzar` la pisaría con la imagen de portada).
- Regla del autor: los prisioneros van encadenados entre sí; sin rostros repetidos.
- Pendiente del autor: origen de la canción; créditos de tonada, voz y arreglo; fecha del Estreno.

Desde 2026-11-29 el flujo común es `just video-*` con `montaje.json`, `seleccion.json` y `firmas.json` de esta carpeta
(reproducen el mismo `proyecto.json`). Los scripts `descargar_imagenes.py`, `elegir.py`, `quitar_firmas.py`,
`ordenar_clips.py`, `revisar_clips.py` y `proyecto_montaje.py` quedan como registro del tercer video.
