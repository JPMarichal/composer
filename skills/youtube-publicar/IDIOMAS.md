# Varios idiomas y buscabilidad (español, inglés de EE. UU., portugués de Brasil)

Se aplica a **todo video del canal**, nuevo o ya publicado. Probado con «Canto de sirena» (2026-11-30).

## Decisiones del autor
- Idioma oficial en Studio: **Español (Latinoamérica)** para video, título y descripción, subtítulos, playlist y
  perfil del canal. La redacción sigue siendo español de México. No hay evidencia de que la variante cambie el
  alcance; es una decisión de consistencia.
- Subtítulos con los **tiempos del montaje** (no alineación automática de Studio). Si un video no conserva montaje,
  alinear la letra con el audio y decir al autor que la sincronía no sale del montaje.
- Traducciones **cantables**: conservan sentido, métrica y rima en lo posible. No literales.
- Inglés de «Mentira que te mentí»: «It's a Lie I Lied to You» (traducción del autor). Preguntar por el título
  traducido cuando el sentido sea un juego de palabras.
- Miniaturas por idioma con la misma imagen: «A Spanish Song by Juan Pablo Marichal» y «Música em espanhol de
  Juan Pablo Marichal».
- Sin nombres de herramientas en textos públicos.

## Archivos
`youtube/<slug>/idiomas/` (estructura en `scripts/idiomas.py`): `letra.srt`, `letra.en.txt`, `letra.pt-BR.txt`,
`ficha.json`, `subtitulos/` (se versiona) y `studio/` (generado, fuera de git).

```
just video-idiomas-tiempos <slug> <montaje.fcpxml|letra.srt>
just video-idiomas <slug>
just video-idiomas-estado
```

## Ficha por idioma
- Título (≤ 100): traducción + original + frase buscada. «Siren Song (Canto de sirena) – JPMarichal | Spanish Song
  with English Subtitles»; «Canto de Sereia (Canto de sirena) – JPMarichal | Música em Espanhol com Tradução».
- Descripción: primeras líneas con los términos de búsqueda; origen contado por el autor; capítulos traducidos;
  letra cantable completa; créditos; aviso de contenido generado con IA; 4–5 hashtags al final.
- Etiquetas (≤ 500, comunes a todos los idiomas): español, inglés y portugués. YouTube les da poco peso.
- Palabras clave: sugerencias del buscador de YouTube (`suggestqueries.google.com/complete/search?client=firefox&ds=yt&hl=en&gl=US&q=…`).
  Dicen qué se escribe, no cuánto; descartar frases dominadas por juegos, series o público infantil.
- Miniaturas: receta por video en `idiomas/miniaturas.json` (misma imagen y estilo que la de español) y
  `just video-idiomas-miniaturas <slug>`. La receta `es` debe reproducir la publicada.

## En Studio (cada acción pública requiere sí del autor; borrar subtítulos existentes, también)
1. Detalles → Mostrar más: etiquetas; «Idioma del video» y «Idioma del título y la descripción» =
   Español (Latinoamérica).
2. Idiomas: revisar lo que ya existe. Puede haber traducciones que nadie del proyecto creó y con errores
   («parada de un camión» → «truck stop»). Antes de borrar subtítulos manuales, descargarlos como respaldo.
3. Subir `es-419` (idioma del video: «Subir manualmente»), luego `en` y `pt-BR` («Agregar» en «Subtítulos
   manuales» → «Subir archivo» → con sincronización) y **Publicar**.
4. En cada idioma: título, descripción y miniatura → **Actualizar**.
5. Verificar en la página pública (`hl=en`, `hl=pt`) y en la lista de Idiomas.

Canal y playlist: textos en `youtube/textos_canal.py` (actualizar la lista de canciones con cada estreno).

## Mañas de Studio (2026-11-30)
- **No usar el portapapeles** para pegar textos: el equipo está en uso y una vez se publicó por unos minutos una
  frase ajena en una descripción. Escribir el campo con JavaScript (`innerText` + evento `input`) y comprobar que
  quedó idéntico antes de guardar. Teclear textos largos puede congelar la pestaña.
- Subtítulo en el idioma del video: «Editar subtítulos» → esperar a que cargue el texto automático → menú ⋮ →
  «Subir archivo» → Publicar. «Subir manualmente» deja un borrador suelto en «Español» y no publica.
- Idiomas inglés y portugués: abrir la fila (o «Agregar idioma»), miniatura + título + descripción →
  Actualizar; reabrir → «Subtítulos manuales → Agregar» → «Subir archivo» → Publicar.
- La descripción traducida de una **playlist no admite saltos de línea**: usar «•» y «—».
- El selector de idioma del perfil del canal no ofrece «México»; sí «Latinoamérica».
- Campos de archivo: cargar al campo oculto (el último que aparece al abrir el diálogo), sin pulsar «Continuar».
- Studio muestra los tiempos en cuadros: diferencias < 0.1 s son normales.
- Comprobar en la página pública (subtítulos, y título y descripción con `hl=en` y `hl=pt`) contra los archivos.
- Reddit no es consultable desde la búsqueda ni el navegador.

## Traducción cantable: pentatlón de Peter Low
Lista de verificación para cada verso traducido (orden de prioridad): **cantabilidad** (mismo número de sílabas por frase musical, vocales abiertas en notas largas), **sentido**, **naturalidad**, **ritmo** (acentos sobre los tiempos fuertes) y **rima**. Si hay que ceder, ceder al final de la lista y avisar al autor de la concesión. Fuente: Low, *Translating Song* (Routledge, 2017).
Subtítulos: líneas cortas, unos 10–15 caracteres por segundo; probar cada SRT en un reproductor antes de subirlo.

## Medir (2–4 semanas)
Vistas por país, idioma de subtítulos, términos de búsqueda, clics sobre impresiones y retención. Los textos hacen
el video entendible y encontrable; el alcance depende sobre todo de cómo responde la gente. Palancas siguientes:
Shorts con letra traducida y primer público en cada país.
