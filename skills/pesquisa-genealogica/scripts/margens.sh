#!/bin/bash
# uso: bash margens.sh <pasta com pNNN.jpg> <pasta saida>  -> junta as margens esquerdas (nomes) de 10 páginas por imagem (2 filas de 5)
D=$1; O=$2; mkdir -p "$O"
ls "$D"/p*.jpg | split -l 10 -d -a 3 - "$O/_g_"
for f in "$O"/_g_*; do n=${f##*_g_}; parts=""
 for p in $(cat $f); do b=$(basename $p .jpg); convert $p -resize 1100x -crop 300x1450+40+0 +repage -fill red -pointsize 34 -annotate +5+35 $b "$O/_c_$b.png"; parts="$parts $O/_c_$b.png"; done
 montage $parts -tile 5x -geometry +4+4 "$O/m_$n.jpg" 2>/dev/null
done; rm -f "$O"/_g_* "$O"/_c_*; ls "$O" | wc -l
