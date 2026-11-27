# Formato de `proyecto.json`

Vive en `youtube/<cancion>/proyecto.json`. Las rutas son relativas a esa carpeta (el audio puede ser absoluto).
Ejemplo completo y probado: `youtube/canto-de-sirena/proyecto.json`.

```json
{
 "nombre": "canto_de_sirena",
 "titulo": "Canto de sirena",
 "audio": "P:\\Canciones\\audio\\mp3\\canto de sirena.mp3",
 "fps": 24,
 "fin": 245.0,
 "fundido_salida": 1.0,
 "letra": "letra/canto_de_sirena.es.srt",
 "salida": "entrega",
 "trabajo": "_trabajo",
 "cuadros": [
  {"archivo": "media/t61_final.png", "de": "media/t61.mp4", "donde": "final"}
 ],
 "planos": [
  {"t": 0,      "fuente": "portada/portada.png", "fijo": true},
  {"t": 3.5,    "fuente": "media/t01.jpg", "zoom": [1.0, 1.1]},
  {"t": 20.08,  "fuente": "media/t05.mp4"},
  {"t": 39.8,   "fuente": "media/t11.mp4", "estirar": 2.5},
  {"t": 150.0,  "fuente": "media/t43.mp4", "desde": 1.5},
  {"t": 229.6,  "fuente": "media/t62.jpg", "zoom": [1.1, 1.0], "fundido": 1.0},
  {"t": 231.0,  "fuente": "portada/tarjeta_final.png", "fijo": true, "fundido": 1.0}
 ]
}
```

| Campo del plano | Efecto |
|---|---|
| `t` | segundo en que entra; el plano dura hasta el siguiente (el último, hasta `fin`) |
| (solo `fuente` de video) | el clip tal cual; si el plano es más largo, se sostiene el último cuadro (el script avisa) |
| `desde` | empieza el clip en ese segundo (saltar un arranque deforme) |
| `estirar` | usa solo los primeros N segundos del clip, estirados a la duración del plano (cortar un final deforme) |
| `zoom: [a, b]` | imagen fija con acercamiento o alejamiento; alternar el sentido entre planos vecinos |
| `fijo` | imagen sin movimiento (portada, tarjeta) |
| `fundido` | entra disolviéndose desde el plano anterior, en segundos; sin él, corte directo |

- `cuadros`: imágenes que se extraen de un clip (`"inicio"` o `"final"`). Sostener el final = poner después del clip
  un plano con ese cuadro y `zoom` suave (así se conservó la mirada de la toma 61).
- Opcionales: `fundido_entrada` (fundido desde negro del primer plano; no usar con portada) y
  `estilo_letra` (`{"fuente": "Arial", "tamano": 68, "y": 950}`, que son los valores por defecto).
- `letra`: un `.srt` con los textos y tiempos ya corregidos; es lo que se quema en el video.
