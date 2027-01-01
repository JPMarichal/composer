# Fuentes de verdad

Cada dato se escribe en un solo lugar; los demás lo copian (en un solo sentido) o lo enlazan.

| Dato | Se escribe en | Los demás |
|---|---|---|
| Letra, historia y datos de la canción | Vault de Obsidian, `D:\myapps\ObsidianVault\Canciones\` (decisión del autor, 2026-12-03) | `canciones/` y Notion son copias |
| Reglas, especificaciones, guías y scripts | Repo | el vault no los duplica |
| Guion, montaje, ficha de YouTube e idiomas | `youtube/<cancion>/` | — |
| Imágenes, clips, audio y video final | `P:\Canciones\` | el repo solo enlaza |
| ISRC, UPC y distribuidora | `docs/catalogo-distribucion.csv` | el vault lo copia |
| Fechas y estado de publicación | `youtube/PLAN_EDITORIAL.md` | `youtube/INDICE.md` enlaza |

## Responsabilidades
- **Autor:** letra, historia, intención, aprobaciones y fechas.
- **Asistente:** guiones, montaje, fichas, idiomas, respaldos, limpieza e índices. No cambia una letra sin que se lo pidan.
- **Scripts:** una sola tarea cada uno; copian de la fuente a la copia, nunca de ida y vuelta.
- **Muse:** difusión a partir del plan editorial.

## Pendiente
- Crear la copia vault → `canciones/` (hoy no existe).
- Separar `just publish-song` (Notion, índice, `git add -A`, commit y push en un paso) y revisar `just import-from-notion` y `just notion-sync`.
- Commits periódicos del vault (hoy a mano).

## Plan de migración: todo el vault con git privado (2026-12-03; fases 0 a 2 hechas: respaldo en `P:\Respaldos\ObsidianVault_2026-12-03`, repositorio privado JPMarichal/ObsidianVault)

Destino: `D:\myapps\ObsidianVault\` completo en un repositorio **privado** (unos 700 MB, ningún archivo mayor de 50 MB). El **diario personal entra** (decisión del autor). La letra y los metadatos de cada canción viven solo en su nota de `Canciones\`. Sustituye a la copia vault → `canciones/` de «Pendiente».

| Fase | Qué | Hecho cuando |
|---|---|---|
| 0. Respaldo | Copia fechada del vault completo en `P:` | huellas iguales |
| 1. Revisión previa | Claves y licencias (nota «Licencia GraphDB»; `data.json` de los complementos diarian, obsidian-importer y templater), pesados, y `.gitignore` para `workspace.json` y lo que se excluya | el autor aprueba qué sube |
| 2. Git | `git init`, primer commit, repositorio privado en GitHub (se crea solo con permiso del autor) | privado verificado y push completo |
| 3. Comparación (solo lectura) | Canciones del vault, de `canciones/` y de la otra carpeta en OneDrive: letra y metadatos | el autor decide cada diferencia |
| 4. Esquema | Añadir BPM, compás, tonalidad y estructura; letra en el cuerpo, no en `TaggedLyrics`; homologar notas sin esquema | validación sin errores |
| 5. Pasar lo único del repo | Producción, armonía, descripción, style prompt y changelog a cada nota | cada dato localizado en el vault |
| 6. Herramientas | Una sola ruta configurable al vault: `src/`, `justfile`, scripts (`sync_canciones.py`, `normalize_fm.py`), skills, specs, `AGENTS.md`, `INDICE.md`; separar `publish-song` | `just ingest` y la plantilla funcionan contra el vault |
| 7. Retiro | Quitar las canciones `.md` del repo (`thumbs/` y `pitches/` se quedan) | el autor lo aprueba |

Hallazgo: `scripts/sync_canciones.py` lee `C:\Users\jpmar\OneDrive\Documents\Obsidian Vault\Canciones`, que todavía existe (184 archivos). Hay que saber cuál está al día antes de la fase 2; no se borra nada.

Decisiones pendientes del autor: si Notion sigue (si sigue, solo como copia de salida); si `composer` sigue público (lo ya publicado queda en su historial); commits del vault a mano, con un comando o con Obsidian Git.

Riesgo: Obsidian Sync y git sobre la misma carpeta; usar git desde un solo equipo.

## Acceso rápido
`letras/` en la raíz del repo es una unión a `D:\myapps\ObsidianVault\Canciones` (excluida de git). Editar ahí es editar el vault.

## Clave de canción y productos (acordado 2026-12-04)
- Cada canción tiene un `id` numérico propio en su nota (`id: "0042"`), sin relación con el título e independiente del ISRC, que identifica grabaciones. Asignados 0001–0190 (2026-12-04). Una canción nueva toma el siguiente; no se reutilizan. Último asignado: **0191** («La serpiente que se muerde la cola», 2026-12-31).
- Programación en este repo; productos y archivos pesados en `P:`; letra y metadatos en el vault.
- Pendiente de aplicar: campo `id`, carpetas de audio por `id`, `audio_maestro` e índice generado.

## Plan de consolidación de directorios (2026-12-04; propuesto, sin ejecutar)

Ya consolidado: video y canvas (en `P:\Canciones\video\`, con enlaces en el repo). `canciones/thumbs` no está en git.

Reglas: primero ensayo; copiar y verificar huellas antes de quitar el origen; nada se borra sin el sí del autor (P: no tiene Papelera); un commit por paso.

| Paso | Qué | Hecho cuando |
|---|---|---|
| 1. Claves | Revisar `id` y alias; escribir `id` en cada nota del vault | 190 notas con `id` único |
| 2. Miniaturas | Unir `canciones/thumbs` (2,289) en `P:\Canciones\thumbs\` (154; 122 coinciden); mismo nombre con distinto contenido se conserva aparte; dejar enlace en el repo | huellas verificadas; `just suno-thumbs` escribe en P: |
| 3. Pitches | Los 13 son idénticos: queda `P:\Canciones\pitches\`, el repo enlaza; ajustar `scripts/spotify-pitch-template.ps1` y `justfile` (decidir si salen de git) | el script genera en P: |
| 4. Audio oficial | `P:\Canciones\audio\<id>\` con **copia** del audio elegido; `audio_maestro` en la nota; `bksuno`, `mp3` y `wav` no se mueven | cada elegido verificado y aprobado |
| 5. Letras viejas | Retirar `P:\Canciones\letras\`, la carpeta de OneDrive y `sync_canciones.py`, tras comparar `P:\Canciones\letras` con el vault | comparación sin nada único y sí del autor |
| 6. Índice | Script que recorre vault y carpetas, y reemplaza `youtube/INDICE.md` | avisa de faltantes y carpetas sin canción |

Antes del paso 4: los montajes y proyectos guardan rutas de audio; no mover ningún audio que ya usen.

## Plan: adjuntos del vault a P: (2026-12-04; propuesto, sin ejecutar)

54 carpetas del vault contienen solo adjuntos (682 MB); una sola mezcla notas y adjuntos. Esas 54 pueden pasar a `P:\ObsidianAdjuntos\<misma ruta>` y quedar como uniones, sin tocar ninguna nota.

| Paso | Qué | Hecho cuando |
|---|---|---|
| 1. Respaldo | Actualizar la copia completa del vault en `P:\Respaldos` | huellas iguales |
| 2. Piloto | Una carpeta de pocas imágenes: copiar, verificar, unir | el autor ve las imágenes en Obsidian |
| 3. Resto | Las demás, con el mismo método (copia verificada, unión, borrar origen) | sin uniones rotas |
| 4. Git | `.gitignore` con las 54 rutas (git sigue las uniones) y quitarlas del índice | `git ls-files` sin adjuntos |
| 5. Historial | Recrear el repositorio privado sin adjuntos (son pocos commits); reescritura irreversible, requiere sí aparte | repo de pocos MB |
| 6. Sueltos | 16 sin referencia y 193 repetidos: lista para aprobar antes de borrar | lista aprobada |

Consecuencias: en otros equipos o en el móvil (Obsidian Sync) las imágenes no se verán o podrían no sincronizarse; sin pCloud montado tampoco; los adjuntos dejan de tener historial en git (queda la papelera y las versiones de pCloud).

## Plan del paso 5: herramientas al vault y retiro de `canciones/` (2026-12-04; propuesto, sin ejecutar)

Una sola ruta al vault (variable `VAULT_CANCIONES` en `.env`, con valor por defecto en `src/config.js`). Un commit por fase.

| Fase | Qué | Hecho cuando |
|---|---|---|
| A. Lectura | `src/config.js` e ingest leen el vault (sin `_Esquema`); un solo lector de notas para JS y Python | `just ingest` indexa las 188 |
| B. Escritura | `just template` crea la nota en el vault con el siguiente `id` y el esquema | nota de prueba válida |
| C. Validador | `just validar-canciones`: campos, `id` único, letra presente, versión de producción acorde | informe sin errores inesperados |
| D. Notion | `notion-sync` lee el formato nuevo, solo vault → Notion, partiendo textos de más de 2000 caracteres; se retira `import-from-notion` | prueba con 1 canción, con permiso |
| E. Scripts | `suno-thumbs`, `download_all`, `verify_album`, pitches; retirar `sync_canciones.py`, `normalize_fm.py`, `fill-checklist.js`, `fill-rhyme-schemes.js`, `publish-song`; revisar las recetas que usan `cancionesudio` (ya no existe) | cada script probado o retirado |
| F. Guías | `AGENTS.md`, skills, specs, `.opencode`, README | sin instrucciones que apunten a `canciones/` |
| G. Retiro | Comparar las 6 letras distintas y las 2 sin nota; mover listas `playlist-*.txt`, `docs/` y los enlaces `canvas`, `pitches`, `thumbs`; quitar `canciones/` | el autor lo aprueba |

Límite: retirar `canciones/` no la borra del historial público del repo. Los textos que `ingest` copia a `.chroma/` quedan fuera de git.
