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
