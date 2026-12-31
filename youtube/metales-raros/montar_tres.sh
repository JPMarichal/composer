#!/bin/sh
# Ciclos y videos de las tres cámaras piloto. Uso: sh montar_tres.sh
cd "$(dirname "$0")"
d=/p/Canciones/video/metales-raros/clips
a=P:/Canciones/audio/bksuno/_Rare_Metals
[ -f $d/ciclos/cerium_bucle.mp4 ] || python bucle.py $d/animaciones/cerium_videoexpress.mp4 $d/ciclos/cerium_bucle.mp4 2 --vaiven || exit 1
[ -f $d/ciclos/europium_bucle.mp4 ] || python bucle.py $d/animaciones/europium_videoexpress.mp4 $d/ciclos/europium_bucle.mp4 2 --vaiven || exit 1
for x in "cerium Cerium 1 Cerio_a49883c1 cerium" "europium Europium 6 Europio_5d0b05c8 europium" "gallium Gallium 7 Galio_bd636760 gallium"; do
  set -- $x
  timeout 2400 python montar.py $d/ciclos/$5_bucle.mp4 $a/$4.wav $2 $3 $d/videos/$1_v1.mp4 && ffmpeg -v error -i $d/videos/$1_v1.mp4 -f null - && echo "VERIFICADO $1" || echo "FALLO $1"
done
