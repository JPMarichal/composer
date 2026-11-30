---
name: youtube-publicar
description: Publicar en el canal de YouTube de Juan Pablo Marichal un video ya aprobado — completar la ficha PUBLICACION.md (origen, descripción, capítulos, créditos), respaldar, subir y programar como Estreno en YouTube Studio, miniatura, contenido sintético, pantalla final, comentario fijado y texto de difusión. Activar cuando se pida publicar, subir, programar, estrenar o promocionar un video del canal, o preguntar en qué fecha conviene.
---

# Publicar un video

Parte de un video con la etapa `entrega` completa (`just video-estado <cancion>`). Rige el estándar de `AGENTS.md`.

## Permisos
Subir, programar, publicar, cambiar miniaturas, comentar y enviar textos requieren cada uno un **sí explícito** del
autor. La aprobación del video no autoriza publicarlo. Nunca escribir contraseñas ni pasar verificaciones.

## Varios idiomas (obligatorio)
Cada video sale en español, inglés y portugués: seguir `skills/youtube-publicar/IDIOMAS.md` antes de programar.

## Pasos
1. **Preguntar al autor** el origen de la canción y los créditos de tonada, voz y arreglo. No inventarlos.
2. Completar `PUBLICACION.md`: título `<Canción> – JPMarichal (Video oficial)`; descripción de 5 partes (hook, tesis,
   simbolismo, «Si alguna vez has…», cierre), máximo 2 párrafos; capítulos desde 0:00; letra completa tal como se
   canta; créditos; aviso de contenido generado con IA; comentario fijado. Español de México, sin nombres de
   herramientas.
3. **Fecha:** mirar en Studio (solo lectura) lo ya programado y proponer una que no compita con otro estreno; evitar
   del 19 de diciembre al 6 de enero; preferir una fecha con sentido para la canción. La decide el autor.
4. `just video-respaldar <cancion>`.
5. **Studio** (el autor puede subir el archivo; abrirle el editor y continuar): miniatura igual al primer cuadro;
   categoría Música; Español (Latinoamérica); no dirigido a niños; contenido alterado o sintético **sí** si las imágenes
   son realistas; visibilidad privada hasta programar.
6. **Pantalla final:** botón de suscripción sobre el de la tarjeta y un video recomendado, sin tapar título ni autoría.
7. `just video-check <cancion> publicacion`, enseñar el resumen al autor y, **solo con su sí**, programar el Estreno.
   Registrar sus palabras con `just video-autor <cancion> publicacion si "…"`.
8. Anotar en `PUBLICACION.md` el enlace y la fecha. Ofrecer texto para WhatsApp y publicación de la pestaña
   Publicaciones (`youtube/publicaciones/`).

Guerra, esclavitud o muerte anunciada pueden recibir revisión de anuncios: avisar antes de programar.
