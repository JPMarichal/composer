# Composer — Instrucciones del Proyecto

Sistema RAG de composición musical con Ollama local. Node.js v22 + LangChain.js + just (PowerShell).

## Entorno

- Windows + PowerShell. No bash.
- Node v22 o posterior, tomado del PATH (`node`).
- Ollama debe estar corriendo (`ollama serve`).
- `just` es el task runner. `npm run` también funciona via `scripts/just.ps1`.
- No hay tests en este repo.

## Credenciales

`.env` contiene secretos reales (Notion, Suno, Spotify, MySQL). No commitear. Cargar con `dotenv`.

## RAG

- Vector store propio (`LocalVectorStore`) con persistencia en `.chroma/` + manifest por hash SHA256.
- Ingest incremental: solo re-procesa archivos modificados. `just reset` + `just ingest` solo al cambiar estructura de chunking o directorios.
- Modelos por defecto en `src/config.js`:
  - Embeddings: `nomic-embed-text`
  - Query: `mistral:7b`
  - Query-fast: `tinyllama` (hardcodeado en `src/index.js:62`, no usar el default de config)
  - Query-pro: `gemma4`

## MCP

`opencode.json` define 7 MCP locales. Activar con `just mcp-activate-local` antes de usar en VS Code.

- **pcloud** — `node src/pcloud-mcp.js` (gestión de archivos/directorios; requiere `PCLOUD_USERNAME`, `PCLOUD_PASSWORD`, `PCLOUD_BASE_FOLDER` en `.env`)
- **notion** — `node src/notion-mcp.js`
- **notebooklm** — `npx -y notebooklm-mcp@latest`
- **suno-thirdparty** — Python server con API key de sunoapi.org
- **suno-account** — `suno_mcp` con cookie de sesión Suno
- **suno-browser** — Node `suno-mcp` apuntando a CDP `localhost:9100`
- **mysql** — `node tools/mysql-mcp-wrapper.js`

## Fuentes de verdad

Ver `docs/fuentes-de-verdad.md`.

