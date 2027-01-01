# Fragmentos para Studio (31-dic-2026)

Se ejecutan en la página, con las herramientas del navegador. Los selectores y coordenadas son los de
esa fecha (ventana de 1298×678): comprobar con una captura antes de repetirlos en serie.

## Pantalla final: importar de una pieza modelo

En `studio.youtube.com/video/<ID>/editor`, con esperas de 3 a 10 s entre pasos:
«+» de Pantalla final (712,350) → Aplicar plantilla (772,355) → Importar de otro video (690,158) →
elegir con este código (el buscador no filtra) → Guardar (1182,143). Guardado = aparece «Editar».

```js
const c=[...document.querySelectorAll('ytcp-entity-card')].filter(e=>e.offsetParent)
  .find(e=>/^\s*Cobalt/.test(e.textContent.trim()));   // título de la pieza modelo
c.scrollIntoView({block:'center'}); (c.querySelector('#content,.card')||c).click();
```

## Cambiar el título (página de detalles)

```js
const t=document.querySelector('ytcp-video-metadata-editor #textbox');
t.focus(); document.execCommand('selectAll'); document.execCommand('insertText',false,NUEVO);
await new Promise(r=>setTimeout(r,1200));
document.querySelector('ytcp-button#save').click();   // guardado: el botón queda deshabilitado
```

## Cambiar una traducción ya publicada (`/translations`)

El menú de «Publicada» solo ofrece borrar. Se edita pulsando el nombre del idioma:

```js
const row=[...document.querySelectorAll('ytgn-video-translation-row')].find(r=>/Portugu/.test(r.innerText));
[...row.querySelectorAll('button')].find(b=>b.offsetParent).click();
await new Promise(r=>setTimeout(r,3500));
const t=[...document.querySelectorAll('#textbox')].filter(e=>e.offsetParent)[0];  // título
t.focus(); document.execCommand('selectAll'); document.execCommand('insertText',false,NUEVO);
await new Promise(r=>setTimeout(r,1200));
[...document.querySelectorAll('ytcp-button,button')]
  .find(b=>b.offsetParent&&(b.getAttribute('aria-label')||b.textContent).trim()==='Actualizar').click();
```

Para no repetir el código en cada video: guardarlo como texto en `localStorage` y hacer `eval` tras
cada navegación.

## Comprobar la lista de videos (página Contenido)

```js
const rs=[...document.querySelectorAll('ytcp-video-row')]
  .filter(x=>/Metales Raros/.test(x.querySelector('#video-title').textContent));
JSON.stringify({n:rs.length,
  publicos:rs.filter(x=>/Público/.test(x.querySelector('.tablecell-visibility').innerText)).length,
  avisos:[...new Set(rs.map(x=>x.querySelector('.tablecell-restrictions')?.innerText.trim()))]})
```

## Orden de la playlist (youtube.com/playlist)

```js
[...document.querySelectorAll('ytd-playlist-video-renderer #video-title')].map(e=>e.textContent.trim()).join('\n')
```

## Miniaturas traducidas en serie

1. Inyectar en Studio un `<input type=file multiple>` propio y cargarle las miniaturas con la
   herramienta de subida (máximo 10 MB por llamada: una por idioma).
2. Guardarlas en IndexedDB, para que sobrevivan a la navegación.
3. En cada `/translations`: abrir el idioma, leer el archivo, asignarlo al input de imagen del diálogo
   con `DataTransfer` y disparar `change`; esperar a que «Actualizar» se habilite y pulsarlo.
4. Lanzar sin `await` y leer el resultado después (`window.__r`): una llamada de más de 45 s expira.
   Comprobar antes si ya hay «Borrar», para poder repetir sin duplicar.
5. Al terminar, borrar la base (`indexedDB.deleteDatabase`).
