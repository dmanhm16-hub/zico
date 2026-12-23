#!/bin/bash
# Contact sheets of stills for new films: ./prev.sh name ...   (T="..." to choose times)
cd "$(dirname "$0")"; mkdir -p build/prev; export T=${T:-1.5,5,9.5,13.5,16.5,17.2,18.6,21,24.5,28,30,34}
one() { d=build/prev/$1; rm -rf "$d"; node src/render_short.js $1 still $T $d 2>&1 | grep -iE "error|not|undefined" | head -3; ffmpeg -v error -y -pattern_type glob -i "$d/*.jpg" -vf "scale=${WD:-180}:-1,tile=12x1" -frames:v 1 build/prev/$1.png || echo "$1 no sheet"; }
export -f one; export WD; printf '%s\n' "$@" | xargs -P 2 -I{} bash -c 'one {}'
i=""; n=0; for f in "$@"; do i="$i -i build/prev/$f.png"; n=$((n+1)); done; [ $n -gt 1 ] && ffmpeg -v error -y $i -filter_complex vstack=$n build/prev/sheet.png || cp build/prev/$1.png build/prev/sheet.png
