#!/bin/bash
# Large stills side by side: ./look.sh name t1,t2,t3 [out]   -> build/look/<out|name>.png
cd "$(dirname "$0")"; mkdir -p build/look; d=build/look/$1_d; rm -rf $d; node src/render_short.js $1 still $2 $d | awk '{s+=$3;n++} END{print "ms per frame",s/n}'; ffmpeg -v error -y -pattern_type glob -i "$d/*.jpg" -vf "scale=480:-1,tile=$(ls $d | wc -l)x1" -frames:v 1 build/look/${3:-$1}.png
