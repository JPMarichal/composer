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
- «Use Consistent Character» pide Elite; no hace falta si las imágenes ya fijan las caras.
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
