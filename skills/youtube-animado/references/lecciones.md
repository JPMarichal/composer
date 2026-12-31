# Lecciones de procedimiento — tres videos en dos días (27 al 29 de noviembre de 2026)

Complementa `../SKILL.md`. Registro del porqué de cada regla.

## Resultado

| Video | Tomas | Estado al 2026-11-29 |
|---|---|---|
| «Canto de sirena» (piloto) | 62, cerca de la mitad animadas; 4:05 | Aprobado y publicado |
| «Nada se pierde hoy» | 39 clips y 4 tomas por código; 3:54 | Aprobado; pendiente de publicación |
| «El último eslabón» | 40 clips y 7 fijas; 4:33 | Aprobado; pendiente de publicación |

Los dos últimos tomaron del orden de 5 a 6 horas cada uno, del encargo o la propuesta al video montado.

## Lo que funcionó (conservar)

1. **Preguntar el sentido antes de imaginar.** Cada corrección de fondo vino de lo que el autor sabe y la letra solo
   sugiere. Cuando lo contó primero, la propuesta visual salió bien orientada.
2. **Probar antes de producir:** tres imágenes y uno o dos clips. Ahí se decidieron estilo, personaje y rostro a bajo
   costo.
3. **Dar opciones comparables** (rostro A o B, portadas 1, 2, 3): el autor decide rápido.
4. **Una vez entendido el enfoque, trabajar sin interrupciones** hasta un borrador completo y reunir las preguntas.
5. **Combinar clips y cuadros fijos**, sostener el último cuadro de un momento decisivo y cortar al inicio de cada
   frase. El autor destacó el ritmo y el ensamble.
6. **Montaje por código desde `proyecto.json`**, reanudable: soportó un reinicio del equipo y permite rehacer en minutos.
7. **Una carpeta por video**, con la misma estructura, y las recetas en `guion/`.
8. **Escribir el procedimiento al terminar el primero.** El segundo y el tercero partieron de él.

## Lecciones por etapa

### Antes de generar
- Anotar las **reglas visuales no negociables** de la canción y la metáfora que no puede romperse. En «El último
  eslabón», los prisioneros encadenados **entre sí** estaban en la idea del autor y aun así hubo que pedirlo dos veces:
  la regla debe revisarse toma por toma.
- Distinguir **lo que dice la letra** de **lo que agrega el guion**. Marcar las adiciones y revisar que el espectador no
  infiera algo falso. Ejemplo: el río en «Al traspasar la frontera» es verosímil como escena de guerra, pero la letra no
  lo menciona y la entrada de Misuri a Arkansas por el oeste fue por tierra.
- En canciones de época, revisar historia y geografía en la propuesta, no después del montaje.
- Si un término del autor admite dos lecturas («cameos»), confirmarlo antes de producir.

### Imágenes
- Decir cuántas personas hay y describir a cada una una sola vez.
- En grupos, dar a cada rostro edad, complexión, vello facial y ropa distintos; si no, salen clones.
- Describir la acción física concreta funciona mejor que la idea: para la fila, «primer plano de una muñeca con
  grillete; la misma cadena se estira de muñeca en muñeca».
- Revisar esquinas (firmas inventadas), manos, armas, plantas y color de piel de manos sueltas.
- Algunos detalles no salen (una cicatriz): retocarlos por código cuesta menos que insistir.
- Presentar solo las **versiones elegidas**. Las descartadas que siguen en la galería se confunden con las vigentes.

### Clips
- Un movimiento suave por clip. La ropa que se infla o se estira se lee como deformación.
- La calma no es quietud: para canciones serenas, casi todo animado, con disoluciones y sensación de flotación.
- Revisar cada clip entero: la cadena puede salir de cuadro, las manos tocarse o la imagen degradarse al final.
  Recortar y alargar con `estirar` y `suave`.
- Comprobar el estado antes de reintentar (conexión perdida, aviso encima del botón) para no crear duplicados.
- Los clics simulados fallan en algunos botones; usar clic real. En cada formulario revisar galería pública y 16:9.

### Letra y montaje
- La letra integrada es obligatoria; entregar solo el `.srt` obligó a rehacer en el piloto.
- La grabación manda: transcribir revela repeticiones (el coro final de «El último eslabón») que la letra no trae.
- El momento emocional clave no se trunca: en el piloto, el giro de ella tuvo que completarse y sostenerse.
- `"transiciones": "pares"` disuelve todas las tomas sin agotar la memoria. Comprobado el 2026-11-29: «Canto de sirena» se reproduce idéntico byte a byte con el `montar.py` actual.