- Letra y metadatos: **solo** en el vault, `D:\myapps\ObsidianVault\Canciones\` (acceso desde el repo: `letras/`). Ahí se crean y editan las canciones.
- `canciones/` es una copia antigua en retiro: no crear ni editar canciones ahí. Las herramientas aún la leen (pendiente de migrar).
- Programación en este repo; productos y archivos pesados en `P:`.
- Este repo es **público**: nunca versionar letras nuevas ni `letras/`.
- Commits: agregar rutas concretas, nunca `git add -A`.

## Composición de canciones

Reglas no negociables. Incumplir cualquiera = canción rechazada.

0. **Regla de Oro** — "Si un hablante nativo en un bar no diría esa frase, no la pongas."
1. **Explorar primero** — leer `specs/002-anti-ai-isms.md` completo, luego `corpus/` (teoría, estructuras, retórica, fonética).
2. **Auditoría Léxica Previa** — listar cada sustantivo abstracto y adjetivo antes de escribir; verificar listado prohibido (§1.3, §2.5) + regla del bar.
3. **Sustantivo Concreto** — por cada abstracto (amor, dolor, soledad), en el mismo verso debe haber un objeto físico específico (una taza, un grifo, una persiana).
4. **Especificidad** — prohibido genéricos: no "la ciudad" sino "Carabanchel"; no "un coche" sino "un Renault 4"; no "una flor" sino "una buganvilia".
5. **Planificar** — género (requerido), BPM, compás, tonalidad, progresión, estructura, esquema de rima, meta-tags.
6. **Checklist anti-AI** — 21 safeguards de `specs/002-anti-ai-isms.md`. Cada estrofa debe pasar todos. Si 3+ fallan, rehacer desde cero.
7. **Verificación Fonética** — 4 filtros de `corpus/007-fonetica-acustica.md §5`: clímax (vocales abiertas en agudas), legato (consonantes sonoras en suaves), rítmico (oclusivas con base), prueba del susurro.
8. **Meta-tags `[ ]`** — marcan secciones (Intro, Verse, Chorus, Bridge, Outro) y voces ([spoken word], [rap verse], [whisper]).
9. **Sintaxis Suno crítica** — `[ ]` = instrucciones que NO se cantan; `( )` = contenido que SÍ se canta. Error frecuente: poner producción en `( )` y Suno lo canta como letra. Ver `specs/004-suno-syntax.md`. Ejemplo: `canciones/dorian-frente-al-cuadro.md`.
10. **Regla moral** — principios edificantes: responsabilidad, templanza, respeto, integridad familiar, esperanza realista. Cero alcohol, tabaco, drogas, café como desahogo, ni sexo prematrimonial/extramatrimonial como deseable. Ver §7 del spec.
11. **Template obligatorio** — `specs/003-file-template.md`. Generar con `just template "Título" "Género"`. Descripción: formato 5-partes (hook, tesis, simbolismo, conexión «Si alguna vez has...», cierre). Máx 2 párrafos.
12. **Género obligatorio** — toda canción debe tener `- **Género:**` poblado. Sin género distorsiona el análisis del catálogo.
13. **Variación de Coros** — cada coro debe tener al menos una variación semántica (progresión en L1, L3 o L4).
14. **Suspenso por Capas** — V1 descriptivo → Chorus tesis → V2 conflicto → Bridge revelación → Outro resolución.
15. **Style Prompt ≤1000 chars** — Fórmula 6 componentes: (1) Género + Era, (2) Tempo/BPM, (3) Instrumentación, (4) Tratamiento vocal, (5) Ambiente y tonalidad, (6) Mezcla. Incluir acordes (I-V-vi-IV). No nombres de artistas reales.
16. **Changelog de Autoría** — registrar decisiones humano vs. asistente.
17. **Ciclo Escribir → Escuchar → Ajustar** — ninguna canción se da por terminada sin escucharla.
18. **Géneros del catálogo** — Pop (33%), Indie (33%), Folk (22%), Chamber pop/Orquestal (14%), Balada (12%), Electrónica con letra (13%), Rock (15%). Ver `specs/012-identity-and-genre-analysis.md` §5. Identity real: Pop indie folk chamber en español.
19. **Rare Metals** — 24 instrumentales electrónicos, serie experimental aparte.
20. **Inspiración externa** — usar skill `songcase-analysis` para canciones no del catálogo. Guardar en `inspiration/<artista>-<cancion>.md`.

## Skills

- `skills/add-song/SKILL.md` — registrar canciones ya compuestas (letra + metadatos).
- `skills/spotify-canvas/SKILL.md` — crear el Canvas de Spotify (video vertical en loop, mono o multiescena) desde la letra: ilustraciones con ComfyUI + animación en código + ffmpeg.
- `skills/youtube-imagenes/SKILL.md` — imágenes (no video) para el video musical de YouTube: concepto, ilustraciones 16:9 con ComfyUI, revisión, portada/miniatura y entrega para montar en DaVinci Resolver.
- `skills/youtube-montaje-resolver/SKILL.md` — montaje del video en DaVinci Resolver (versión gratuita) vía FCPXML: cortes, audio, movimientos y títulos de la letra. Camtasia solo de respaldo.
- `skills/youtube-animado/SKILL.md` — video animado (clips + cuadros fijos), por etapas con checklists y `just video-*`.
- `skills/youtube-coleccion/SKILL.md` — colección de piezas instrumentales (muchos videos, álbum completo, playlist), de las imágenes a la publicación.
- `skills/youtube-publicar/SKILL.md` — publicación en YouTube: ficha, Studio, Estreno, pantalla final y difusión.
- `.claude/skills/playlist-promotion/SKILL.md` — crear playlists promocionales Spotify.
- `.claude/skills/playlist-outreach/SKILL.md` — generar DMs de outreach.
- `.claude/skills/songcase-analysis/SKILL.md` — analizar canciones externas.
- `.claude/skills/voice-analysis/SKILL.md` — análisis de rango vocal.
- `.claude/skills/suno-thumbs/SKILL.md` — descargar thumbnails de Suno.

## Estándar de producción de video (YouTube)

Aplica a todo video nuevo del canal. **Repositorio único:** los archivos pesados de video viven en `P:\Canciones\video\` (en `youtube/` quedan enlaces de carpeta; `just video-repositorio estado`). **Checklists** por etapa en `skills/youtube-animado/checklists.json`: pasar la que corresponda (`just video-check <cancion> <etapa>`) antes de avanzar, también en videos hechos con los otros skills.
1. **Primer cuadro:** la portada con título y «por Juan Pablo Marichal» (≈ 3,5 s). `youtube/cover.py`.
2. **Último plano:** tarjeta final con título, «por Juan Pablo Marichal», un aro dorado «Suscríbete al canal» y un marco «Sigue escuchando», huecos para los elementos reales de la pantalla final (sin botones dibujados). `youtube/endcard.py`.
3. Una imagen por frase de la letra; estilo elegido por canción con el usuario; versiones previas se conservan aparte.
4. Montaje, con la letra integrada: video animado directo con ffmpeg (`just video-montar`); video de imágenes en DaVinci Resolve (gratuito) vía FCPXML (`skills/youtube-montaje-resolver/SKILL.md`).
5. Descripción de YouTube: tesis y **origen que cuenta el autor** (se le pregunta antes de escribirla), formato de 5 partes, letra completa, capítulos y créditos («Letra, tonada y voz inicial: JPMarichal…»); se guarda en `youtube/<cancion>/PUBLICACION.md`. Marcar «contenido alterado o sintético» si las imágenes son realistas.
6. Publicar como **Estreno** (reloj regresivo), a la hora aprobada por el autor, y solo tras un sí explícito antes de pulsar «Programar».
7. Una imagen **por frase**, con estilo propuesto y probado en 3 escenas antes de generar: `skills/youtube-imagenes/SKILL.md`.
8. **Tres idiomas** (para Estados Unidos y Brasil): idioma en Studio **Español (Latinoamérica)**; subtítulos es/en/pt con los tiempos del montaje y traducciones cantables; título, descripción, etiquetas y miniatura en inglés y portugués; playlist y perfil del canal al día. Archivos en `youtube/<cancion>/idiomas/`; guía: `skills/youtube-publicar/IDIOMAS.md`.

## Comandos

```powershell
just ingest                  # Indexar corpus/, specs/, docs/, inspiration/, bio/
just query "pregunta"        # RAG con mistral:7b
just query-fast "pregunta"   # RAG rápido con tinyllama (streaming)
just query-pro "pregunta"    # RAG profundo con gemma4
just reset                   # Borrar índice (.chroma/)
just template "T" "G"        # Generar esqueleto de canción
just notion-sync "ruta.md"   # Sincronizar archivo local → Notion
just import-from-notion      # Importar canciones desde Notion
just songcase "a" "c"        # Crear songcase desde template
just suno-index              # Indexar catálogo Suno local (~1,500 clips)
just suno-search "término"   # Buscar en índice local por título
just suno-stats              # Resumen catálogo por proyecto
just suno-list-projects      # Listar proyectos con clip count
just suno-move-clips "target" "título"  # Mover clips entre proyectos
just deezer "c" "a"          # Metadata vía Deezer
just audio-analyze "archivo" # Analizar audio local con librosa
just kw-spotify "t" "ES"     # Verificar demanda de keyword en Spotify
just kw-trends "t" "ES"      # Verificar tendencia en Google Trends
just video-estado            # Etapas pendientes de cada video
just video-nuevo c "T" audio # Carpeta de un video animado nuevo
just video-check c etapa     # Checklist de una etapa
just video-montar c          # Montar, vista previa y checklist de entrega
just video-respaldar c       # Respaldo verificado en P:
just video-repositorio estado # Pesados locales y enlaces a P:
just video-idiomas c         # Subtitulos es/en/pt, fichas y etiquetas
just video-idiomas-estado    # Que videos tienen sus idiomas
```

## Registro de una canción

1. Crear la nota en el vault (`D:\myapps\ObsidianVault\Canciones\`) con letra y metadatos.
2. Commit y push del repositorio privado del vault, cuando el autor lo pida.

`just publish-song` está desactivado. `just template`, `notion-sync` e `import-from-notion` siguen apuntando a `canciones/`: no usarlos hasta migrarlos.

## Archivos clave

- `src/index.js` — entrypoint CLI (ingest/query)
- `src/config.js` — config RAG (modelos, Chroma, directorios)
- `src/ingest.js` — pipeline de ingest con hash incremental
- `src/query.js` — consulta RAG con búsqueda híbrida + reranking
- `opencode.json` — definición de MCPs del proyecto
- `.opencode/project-mcp-state.json` — estado de MCPs activos
- `.env` — credenciales (no commitear)
