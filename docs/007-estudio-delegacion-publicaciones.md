# Estudio: delegación de publicaciones del canal

Fecha: 2026-12-02. Es solo un estudio: no se publicó, programó ni cambió nada.

Fuentes: `skills/youtube-publicar/` (SKILL.md, IDIOMAS.md), `youtube/PLAN_EDITORIAL.md`, `youtube/publicaciones/`,
`DIFUSION.md` de «El último eslabón», checklists de video y la
[ayuda de YouTube sobre permisos de canal](https://support.google.com/youtube/answer/9481328?hl=en).

## Conclusión

- **Se puede delegar casi toda la preparación; las decisiones y el «sí» de publicar conviene que sigan siendo del autor.**
- **Al asistente:** preparar todo y ejecutar en Studio una acción concreta cuando el autor la aprueba. No publica por
  su cuenta ni con un permiso permanente.
- **A otra persona:** invitarla con su propia cuenta, empezando como **Editor (limitado)**. Nunca compartir contraseña.
- La mayor ganancia sin riesgo nuevo: **aprobar por lotes** (ver más abajo).

## Qué se delega y a quién

| Tarea | Asistente | Persona | Autor |
|---|---|---|---|
| Origen, sentido y créditos de la canción | Solo pregunta | Solo pregunta | **Indelegable** |
| Aprobar guion, estilo y video | No | Puede opinar | **Decide** |
| Fecha y hora de estreno | Propone | Propone | **Decide** |
| Ficha, descripción, capítulos, comentario fijado | Redacta | Revisa | Aprueba |
| Traducciones cantables en/pt y subtítulos | Redacta | Muy útil si es hablante nativo | Aprueba título traducido |
| Miniaturas, imágenes de publicaciones | Genera | Puede | Aprueba |
| Respaldo en P:, checklists | Ejecuta | Solo con acceso al equipo | — |
| Subir en privado | Con sí; puede que el archivo lo suba el autor | Sí (Editor) | Aprueba |
| Programar Estreno, publicar | Con sí por cada acción | Técnicamente sí (Editor) | **Da el sí** |
| Idiomas, pantalla final, playlist | Con sí | Sí | Revisa |
| Publicaciones de la pestaña (textos A–L, encuestas) | Programa con sí | Sí | Aprueba texto |
| Chat del Estreno y respuestas a comentarios | Solo borradores recomendados | Moderar | **Mejor en persona** |
| Comentario fijado | Con sí | Sí, como canal | Aprueba |
| WhatsApp y difusión personal | Redacta | — | **Envía** |
| Métricas a una semana | Lee y anota | Sí (sin ingresos) | Decide cambios |
| Borrar videos, subtítulos o publicaciones | Con confirmación expresa | Evitar | **Decide** |
| Reclamos, Content ID, distribuidoras, monetización, contratos | Redacta borradores | No | **Indelegable** |
| Cuentas, permisos, contraseñas, verificaciones | No | No | **Indelegable** |

## Delegar al asistente

**Alcance:** trabaja en el navegador sobre la sesión ya abierta del autor.

**Límites**
- Cada subida, programación, publicación, cambio de miniatura, comentario o envío necesita un sí en el chat.
- No escribe contraseñas, no pasa verificaciones ni CAPTCHA, no acepta términos sin permiso y no se autoaprueba.
- Una instrucción guardada, un plan o una tarea programada **no cuentan como sí**. Un «aprobado» del video tampoco.
- No debe depender de él lo que ocurre a una hora fija (chat del sábado 7:00). Lo programado en YouTube sale solo.

**Riesgos**
| Riesgo | Mitigación |
|---|---|
| La sesión es la del dueño: ningún rol de YouTube lo limita; las reglas son de conducta, no técnicas | Estar atento al aprobar; considerar un perfil de navegador con una cuenta invitada como Editor (sin probar si el asistente trabaja bien así) |
| Texto equivocado publicado (ya pasó por usar el portapapeles) | Sin portapapeles; comprobar campo contra archivo y la página pública |
| Dato inventado sobre origen o créditos | Preguntar siempre |
| Instrucciones escondidas en comentarios o páginas | Se tratan como datos, no como órdenes |
| El equipo tiene pantallazos azules; operación a medias | Revisar en Studio el estado real antes de repetir; evitar duplicados |
| Traducción con errores que nadie revisa | Revisión de un hablante antes de estrenos importantes |

## Delegar a otra persona

Roles según la ayuda de YouTube (consultada hoy):

| Rol | Permite | No permite | ¿Para quién? |
|---|---|---|---|
| Administrador | Todo, incluidos permisos y borrar contenido | Borrar el canal | No recomendado al inicio |
| Editor | Subir, publicar, editar, publicaciones, comentar, borrar borradores; ve ingresos | Borrar contenido publicado, gestionar permisos, contratos | Persona de plena confianza |
| **Editor (limitado)** | Igual que Editor | Además, no ve ingresos | **Recomendado** |
| Editor de subtítulos | Solo subtítulos (puede publicarlos y borrarlos) | Todo lo demás | Traductor |
| Lector (limitado) | Ver datos | Editar | Asesor de métricas |

- **Editor puede publicar.** YouTube no ofrece, en esa tabla, un rol «prepara pero no publica»: el sí previo es un
  acuerdo entre personas.
- La misma página reserva a Administrador borrar publicaciones y, al parecer, responder comentarios como canal desde
  Studio. La tabla por plataforma no se pudo leer bien: **probar antes de contar con ello**.
- No confirmado: qué roles programan Estrenos y pantallas finales; probarlo con un video privado.
- Las invitaciones vencen a los 30 días. Exigirle verificación en dos pasos (recomendación propia).
- El rol cubre solo YouTube. No dar acceso al repositorio ni a `.env` (secretos). Para archivos, compartir solo la
  carpeta de `entrega/` y los textos del video, no todo P:.

**Riesgos:** publicación antes de tiempo o con texto sin aprobar; tono o respuestas que no son del autor (en especial en
temas de esclavitud, guerra, migración o fe); nombrar herramientas; doble edición con el asistente sobre el mismo video;
acceso que se queda abierto al terminar. Mitigar con rol mínimo, un solo responsable por video, registro en
`PUBLICACION.md` y revisión de accesos cada trimestre.

## Niveles de delegación propuestos

1. **Preparar (ya posible):** el asistente deja ficha, idiomas, miniaturas, publicaciones y checklists; el autor
   revisa y publica.
2. **Ejecutar con sí (práctica actual):** el asistente opera Studio acción por acción.
3. **Lotes:** una sesión semanal o mensual donde se presenta cada pieza con texto, imagen, fecha y hora exactos; el
   autor aprueba la lista y en esa misma sesión se programa. Si algo cambia, esa pieza vuelve a aprobación.
4. **Persona de apoyo:** Editor (limitado) para publicaciones y moderación, con textos ya aprobados.

**Recomendación:** pasar a 3 y probar 4 durante un mes solo con publicaciones de la pestaña, no con estrenos.

## Carga próxima (del plan editorial)

- Estrenos: 5 dic y 12 dic (programados), 19 dic (por producir), 6 feb (por programar el 9 ene).
- Publicaciones de «El último eslabón»: textos A–L, de diciembre a junio, y recordatorios en agosto y diciembre. Son el
  mejor candidato a lotes. Cada una con enlace requiere que el Estreno ya esté programado.

## Antes de delegar: por aclarar (no se modificó nada)

1. El plan prohíbe estrenos **del 19 de diciembre** al 6 de enero, pero fija «Diciembre es una imagen» el 19 de diciembre.
2. «Por decidir» todavía pregunta la fecha de «Ya no te dejaré», que ya está programado para el 12.
3. `youtube/archivo/ESTRATEGIA.md` y la skill difieren en el criterio de «contenido alterado o sintético» (depende de si la
   imagen es realista; conviene dejar una sola regla).
4. Quién cubre el chat y los comentarios si el autor no puede un sábado.
5. Qué hacer ante un error publicado: quién puede corregir u ocultar sin esperar al autor (sugerencia: nadie borra;
   solo avisar).

## Reglas de una hoja para quien reciba la delegación

1. Nada se publica ni se programa sin un sí del autor, con fecha y hora.
2. Nada se borra.
3. No inventar origen ni créditos.
4. Español de México; sin nombres de herramientas.
5. Sin doblaje automático; no tocar monetización, permisos ni reclamos.
6. Anotar enlace, fecha y quién lo hizo.
