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
3. **Fecha:** salvo mejor idea, **viernes a las 18:00 (Ciudad de México)** (decisión del autor, 2026-12-31; antes sábados 7:00: en Studio el
   viernes es el día más fuerte, muestra pequeña, es una señal). Mirar en
   Studio (solo lectura) lo ya programado y proponer el siguiente viernes libre; evitar del 19 de diciembre al 6 de
   enero. La decide el autor.
4. `just video-respaldar <cancion>`.
5. **Studio** (el autor puede subir el archivo; abrirle el editor y continuar): miniatura igual al primer cuadro;
   categoría Música; Español (Latinoamérica); no dirigido a niños; contenido alterado o sintético **sí** si las imágenes
   son realistas; visibilidad privada hasta programar. **Doblaje automático desactivado** (indicación del autor,
   2026-11-30: es para narración, no para canciones): quedó apagado en Configuración → Canal → Configuración avanzada;
   en la pestaña Idiomas del video comprobar que ningún idioma tenga audio doblado publicado.
6. **Pantalla final: nada encima del texto** (indicación del autor, 2026-11-30). No se pueden crear zonas pulsables
   propias ni invisibles sobre la imagen: solo existen los elementos de YouTube, y se ven.
   - **Tarjeta nueva** (`endcard.py` desde el 2026-11-30, aro y marco): elementos **Suscribirse** y **Video** durante
     toda la tarjeta, centrados en sus huecos. Sobre la vista previa del editor (porcentaje del ancho y del alto):
     círculo en 28,5 % × 63,9 % (diámetro 15,4 % del ancho); video en 64,2 % × 63,9 % (32 % del ancho, el tamaño
     inicial). Se arrastran libremente. `endcard.py … --guia vista.png` muestra cómo deben quedar.
   - **Tarjeta antigua** (botón blanco dibujado, videos hasta «Nada se pierde hoy»): video **antes** de que entre la
     tarjeta (desde 20 s antes del final, mínimo 5 s) y Suscribirse durante la tarjeta, abajo a la izquierda.
   - Revisar la vista previa antes de guardar.
7. `just video-check <cancion> publicacion`, enseñar el resumen al autor y, **solo con su sí**, programar el Estreno.
   Registrar sus palabras con `just video-autor <cancion> publicacion si "…"`.
8. Anotar en `PUBLICACION.md` el enlace y la fecha. Ofrecer texto para WhatsApp y publicación de la pestaña
   Publicaciones (`youtube/publicaciones/`).

Guerra, esclavitud o muerte anunciada pueden recibir revisión de anuncios: avisar antes de programar.