### Portada, miniatura y cierre
- Revisar el estándar **mirando los videos anteriores**: letra grande en mayúsculas, «Canción por Juan Pablo Marichal»,
  miniatura igual al primer cuadro. La autoría faltó en las miniaturas de dos videos.
- Elegir una portada luminosa y mirarla en tamaño pequeño: después de publicar, el primer cuadro no se cambia.
- Pantalla final en todos, para que los videos se recomienden entre sí.

### Equipo y servicios
- La transcripción en CPU congela el navegador: terminarla antes de generar.
- Con pantallazos azules posibles, todo trabajo largo debe poder reanudarse.
- Comprobar al inicio la unidad `P:` y la sesión en cada servicio.
- Descargar pronto (los archivos caducan) y en bloque.

### Orden, respaldo y permisos
- Respaldar y verificar al terminar. La verificación es contra la unidad local; la subida a la nube no se comprueba.
- Borrar, mover, subir, publicar, programar y hacer commit requieren un sí propio, aunque haya autonomía para producir.
- Antes de un commit, comprobar que las imágenes y videos queden fuera de git.

## «Ya no te dejaré» (2026-12-02)

### Imágenes (Artistly, personajes consistentes)
- La herramienta de dos personajes deriva a rasgos asiáticos. Describir a la mujer en el prompt (latina, piel oliva, rostro oval suave, ojos grandes café oscuro, «not East Asian») y pedir «exactamente la misma cara que en su referencia». Generar 2 opciones y elegir.
- Si el autor dice «más alargado», usar «oval face» en el prompt. Revisar rostros escena por escena.
- Pide MFA al usuario; parar y esperar el código.
- Descarga: Personal Designs → Bulk Download → ZIP (orden cronológico).

### Animación (VideoExpress, cuenta Basic)
- Un clip a la vez, 2,5–5 min cada uno. Lotes cortos de acciones: los largos pierden la conexión y a veces duplican envíos.
- «Use Consistent Character» pedía Elite (comprado el 2026-12-31, ver `videoexpress-elite.md`); no hace falta si las imágenes ya fijan las caras.
- Prompt de movimiento mínimo («cámara estática, empuje lento, boca cerrada, todo lo demás quieto») da clips estables. Abrazos y caras que se acercan se funden al final (49, 20): usar solo el tramo inicial o la versión sin beso.
- `.library-item` incluye carpetas: filtrar por texto antes de hacer clic.
- Emparejar clips con escenas por similitud del primer fotograma contra las imágenes.

### Montaje (ffmpeg)
- Este ffmpeg no tiene `-filter_complex_script`; usar `-/filter_complex archivo`.
- Disolvencias xfade de 0,5 s, escenas estiradas a su tiempo, audio con apad y fundido de salida.
- SendUserFile admite 30 MiB: para mostrar el video, copia 720p.
- Sin subtítulos grabados (decisión provisional del autor); entregar `.srt` es/en/pt-BR con los mismos tiempos. En la traducción cantable, las concesiones de sentido se avisan al autor.

### Consejos de la búsqueda (2026-12-02; fuentes sobre todo de fabricantes y foros, no pruebas controladas)
- Un movimiento principal y, como mucho, uno secundario sutil por clip; una sola acción de cámara. Si se quiere dolly + paneo, probar por separado.
- Probar al final del prompt una frase de continuidad («el último cuadro se parece al primero; mantén identidad facial, ropa y encuadre») en tomas de rostros que se acercan (49, 20).
- La consistencia de personajes se decide en la imagen fija; en las reseñas de VideoExpress el rostro a veces cambia al moverse y hacen falta varias generaciones.
- ffmpeg: xfade offset = duración acumulada − duración de la disolvencia; las cadenas largas gastan memoria; la deriva de audio aparece al encadenar acrossfade (con pista maestra única no ocurre).
- Escalar a 4K solo si el canal lo adopta: Video2X (gratis, GPU) o Topaz (de pago). Pendiente: tasas de bits oficiales de YouTube.
- Por probar (creadores en X, 2026-12-02; anecdótico): hoja de personaje con frente, perfil y espalda como referencia; en las referencias, cuerpo completo y rostro claro; nombrar el lado de los rasgos asimétricos; reutilizar el texto exacto del personaje (cambiar «woman» por «girl» ya desvía el rostro). Reddit y Stack Overflow no son consultables con la búsqueda web (bloqueados); X y threads.com sí.

## Incorporado al procedimiento (2026-11-29)
Estas lecciones son ahora puntos de `../checklists.json`, que se muestran con las órdenes `just video-*`.

