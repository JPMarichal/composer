#!/bin/bash
# Copia imágenes nuevas a P: y avisa cada 3 (o al terminar). Total esperado: 51 (49 nuevas + 2 reutilizadas).
SRC=/d/myapps/composer/youtube/ya-no-te-dejare/imgs
DST=/p/Canciones/video/ya-no-te-dejare/fotogramas/prueba
TOTAL=51
mkdir -p "$DST"; new=0
while true; do
  for f in "$SRC"/*.png; do
    b=$(basename "$f"); [ -e "$DST/$b" ] && continue
    sz=$(stat -c %s "$f"); [ "$sz" -lt 200000 ] && { echo "NEGRA: $b"; continue; }
    sleep 3; cp "$f" "$DST/$b"; new=$((new+1)); n=$(ls "$DST"/[0-9][0-9]_*.png | wc -l)
    if [ $((new % 3)) -eq 0 ]; then echo "LOTE listo ($n/$TOTAL) en $DST"; fi
  done
  [ $(ls "$DST"/[0-9][0-9]_*.png 2>/dev/null | wc -l) -ge $TOTAL ] && { echo "COMPLETO $TOTAL/$TOTAL"; break; }
  sleep 20
done
