# VideoExpress.ai Elite

Upgrade comprado por el autor el 2026-12-31 (pago único de 89 USD; la página ofrece devolución de 30 días, sin
detallar condiciones).

**Fuentes:** la página de venta <https://videoexpress.ai/l/elite/> y la aplicación (versión 3.5) con la sesión del
autor, revisada el mismo día, con las pruebas de la última sección. Estados usados en la tabla (antes de probar):

- **Visto:** el control está en la aplicación y no pidió mejora de plan.
- **Bloqueado:** la aplicación no dejó abrirlo.
- **Anunciado:** solo lo dice la página de venta.

## Resumen

| Función (nombre en la página) | Estado | Dónde está | Uso para nuestros videos |
|---|---|---|---|
| Clips de hasta 10 s (Express Video Generation) | Visto (3 a 10 s) | Create Video From Prompt → Advanced Mode → Manual Video Length | Menos clips y menos cortes en frases largas |
| First & Last Frame Image To Video | Visto | Create with AI → First Frame, Last Frame | Transiciones y transformaciones entre dos imágenes |
| Multi-Character Consistency | Visto en parte (dos fotos de referencia) | «Use Consistent Character» | Parejas y grupos con la misma cara |
| Character Lip-Sync | Visto | «Lipsync HD Video»; Lipsync Video (algoritmo antiguo, hasta 5 min) | Tomas de rostro cantando (sin probar con canto) |
| Text to Sound Effects | **Bloqueado** | Create with AI → AI Sound Maker | Poco: la canción es el audio |
| AI Video Length Increaser (duplica un clip) | Anunciado | No localizado | Alargar un clip bueno en vez de estirarlo |
| AI Face Swap (en video) | Anunciado | No localizado | Corregir un rostro que se desvía |
| Cuotas diarias: 400 clips y 900 imágenes (Basic: 200 y 600) | Anunciado | — | Sobra para un video completo en un día |
| Generación «en servidores dedicados», sin cola | Anunciado | — | Antes: 2,5 a 5 min por clip; volver a medir |

La página no dice resolución, modelos, créditos ni nada nuevo sobre licencia comercial.

## Cómo usar cada una

### Clips de 10 s
1. Advanced Mode → marcar **Manual Video Length** → deslizador (3 a 10).
2. Por probar antes de confiar: nuestras deformaciones salen sobre todo al final del clip, y un clip más largo puede
   agravarlas. Comparar la misma toma a 5 y a 10 s; si falla la cola, usar solo el arranque (`util`).

### Primer y último cuadro
- Campos: «First Frame Prompt» o imagen de la biblioteca (beta), «Last Frame Smart Edit» (describe el cambio sobre el
  primero) o imagen de la biblioteca (beta), «Video and Audio Prompt» y tipo de referencia.
- Advanced Mode solo agrega «Automatically enhance my image prompt»: **desmarcarlo**.
- **Aviso de la propia aplicación:** la calidad y la obediencia al prompt son mejores en **9:16**. Nuestros videos son
  16:9: probar antes de planear tomas con esto. En 9:16 sirve ya para reels y Shorts.
- Ideas: un boceto que se vuelve óleo, amanecer sobre el mismo encuadre, encadenar tomas usando el último cuadro de
  un clip como primero del siguiente.

### Personajes consistentes
- Casilla «Use Consistent Character»: «Reference Photo» y «Reference Photo 2» (opcional). El tipo de imagen debe
  coincidir con el de la referencia (Human, 2D, 3D, Photorealistic, Other).
- La primera vez muestra un **aviso legal** (no usar famosos; el usuario asume toda la responsabilidad). **Lo acepta
  el autor**, no el asistente.
- La página promete varios personajes; en el formulario solo vimos dos referencias. Seguir fijando las caras en la
  imagen (Artistly) y usar esto como apoyo hasta probarlo.

### Lip-sync
- «Lipsync HD Video» en Create Video From Prompt y en Text To Video. La ayuda pide **solo planos cercanos**, mejor con
  imagen Human, Photorealistic o 3D con una persona.
