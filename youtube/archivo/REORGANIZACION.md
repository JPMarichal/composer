# Directorios: sobrantes, duplicados y orden propuesto (2026-11-27)

**Estado (2026-11-29):** hay un solo repositorio de videos, `P:\Canciones\video\`: una carpeta por canción, `_canvas` y `_canal`. En el repositorio, las carpetas pesadas de `youtube/` y `canvas/` son enlaces a él (`just video-repositorio estado`). Los videos y fotogramas de `audio\wav\love\assets` y de `Canciones\canvas` se movieron ahí. Lo que sigue es el registro anterior.

**Estado (2026-11-27):** el paso 1 se borró con el sí del autor (708 MB). También se depuraron las imágenes de «Mentira que te mentí» (171, 270 MB). El 2026-11-27 se creó `P:\Canciones\video\` (respaldos nuevos y `_repositorio`); el commit está en `COMMIT_PROPUESTO.md`. Falta mover `assets\`. Lo demás es propuesta.
Informe completo, de solo lectura: `python skills/youtube-animado/scripts/auditar.py youtube canvas canciones skills scripts docs`.

## Hallazgos
- Duplicados exactos de más de 100 KB: 76 grupos, **160 MB** repetidos (91 MB son planos intermedios de «Canto de sirena»).
- Cada video usa una estructura distinta; versiones, pruebas y registros conviven con las fuentes.
- La raíz del repositorio tiene temporales de sesiones antiguas.
- Git guarda unas 2,000 imágenes y binarios (1,724 en `canciones/thumbs`); el repositorio pesa 1.24 GB.

## Paso 1: borrar lo regenerable (≈ 709 MB)

| Qué | Tamaño | Cómo se recupera |
|---|---|---|
| `youtube/canto-de-sirena/_segmentos/` | 224 MB | lo regenera el montaje |
| `youtube/canto-de-sirena/vista_previa_*.mp4` (5 borradores) | 193 MB | scripts `vista_previa*.py`, `montaje_completo.py` |
| `youtube/canto-de-sirena/canto_de_sirena_sin_letra.mp4` y `_ligera.mp4` | 144 MB | lo regenera el montaje |
| `canvas/work/raw.bin`, `canvas/work2/raw.bin` | 149 MB | volcados intermedios del renderizado, fuera de git según `canvas/ESTADO.md` |

## Paso 2: sobrantes de la raíz (≈ 1 MB)
- `Pop_azampoñado_5.mp3.tmp`, `db_lyrics_*.txt` (3), `db_style_confession.txt`, `tmp_lyrics_*.txt` (4), `test-api-response.json`.
- `suno_mcp.whl` y `owncomposer_temp_downloadsuno_mcp.whl` (idénticos; ambos están en git) y las carpetas `suno-mcp-extract/`, `suno_mcp_extracted/`.
- No se encontraron referencias a estos nombres en `scripts/`, `src/`, `tools/`, `skills/`, `.claude/`, `justfile`, `package.json` ni `opencode.json`. Revisar los de git antes de quitarlos.
- `youtube/diciembre-es-una-imagen/` (inicio abandonado: letra y registro).

**Decide el autor:** los dos PDF de técnica vocal (48 MB) y `myapps.lnk` son suyos; propongo moverlos fuera del repositorio.

## Paso 3: ordenar «Canto de sirena» con la estructura del skill
`guion/` (guiones y sus scripts), `letra/`, `media/`, `portada/` (opciones y tarjeta), `entrega/` (final, miniatura, `.es.srt`).
- Se retiran las copias `media/portada.png` y `media/tarjeta_final.png` y los scripts propios del piloto que ya sustituye el skill
  (`montaje_*.py`, `vista_previa*.py`, `letra_en_video.py`, `subtitulos.py`, `verifica_tiempos.py`).
- Se actualiza `proyecto.json`, se comprueba que el montaje sigue saliendo igual y se rehace el respaldo.

## Git: qué pesa
| Contenido | Peso en git | Situación |
|---|---|---|
| mp3 en `canciones/audio/` | 670 MB | ya no está en la versión actual; sigue en el historial |
| imágenes de `youtube/mentira-que-te-menti/` | 437 MB | versión actual; ver su `LIMPIEZA.md` |
| `canvas/`, `canciones/canvas/`, `thumbs`, otros videos | ≈ 150 MB | versión actual |
| `node_modules/` | ≈ 40 MB | solo historial |

Borrar archivos y hacer commit **no reduce** el historial (1.3 GB). Para reducirlo hay que reescribirlo (`git filter-repo`)
y forzar la subida a GitHub: es irreversible, cambia todos los identificadores y obliga a volver a clonar en otros
equipos y a coordinar las sesiones abiertas. Requiere un sí aparte, con una copia completa del repositorio en pCloud antes.

## pCloud: situación y estructura propuesta
`P:\Canciones` ocupa 110 GB: `audio\bksuno` 107 GB, mp3 0.7 GB y 2.7 GB en `audio\wav`, de los cuales 1.7 GB son
imágenes y video escondidos en `audio\wav\love\assets\`. Además hay `canvas` y `thumbs` tanto en la raíz como en `assets`.

```
P:\Canciones\
  audio\             solo audio (wav, mp3, demos, bksuno)
  video\<cancion>\   fuentes\ (imágenes, clips, proyecto) y entrega\ (final, miniatura, srt)
  canvas\  thumbs\  letras\  pitches\  playlist\
```

1. Los videos nuevos van a `video\`; se mueve `video-fuentes\canto-de-sirena` y se cambia el destino en `respaldar.py`.
2. Mover lo de `assets\` a `video\`, `canvas\` y `thumbs\`, ajustando las rutas de los FCPXML y de los skills.
3. En el repositorio quedan texto, código y configuración. Imágenes y videos se respaldan en pCloud, se agregan a
   `.gitignore` y se sacan del seguimiento (`git rm --cached`), con un commit que el autor apruebe.
4. `canciones/thumbs` (2,287 archivos, 27 MB) pasa a `P:\Canciones\thumbs` (hay que cambiar la ruta en
   `scripts/suno-thumbs.py` y `scripts/download_suno_covers.py`).

## Otros pendientes
- `ya-no-te-dejare/` no se toca: lo trabaja otra sesión.
- `canvas/work*` y `skills/spotify-canvas/examples/` comparten archivos; revisar antes de quitar.
- Anotar el skill nuevo en `AGENTS.md` (requiere permiso).
