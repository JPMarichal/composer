---
name: youtube-animado
description: Video musical animado para YouTube del canal de Juan Pablo Marichal — guion por tomas, imágenes en Artistly, clips cortos en VideoExpress combinados con cuadros fijos con movimiento, montaje directo con ffmpeg (portada, tarjeta final y letra integrada), ficha de publicación y respaldo de fuentes. Activar cuando se pida un video animado, con clips, con Artistly o VideoExpress, "como el de Canto de sirena", o montar o respaldar un video de este tipo. Para videos solo de imágenes generadas en ComfyUI y montados en Resolve, usar skills/youtube-imagenes.
---

# Video musical animado (clips + cuadros fijos)

Piloto aprobado: «Canto de sirena» (2026-11-27), 62 tomas, 4:05. El autor calificó el resultado de excelente y
destacó el ritmo y el ensamble. Carpeta: `youtube/canto-de-sirena/`.

Además de este documento rigen el estándar de producción de `AGENTS.md` y las secciones 0 y 4b de
`skills/youtube-imagenes/SKILL.md` (ubicación de letra y audio, portada y tarjeta final).

Lecciones de los tres primeros videos: `references/lecciones.md`.

## Método preferido (decidido 2026-12-02)
Artistly (imágenes) + VideoExpress (clips) es la combinación preferida: más rápida, flexible, fácil de corregir y libera la máquina local. ffmpeg/Resolve solo para el montaje.
- **Respaldo obligatorio en `P:\Canciones\video\<cancion>\`** de imágenes, clips, prompts (`clips_prompts.tsv`, prompts de imágenes) y scripts, para poder rehacer con otra herramienta si hace falta.
- Los términos de ambas herramientas permiten la automatización; la licencia es amplia y comercial. Verificación en dos pasos ya habilitada en ambas cuentas; la única dependencia es el inicio de sesión.
- Descargar pronto: los archivos de VideoExpress caducan a los 50 días.

## Reglas fijas
- **Montaje directo** con `scripts/montar.py`. DaVinci Resolve solo si el autor quiere retocar a mano.
- **La letra va integrada en el video.** El `.srt` es un subproducto, no la sustituye.
- Portada como primer cuadro (≈ 3,5 s) y tarjeta final (≈ 14 s, sin movimiento) con título, **«por Juan Pablo
  Marichal»** y los huecos «Suscríbete al canal» (aro) y «Sigue escuchando» (marco) para los elementos de YouTube.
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

Un video se conduce con `just video-*`. Cada etapa termina con su checklist (`checklists.json`): **no se pasa a la
siguiente sin completarlo**. Lo automático se comprueba solo; lo revisado se marca con `video-ok` **solo después de
mirarlo**; lo que decide el autor se registra con `video-autor` citando sus palabras. Para retomar un video:
`just video-estado <c>`.

| Etapa | Hacer | Comandos (`just video-…`) | Checklist |
|---|---|---|---|
| 1 | ✋ Preguntar sentido y origen; tiempos de la letra antes de abrir el navegador | `nuevo`, `transcribir`, `alinear` | `inicio` |
| 2 | ✋ Reglas visuales y guion por tomas; tomas y tiempos en `guion/montaje.json` | — | `guion` |
| 3 | ✋ Prueba de estilo: 3 imágenes y 1 o 2 clips en `pruebas/` | — | `estilo` |
| 4 | Imágenes por sección; elegir versiones; tapar firmas | `descargar`, `elegir`, `firmas` | `imagenes` |
| 5 | Animar los momentos clave (de un tercio a casi todas, según el tono) | `clips`, `revisar` | `clips` |
| 6 | Portada, tarjeta y planos | `portada`, `planos` | `montaje` |
| 7 | ✋ Montar y entregar | `montar` | `entrega` |
| 8 | ✋ Respaldar y publicar (skill `youtube-publicar`) | `respaldar` | `publicacion` |

Si la alineación y la transcripción difieren, manda lo que se oye. Preferir el WAV maestro y comprobar que sea la
misma toma que el mp3. Datos de cada video: `references/proyecto.md`.

## Imágenes (Artistly)
- `https://app.artistly.ai/ai/image-designer-v6` → «Create From Prompt», 16:9 (1344×768), **Private**.
- Prompt: decir cuántas personas hay («Exactly one man» / «Exactly two people») y describir **cada una una sola vez**
  (repetir la ficha duplica al personaje). Nombrar el escenario (galeón, jarcias). Pedir lo que se quiere ver.
- Para una figura apenas sugerida: «pure black backlit silhouette, no details visible», lejos y en reposo.
- Las imágenes ya generadas se pueden reutilizar (el storyboard por audio sirve como base, no como resultado).

## Clips (VideoExpress)
- Plan **Elite** desde el 2026-12-31: funciones nuevas, estado y pruebas pendientes en `references/videoexpress-elite.md`.
- 5 s por defecto (Elite permite hasta 10; una prueba suave salió limpia), se pueden encolar varios, salida 1920×1080 a 24 fps.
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
just video-montar <cancion>
```
- No renderiza si falla una comprobación automática de `montaje`. Es reanudable.
- Cortes en el inicio de cada frase (tiempos corregidos), no repartidos en partes iguales.
- Alternar acercar y alejar en los cuadros fijos. Disolvencia entre todas las tomas con `"transiciones": "pares"`.
- Un momento decisivo (la mirada final) se deja completo y se sostiene su último cuadro.

## Al publicar
Seguir `skills/youtube-publicar/SKILL.md`.

## Repositorio único en `P:`, respaldo y limpieza
Los archivos pesados (imágenes, clips, audio y video) **viven en `P:\Canciones\video\`**. En el repositorio, `media/`,
`portada/`, `pruebas/`, `entrega/` y `_trabajo/` son enlaces de carpeta a `P:`, así que las rutas no cambian y
`just video-nuevo` las crea así. Sin `P:` montada no se puede trabajar el video. No dejar pesados sueltos en la raíz
de la carpeta del video. Borrar algo por el enlace lo borra en `P:`.

```powershell
just video-repositorio estado
```
Si aparece una carpeta local con pesados: `just video-repositorio copiar` y luego `just video-repositorio enlazar`
(verifica por SHA-256 antes de retirar el original). En otro equipo o clon, los enlaces hay que volver a crearlos.

```powershell
just video-limpiar <cancion>            # cierre: ensayo; revisar la lista con el autor
just video-limpiar <cancion> --borrar   # solo duplicados y regenerables; mueve lo pesado a P:
just video-respaldar <cancion>
```
Copia también los textos (guion, letra, proyecto) a `P:\Canciones\video\<cancion>\` y verifica cada archivo por
SHA-256 (anota todo en `respaldo.json`). La comprobación es contra la unidad local de pCloud: la subida a la nube la
termina pCloud en segundo plano.

```powershell
just video-auditar youtube
```
Informe de solo lectura de duplicados y sobrantes. **Borrar o mover siempre requiere permiso**, con la lista y los
tamaños a la vista; nunca tocar carpetas de un video en el que trabaja otra sesión.