- «Narration Video (Choose my Audio)» usa audio propio; la ayuda dice que **no se combina** con Lipsync.
- Lip-sync con audio propio: probar en «Lipsync Video (Old Algorithm, Up to 5 minutes)» con un fragmento de la voz
  sola. No sabemos si sigue bien el canto en español.
- Sin lip-sync, mantener «mouth stays closed» y «Video Only (No Sound)».

### Efectos de sonido
La página los incluye en Elite, pero al abrir **AI Sound Maker** sale: «Unlock this feature for Free by leaving us a
review». Opciones para el autor: pedir a soporte que lo active por la compra, o dejar la reseña (es decisión suya).

## Otras herramientas del mismo menú
No sabemos si vienen con Elite: Smart Edit (inpainting, quitar objetos y fondo), Stylize Character, Image To Video
(algoritmo antiguo), Outpainting (cambiar relación de aspecto), Inpainting, «Multi-Shot» (etiquetado como nuevo, sin
explicación visible), «Use Creative mode» e «Image Type».

## Ajustes que siguen viniendo mal por defecto
Cada formulario abre en **Vertical** y con **«Share this in the public gallery» marcado**. Elegir 16:9 y desmarcar la
galería antes de crear. Los archivos siguen caducando a los 50 días.

## Pruebas del 2026-12-31 (tomas de «Mármol que respira»)

Cuatro clips privados, 16:9, 1920×1080. Revisados por fotogramas dentro de la aplicación, **sin descargarlos**; siguen en
Media Library → My AI Videos (nombres «Medium shot…», «The camera remains static…», «Medium close-up…»).

| Prueba | Resultado |
|---|---|
| Toma 5 a 5 s | Limpio. |
| Toma 5 a 10 s | Limpio en los seis fotogramas revisados (0 a 9,9 s): misma cara, sin deformaciones. El acercamiento fue mayor que el «muy lento» pedido. Una sola toma, de movimiento suave. |
| Primer y último cuadro, toma 36 (boceto → óleo), 16:9 | Dura 7 s. La edición del último cuadro conservó muy bien el encuadre. El video **agregó una mano con brocha** (pedí que no entrara gente), dejó un **halo** alrededor de la figura y terminó con la brocha a la vista, no en mi último cuadro. No sirve sin repetir o recortar. |
| Lip-sync cantando, toma 29 + 7,95 s de la mezcla | Sale con audio, 7,95 s, abre la boca, mueve la cabeza y parpadea. El rostro cambia un poco respecto de la imagen. **La sincronía la tiene que juzgar el autor escuchándolo.** |

Aprendido al probar:
- **Lip-sync con canto:** «Lipsync Video (Old Algorithm)» tiene la casilla **«My character will be singing»**; audio en
  la pestaña «Import Audio», con un **máximo de 30 s** en esta cuenta (más pide otra mejora). La aplicación pide planos
  de la cintura para arriba, centrados, **no primeros planos de la cara**, en 16:9 o 9:16. Esto contradice la ayuda
  «close up shots» del otro formulario.
- **Se pueden encolar varias generaciones** sin esperar a que termine la anterior (se enviaron cuatro seguidas). Tardaron
  menos de 10 min cada una; no se midió el tiempo exacto y había otros trabajos generándose en la cuenta.
- El formulario de primer y último cuadro no muestra la casilla de galería pública.
- Menú de un clip (clic derecho): Redesign, Fix Video (Quality, Physics, Subtitles), Voice Changer, Save Audio,
  **Save Last Frame** (permite continuar un clip a mano). No hay opción de duplicar duración ni de Face Swap.

## Sin probar
- Personajes consistentes: falta que el autor acepte el aviso legal.
- Primer y último cuadro en 9:16 (hace falta una imagen vertical).
- Length Increaser y Face Swap: no localizados; preguntar a soporte junto con AI Sound Maker.