## Abierto
- Revisar con el autor los términos sobre automatización antes de seguir manejando los formularios por código.
- La herramienta de video pide verificación en dos pasos; se pospuso.
- Publicación de «Nada se pierde hoy» y «El último eslabón»: origen, créditos y fecha de Estreno.

## «Mármol que respira» (2026-12-02): la cabeza fija
- Con «Consistent Characters» de Artistly, la referencia fija también la cabeza (ángulo, mirada, sonrisa): el cuerpo gira y la cara no. Pasa igual con similitud «Low». Lo observó el autor; ya había ocurrido en «Ya no te dejaré».
- Sin referencia la pose se obedece, pero sale otra persona.
- Método aprobado por el autor: pose distinta = imagen sin referencia (describiendo el peinado del modelo) y después editor → Face Swapper → Single Face con la imagen del modelo (JPG, máx. 2 MB). El resultado aparece primero en el panel «Projects» del editor. Pose parecida al modelo: personaje consistente. Planos lejanos o de espaldas: descripción sola.
- Face Swapper no cambia el peinado. Probado en una sola toma (mirada baja).
- En «Consistent Characters», el texto debe teclearse (asignarlo por código no se registra) y hay que esperar a que termine «Generating design…» antes de salir de la página.

### Edición con Gemini desde OpenClaw (probada el 2026-12-02)
`openclaw infer image edit --model google/gemini-3.1-flash-image --file <modelo> --aspect-ratio 16:9 --prompt "..." --output <salida>`
Entrada y salida en `C:\Users\R3-J7\Shared`. Prompt: bloque fijo de identidad y vestuario + solo el ángulo.
Tres escorzos (sobre el hombro, contrapicado, picado): la cabeza sí gira y el rostro se reconoce, en un paso,
unos 20 s por imagen (1376×768). Usa la clave de pago guardada en OpenClaw; costo sin medir.
Con `google/gemini-3.1-flash-lite-image` (mismas instrucciones, 2026-12-03): también gira la cabeza y se reconoce el rostro; 14-17 s, 1376×768, a la mitad de tarifa publicada. Usarlo por defecto y el otro para tomas que fallen (sin probar manos ni series).
Hoja de personaje (2026-12-03): 8 vistas en rejilla 4×2 con `gemini-3.1-flash-image --resolution 2K`, 27 s, 2752×1536, ocho ángulos distintos en un intento; los lados izquierda/derecha salieron invertidos respecto al prompt. Archivo: youtube/marmol-que-respira/pruebas/gemini/hoja_8_vistas.jpg. Sin probar aún como referencia.
Hoja como referencia (toma 12, modelo ligero, 2026-12-03): salió una sola escena sin copiar la cuadrícula; indicar en el prompt 'Do NOT reproduce the grid or panels'.
Artistly con la vista de perfil recortada como referencia (Female, 16:9, High; toma 12, 2026-12-03): respetó el perfil estricto y se parece; el chongo salió liso, el pelo más castaño y agregó un arete. Recorte: pruebas/gemini/vista_perfil.jpg. La hoja completa no se probó en Artistly.
Artistly con la hoja COMPLETA y prompt que indica la vista (2026-12-03, un intento): no copió la cuadrícula, pero ignoró la vista pedida (perfil) y salió mirando arriba; tampoco puso estatuas. Con Artistly usar el recorte del ángulo.
Serie 13-19 en Artistly con recortes (2026-12-03): 8 envíos sin cargo, ~1.5 min cada uno, dos pestañas alternadas. Falló la 14 (duplicó a la mujer; se corrigió con 'Only ONE living woman' y describiendo el busto de piedra con pedestal). A veces agrega arete o trenza suelta pese a pedir que no.
Trenza suelta: la provocaba pedir 'braided bun' (toma 17). Usar 'all her black hair gathered in one neat smooth low bun at the nape' y no escribir 'braided'.

### Método de las 16 vistas (aprendizaje de «Mármol que respira», 2026-12-03)
1. Elegir el modelo (un retrato). 2. Dos hojas de 8 vistas en Gemini (4×2, 2K): ángulos básicos y escorzos.
3. Recortar localmente con ffmpeg (sin costo). 4. El guion asigna una vista a cada toma. 5. En Artistly se sube solo
ese recorte. Por qué: con un solo retrato la cabeza no cambia; con la hoja completa Artistly ignora el ángulo; Face
Swapper agrega pasos; generar cada toma en Google cuesta por imagen. En la segunda hoja los contrapicados salieron
moderados. `pruebas/` es enlace a P:: usar rutas completas desde la carpeta del video.

