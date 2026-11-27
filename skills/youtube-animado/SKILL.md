---
name: youtube-animado
description: Video musical animado para YouTube del canal de Juan Pablo Marichal — guion por tomas, imágenes en Artistly, clips cortos en VideoExpress combinados con cuadros fijos con movimiento, montaje directo con ffmpeg (portada, tarjeta final y letra integrada), ficha de publicación y respaldo de fuentes. Activar cuando se pida un video animado, con clips, con Artistly o VideoExpress, "como el de Canto de sirena", o montar o respaldar un video de este tipo. Para videos solo de imágenes generadas en ComfyUI y montados en Resolve, usar skills/youtube-imagenes.
---

# Video musical animado (clips + cuadros fijos)

Piloto aprobado: «Canto de sirena» (2026-11-27), 62 tomas, 4:05. El autor calificó el resultado de excelente y
destacó el ritmo y el ensamble. Carpeta: `youtube/canto-de-sirena/`.

Además de este documento rigen el estándar de producción de `AGENTS.md` y las secciones 0 y 4b de
`skills/youtube-imagenes/SKILL.md` (ubicación de letra y audio, portada y tarjeta final).

## Reglas fijas
- **Montaje directo** con `scripts/montar.py`. DaVinci Resolve solo si el autor quiere retocar a mano.
- **La letra va integrada en el video.** El `.srt` es un subproducto, no la sustituye.
- Portada como primer cuadro (≈ 3,5 s) y tarjeta final (≈ 14 s) con título, **«por Juan Pablo Marichal»** y botón
  «Suscríbete al canal».
- **Estilo de portada, miniatura y tarjeta (el de los primeros videos, `youtube/miniaturas/ESTILO.md`):** título grande en
  mayúsculas y debajo **«Canción por Juan Pablo Marichal»**, para que se entienda de un vistazo que es una canción.
  `cover.py` y `endcard.py` ya lo aplican. Donde este documento dice «por Juan Pablo Marichal», va con «Canción».
- **La miniatura es idéntica al primer cuadro**: la portada reducida, con título y autoría. Se genera con `cover.py`;
  nunca una versión sin autor.
- La portada se elige **luminosa, representativa y atractiva**: proponer varias y mirarlas en tamaño pequeño antes de
  montar. Las nocturnas oscuras no funcionan como miniatura (le pasó a «Canto de sirena»), y una vez publicado el
  video su primer cuadro ya no se puede cambiar sin volver a subirlo.
- Ropa recatada, sin café, textos públicos sin nombres de herramientas, español de México.
- Imágenes y clips **privados**. Publicar solo como Estreno y solo tras un sí explícito antes de «Programar».
- Nunca copiar ni pegar claves de API ni escribir contraseñas.

## Estructura de carpetas (un video = una carpeta)

```
youtube/<cancion>/
  proyecto.json        montaje completo (references/proyecto.md)
  PUBLICACION.md       ficha de publicación
  guion/               guion.md, fichas de personajes, scripts del guion
  letra/               letra.txt, letra.srt (alineada), <nombre>.es.srt (corregida), transcripcion.json
  media/               imágenes y clips por toma: t01.jpg, t05.mp4 ...
  portada/             opciones, portada.png, miniatura, tarjeta_final.png
  entrega/             lo que se sube: <nombre>_final.mp4, miniatura, .es.srt
  _trabajo/            planos intermedios, vistas previas, registros (desechable)
```

- Nada suelto en la raíz del repositorio ni en `youtube/`. Lo temporal va a `_trabajo/`.
- Una sola copia de cada archivo: la portada y la tarjeta se referencian desde `proyecto.json`, no se copian a `media/`.
- Versiones descartadas de una toma: `media/descartadas/`, y se borran (con permiso) al aprobar el final.
- «Canto de sirena» es anterior a esta estructura y conserva la plana hasta que el autor apruebe reordenarla.

## Procedimiento (✋ = esperar aprobación)

1. ✋ **Origen y sentido** contados por el autor: preguntar antes de imaginar nada. Sirve también para la descripción.
2. **Tiempos de la letra**, comprobados por dos vías desde el principio:
   `D:\myapps\audio-venv\Scripts\python.exe scripts/align-lyrics.py "<letra.md>" "<audio>" youtube/<c>/letra/letra.srt`
   y `... skills/youtube-animado/scripts/transcribir.py "<audio>" youtube/<c>/letra/transcripcion.json`.
   Donde difieran, manda lo que se oye. La transcripción también detecta repeticiones que la letra escrita no trae.
   Preferir el WAV maestro; comprobar que sea la misma toma que el mp3.
3. ✋ **Guion por tomas**: fases narrativas, fichas de personajes (una sola ficha por personaje), reglas visuales de
   la canción (qué es decoroso aquí, qué no debe aparecer), luz y hora de cada fase con su continuidad día/noche,
   y material anterior reutilizable.
