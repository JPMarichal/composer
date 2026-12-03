# Flujo propuesto para delegar un video (borrador 2026-12-03; sin probar con el agente)

| # | Paso | Quién | Herramienta | Entrega o parada |
|---|---|---|---|---|
| 1 | Canción, sentido, origen | Autor y asistente | conversación | ficha |
| 2 | Guion con vista por toma | Asistente | `guion/guion.md` | **autor aprueba** |
| 3 | Modelo y dos hojas de 8 vistas | Asistente | OpenClaw → Gemini 2K (de pago, 2 imágenes) | **autor aprueba** |
| 4 | Recortes 01–16 | Agente | ffmpeg | `pruebas/vistas/` |
| 5 | Imagen por toma | Agente | Artistly (navegador), un recorte y su prompt | estado por toma |
| 6 | Revisión | Agente, luego autor | modelo con visión (gratuito de OpenRouter, por probar) | **autor aprueba hoja de contacto** |
| 7 | Clips | Agente | VideoExpress, uno a uno | descarga y revisión |
| 8 | Montaje y trazos áureos | Agente | ffmpeg, `just video-montar` | **autor ve con sonido** |
| 9 | Respaldo, ficha, idiomas | Agente | `just video-respaldar`, `just video-idiomas` | autor revisa |
| 10 | Publicar | Autor (o con el asistente) | YouTube Studio | no se delega |

Avisos al autor: canal de mensajes de OpenClaw (por configurar).

## Reglas para el agente
- Recibe solo la carpeta del video (sin `.env`, sin todo `P:`, sin YouTube).
- Máximo 3 intentos por toma; después pregunta. No borra ni compra. Todo privado y 16:9.
- Antes de gastar en Google, avisa cuánto y espera.
- Registro `estado_tomas.csv` (por crear): toma, vista, prompt, intento, archivo elegido, revisión.

## Prompt base en Artistly
Female, 16:9, High. Escena y encuadre + «All her black hair gathered in one neat smooth low bun at the nape. No
earrings, no jewelry. Blouse covering both shoulders. Photorealistic.» No escribir «braided». Con busto: «Only ONE
living woman». Escribir con teclado y esperar ~90 s antes de salir de la página.

## Prueba de delegación, en orden
1. El autor inicia sesión en Artistly dentro de la sesión aislada de OpenClaw; el agente genera 3 tomas.
2. Las descarga y revisa; se compara con la revisión del autor.
3. Lote de 10 tomas. 4. Clips.

## Por comprobar
Que OpenClaw maneje ese navegador y suba archivos; que el modelo gratuito detecte fallas; límite de uso de Artistly
(se menciona 400 al día, sin verificar); VideoExpress con el agente. La PC tiene pantallazos azules: reanudar por estado.

## Ajuste del autor (2026-12-03): en la delegación, OpenClaw trabaja solo
1. **Antes (asistente y autor):** guion y hojas de vistas con Gemini; el autor aprueba ambos. La clave se queda
   donde está (OpenClaw); el asistente no necesita verla.
2. **Entrega:** una carpeta con `INSTRUCCIONES.md`, recortes, `tomas.csv` (toma, vista, prompt, intentos, estado).
3. **Imágenes:** OpenClaw en Artistly durante un plazo calculado (unas 2 h para ~48 tomas a 1.5–2 min más
   repeticiones; estimación).
4. **Comprobación:** autor y asistente en la galería, o se pide a OpenClaw revisar y corregir.
5. **Clips:** OpenClaw en VideoExpress, uno a uno (2–5 min cada uno; unas 2 a 4 h, sin repeticiones), y otra comprobación.
El estado por toma en `tomas.csv` permite reanudar. El cerebro de OpenClaw también consume la clave de Google
mientras no se cambie a un modelo gratuito.

## Resultado de la primera prueba (2026-12-03)
- OpenClaw (extensión de Chrome copiada de la instalación, perfil aparte, «Selected tabs») sí subió archivos, llenó el
  formulario y generó en Artistly.
- Detenido por gasto: ~10.7 min, 3 intentos de la toma 25 y 1 enviado de la 26; `tomas.csv` sin actualizar.
- Costo del cerebro (gemini-3.7-flash): al menos 6.06 MXN (11.08 → 17.14; puede haber cargos por registrar).
- Reintentó 3 veces con el mismo prompt: salieron casi iguales. Un reintento debe cambiar el prompt.
- La vista 13 se ve casi de perfil: no sirve para pedir «de espaldas».
- Pendiente de decidir: guion de pasos fijos sin modelo (recomendado) o cerebro gratuito de OpenRouter.
- Saldo posterior: 25.62 MXN (14.54 más que antes de la prueba; la facturación llega con retraso).
- Modelo gratuito `openrouter/google/gemma-4-31b-it:free` (2026-12-03): 12 consultas, todas 429; ninguna acción.
  El de NVIDIA no se llegó a probar. La sesión registra ~26 mil tokens de contexto antes de empezar a trabajar.
- 2026-12-03: gateway detenido y tarea programada «OpenClaw Gateway…» deshabilitada (pedido del autor); revisar tras actualizar o correr clawctl setup. Pendiente: probar NVIDIA, cuando el gasto de Google esté fijo y sin que pueda cobrarle.