### OpenRouter directo con `youtube/imagen_openrouter.py` (2026-12-03, mismos tres escorzos)
| Modelo | USD/imagen (reportado) | Tiempo | Salida |
|---|---|---|---|
| `black-forest-labs/flux-3-image-klein` | 0.009 | 7–9 s | 1360×768 |
| `bytedance-seed/seedream-5-0-flash` | 0.018 | 15–24 s | 2560×1440 |
Ambos conservan bien el rostro y giran sobre el hombro; el contrapicado sale suave y **no obedecen el picado** (Google
sí). Sin probar: usar el recorte de la vista (09, 11) como referencia, manos, cuerpo entero, grupos, series.
Google por lotes (página oficial, leída por resumen): `gemini-3.1-flash-lite-image` 0.0168 USD vs 0.0336; hasta 24 h;
no confirmado que acepte imagen de referencia. Para los otros dos modelos de imagen no aparece tarifa por lotes.
- Juicio del autor (2026-12-03): ganó FLUX Klein (composición, precio, velocidad); en Seedream ella parece un busto o salir del piso. Saldo OpenRouter 13.04 → 12.96 USD, cuadra con lo reportado.
Cinco pruebas duras en FLUX Klein con el recorte de la vista (2026-12-03; 6–7 s, 0.009 USD c/u): **con la vista como
referencia sí obedece** desde arriba y desde abajo (pedir «Keep the same camera angle as the input»); manos con pincel
bien; cuerpo entero y lunada con cuatro amigos distintos, bien en vista general. Cuidar letreros en calles.
Lote completo con `guion/tomas_flux.py` (2026-12-03): 69 imágenes en ~2 min (4 en paralelo), 0.621 USD; 6
repeticiones, 0.054. Fallas y arreglo: en grupos todos tomaban su rostro (decir «ONLY the woman in the center» y
describir a cada amigo); «amplia línea curva» pintó un plato (pedir un solo trazo en S sobre lienzo en blanco);
cenital requiere «top-down aerial view»; un cuadro de ella requiere pedir la pared completa con el marco.
Hoja de 8 vistas en FLUX Klein 2K (2026-12-03; 14 s, 0.014 USD, 2736×1536): rejilla y ángulos limpios, pero el rostro se desvía (se ve mayor, piel más tostada) y la vista «sobre el hombro» no muestra la cara. Para hojas del modelo, mantener Google.
«Mármol que respira», clips y montaje (2026-12-03): 35 clips en VideoExpress, uno cada ~4.5 min; en la lista «Oldest»
de la biblioteca las imágenes quedan accesibles sin carga perezosa. Fallas: pedir «cierra la cortina/levanta el
pincel» hizo que girara o abriera las manos (2, 3, 4, 9); tocó la estatua pese a pedir que no (19); la naranja se
deforma (31). Arreglo: usar solo el arranque (`util`) o cuadro fijo. Trazos áureos con `guion/trazos.py` sobre el
render sin letra (menos de 4 px no se ve).
Tomas del guion v3 (2026-12-03, FLUX con 2 referencias: rostro + vestido): imagen maestra y derivar de ella boceto, óleo y escenas. Fallas: «junto a su pintura» da espejo o fantasma (pedir el óleo como segunda referencia, ella de pie y «It is a painting, not a mirror»); «solo manos» con referencia de rostro mete la cara (usar otra referencia); el pelo sale castaño si la referencia de vestido lo es.
Transición de fondo: generar el plano cercano y de esa imagen pedir «change ONLY the background»; el brazo coincide para fundir (2026-12-03).

«Mármol que respira», cierre (2026-12-03):
- Antes de generar, una página con el autor: qué significa el título, quién mira, qué es real y qué tan alegre o contemplativa es la música. Luego un borrador de montaje con imágenes fijas para juzgar el ritmo antes de animar.
- El análisis de Moisés del autor (BPM, compás, compases por sección) resolvió lo que librosa no (136 y compás ambiguo; era 134, 4/4): cortes por compás, trazos al pulso, reparto de la intro y comprobación de la transcripción. Pedirlo al empezar.
- Revisar cuadros ampliados: rostros en bailes rápidos y dedos de manos que giran (contar uno por uno); estatuas que no se muevan.
- Trazos: líneas que ya están en la figura (ritmo que atraviesa, no contorno que bordea); probar en dos tomas antes de planearlos todos; a veces es mejor no trazar.
- Fijar desde el inicio una sola imagen para portada y miniatura.
- Subtítulos: si la alineación automática falla, usar los inicios de verso de la transcripción por palabra.
- Al terminar, `just video-limpiar <cancion>` (ensayo), revisar la lista y repetir con `--borrar`; después `just video-respaldar`.
