# Estudio: qué delegar de un video a un agente 24/7

Fecha: 2026-12-02. Solo estudio. Complementa `007-estudio-delegacion-publicaciones.md`.
Base: `skills/youtube-animado/` (SKILL.md, lecciones, checklists) y cuatro videos hechos.

## Conclusión

El agente rinde en la **parte larga y repetitiva**: generar, animar, descargar, revisar, montar y respaldar. El autor
conserva el sentido, el estilo, la aprobación del video y la publicación. El agente no debería tener acceso a YouTube.

## Muse u OpenClaw

| | Muse (Meta) | OpenClaw en VPS |
|---|---|---|
| Disponibilidad | [El anuncio](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/) menciona EE. UU. (y una noticia ligada, Singapur); **no México** | Se instala donde se quiera |
| Entorno | Máquina virtual de Meta con navegador propio | Servidor propio; [navegador aislado](https://docs.openclaw.ai/tools/browser), sin pantalla por defecto |
| Inicio de sesión y códigos | Almacén de credenciales | El autor toma el control del navegador, entra y lo devuelve |
| Correr scripts propios, ffmpeg, archivos grandes | **No documentado** en el anuncio | Es un servidor: viable (sin probar) |
| Mantenimiento y seguridad | De Meta | Nuestro |

**Actualización (2026-12-02):** el autor confirma que Muse sí funciona en México; la fila de disponibilidad refleja
solo lo que dice el anuncio.

**Recomendación:** probar OpenClaw, primero en el equipo local (instalado desde Microsoft Store y preparado con
`clawctl setup` el 2026-12-02; falta `openclaw onboard`) y después en VPS.

## Reparto por etapa

| Etapa | Agente | Autor | Nivel |
|---|---|---|---|
| 1 Inicio | Transcribe, alinea, prepara preguntas | Sentido, origen, corrige letra | Parcial |
| 2 Guion | Borrador de reglas visuales, personajes y tomas | **Aprueba** | Borrador |
| 3 Estilo | 3 imágenes y 2 clips, opciones A/B | **Elige** | Ejecuta y espera |
| 4 Imágenes | Genera en Artistly, descarta defectos, arma hojas de contacto | Revisa hojas | Alto |
| 5 Clips | Cola de VideoExpress uno a uno, descarga, empareja, revisa, reintenta | Revisa los dudosos | **El mejor candidato** |
| 6 Portada y planos | Opciones de portada, tarjeta, `proyecto.json` | Elige portada | Alto |
| 7 Montaje | ffmpeg, vista previa 720p, checklist automático | **Ve con sonido y aprueba** | Alto |
| 8a Respaldo, ficha, idiomas | Respalda, redacta ficha y subtítulos | Revisa | Alto |
| 8b Publicar | **Nada** | Con el asistente o a mano | No delegar |

Un clip tarda 2 a 5 minutos y va de uno en uno: 50 clips son de 2 a 4 horas, más reintentos. Es trabajo de noche.

## Autonomía entre aprobaciones

Cuatro paradas, con aviso al teléfono: **guion → estilo → hojas de imágenes y clips dudosos → video final**.
Entre paradas el agente trabaja solo, con estos topes:

- Máximo 3 intentos por toma; después usa el cuadro fijo o pregunta.
- No compra, no cambia de plan, no borra en las galerías ni en `P:` (el botón de borrar está junto al de descargar).
- Todo privado; revisar «galería pública» y 16:9 en **cada** formulario.
- No marca puntos del checklist sin haber mirado, ni registra aprobaciones que no dio el autor.
- Lleva un estado por toma (pendiente, generada, descargada, revisada) para reanudar sin duplicar.

## Accesos mínimos

| Dar | No dar |
|---|---|
| Artistly y VideoExpress (sesión en su navegador) | YouTube, Google, correo, WhatsApp |
| Carpeta de un video, con audio y letra | Todo `P:`, `.env`, Notion, Spotify, distribuidoras |
| Copia de los scripts de video | Permiso de `push` al repositorio |
| Un canal de avisos | Medios de pago, contraseñas escritas en archivos |

## Lo que hay que adaptar para un VPS

Nada de esto está probado:

- Los scripts y recetas nacieron en Windows con PowerShell. Revisar rutas, fuentes de portada y versión de ffmpeg.
- Los enlaces de carpeta a `P:` no existen en Linux: usar una carpeta de trabajo y sincronizar con pCloud.
- Los selectores y trucos de ambos sitios están escritos como lecciones, no como programa. Cualquier rediseño los rompe.
- Sin GPU: la transcripción será más lenta (ya no estorba al navegador del autor). DaVinci Resolve queda fuera.
- Hace falta un modelo con visión para revisar imágenes y clips; su consumo es el costo principal a medir.

## Riesgos

| Riesgo | Mitigación |
|---|---|
| El control de calidad es lo débil: caras que cambian, fundidos, manos, ropa que se deforma | Hojas de contacto y revisión humana; medir cuántos defectos se le escapan |
| Sesión caducada o código de verificación a media noche | Avisar, pausar y reanudar |
| Servidor mal protegido con sesiones abiertas | Usuario sin privilegios, acceso por red privada, panel sin exponer, actualizaciones |
| Instrucciones maliciosas en páginas o extensiones de terceros | Sin extensiones ajenas; lista de sitios permitidos |
| Cambio de términos o límites de uso de los servicios | Según las notas del proyecto, hoy permiten automatizar; revisar periódicamente. No se verificó hoy |
| Clips que caducan (50 días) | Descargar y verificar el mismo día |

**Contradicción por corregir:** `SKILL.md` dice arriba que los términos permiten automatizar, pero en la sección de
clips y en «Abierto» de las lecciones sigue pendiente revisarlo.

## Prueba piloto

Con una canción sin fecha de estreno:

1. **Solo clips:** imágenes ya aprobadas, el agente anima y descarga 10 tomas.
2. **Clips completos y montaje.**
3. **Imágenes**, solo si lo anterior salió bien.

Medir: tomas aceptadas a la primera, defectos no detectados, intervenciones pedidas, horas del autor y costo del
agente y del VPS. Seguir si el tiempo del autor baja claramente frente a las 5 o 6 horas que tomó cada uno de los
videos segundo y tercero.