4. ✋ **Prueba de estilo**: 3 imágenes + 2 clips.
5. ✋ **Imágenes por sección** en una hoja de revisión (una página con todas las tomas de la sección).
6. **Animar los momentos clave** (entre un tercio y la mitad de las tomas), un clip a la vez.
7. ✋ **Borradores**: por sección y luego completo. El autor revisa con sonido.
8. **Final**: portada (`youtube/cover.py`), tarjeta (`youtube/endcard.py`), `montar.py`, miniatura y `PUBLICACION.md`.
   Pasar la lista de verificación antes de entregar.
9. ✋ **Respaldo y publicación**: `respaldar.py`; Estreno solo tras un sí.

## Imágenes (Artistly)
- `https://app.artistly.ai/ai/image-designer-v6` → «Create From Prompt», 16:9 (1344×768), **Private**.
- Prompt: decir cuántas personas hay («Exactly one man» / «Exactly two people») y describir **cada una una sola vez**
  (repetir la ficha duplica al personaje). Nombrar el escenario (galeón, jarcias). Pedir lo que se quiere ver.
- Para una figura apenas sugerida: «pure black backlit silhouette, no details visible», lejos y en reposo.
- Las imágenes ya generadas se pueden reutilizar (el storyboard por audio sirve como base, no como resultado).

## Clips (VideoExpress)
- Máximo 5 s (más requiere otro plan), **uno a la vez** (≈ 3 min), salida 1920×1080 a 24 fps.
- Cada formulario nuevo vuelve a Vertical y con **«Share this in the public gallery» marcado**: elegir Landscape 16:9,
  **desmarcar la galería**, Advanced Mode, «Video Only (No Sound)», duración manual 5, «Photorealistic (Cinematic)»,
  sin mejorar el prompt.
- Imagen: Import Media → Import from Artistly.
- Prompt: una sola descripción en presente; primero la cámara, luego qué se mueve y qué queda quieto;
  **un movimiento suave por clip** («His mouth stays closed»). Las acciones bruscas deforman.
- Revisar cada clip: si se deforma al final, `estirar`; al inicio, `desde`; si no sirve, usar el cuadro fijo con `zoom`.
- **Descargar pronto**: los archivos caducan a los 50 días. En bloque: Media Library → My AI Videos → Multi-Select →
  botón morado de descarga (el rojo, pegado, borra). Extraer el zip en una carpeta nueva y vacía, y renombrar por toma.
- Los términos prohíben el abuso de sistemas automatizados: revisar esto con el autor antes de convertir en rutina
  cualquier automatización desde el código de la página.

## Montaje
```powershell
python skills/youtube-animado/scripts/montar.py youtube/<cancion>/proyecto.json
```
- Cortes en el inicio de cada frase (tiempos corregidos), no repartidos en partes iguales.
- Alternar acercar y alejar en los cuadros fijos. Disolvencia solo donde la narración lo pida (el cierre).
- Un momento decisivo (la mirada final) se deja completo y se sostiene su último cuadro.
- Es reanudable: se puede interrumpir y volver a lanzar.

## Al publicar
Cada video lleva **pantalla final**: botón de suscripción y un video «La mejor opción para el usuario», sin tapar
título ni autoría, para que los videos del canal se recomienden entre sí. El 2026-11-27 se pusieron también en los
videos musicales anteriores.

## Lista de verificación antes de entregar
- [ ] Portada al inicio con título y «por Juan Pablo Marichal».
- [ ] Letra visible, completa y a tiempo.
- [ ] Tarjeta final con título, autoría y botón; deja sitio para la pantalla final de YouTube (5 a 20 s).
- [ ] Miniatura igual al primer cuadro, con la autoría legible (mirarla antes de subirla).
- [ ] `PUBLICACION.md` con origen, créditos y aviso de contenido alterado o sintético confirmados.
- [ ] Revisión del decoro en cada imagen y clip; sin texto ni artefactos visibles.
- [ ] Duración y decodificación comprobadas con `ffprobe` / `ffmpeg -f null`.
- [ ] Respaldo verificado.

## Respaldo y limpieza
```powershell
python skills/youtube-animado/scripts/respaldar.py youtube/<cancion>/proyecto.json
```
Copia fuentes y video final a `P:\Canciones\video\<cancion>\` y verifica cada
archivo por SHA-256 (anota todo en `respaldo.json`). No borra nada. La comprobación es contra la unidad local de
pCloud: la subida a la nube la termina pCloud en segundo plano.

```powershell
python skills/youtube-animado/scripts/auditar.py youtube canvas
```
Informe de solo lectura de duplicados y sobrantes. **Borrar o mover siempre requiere permiso**, con la lista y los
tamaños a la vista; nunca tocar carpetas de un video en el que trabaja otra sesión.
