#!/bin/bash
# Usage: ./build.sh [en|vi]   -> output/the-leap-<lang>.mp4
set -e; cd "$(dirname "$0")"; L=${1:-en}; mkdir -p build output; export SC=${SC:-1.3333333333} FPS=${FPS:-60} CRF=${CRF:-22}; TOTAL=$((FPS*528/10)); J=$(nproc); N=$((J*4)) # small chunks keep every core busy
[ -f build/music.wav ] || python3 src/music.py build/music.wav
seq 0 $((N-1)) | xargs -P "$J" -I{} bash -c 'i={}; node src/render.js '"$L"' $((i*'"$TOTAL/$N"')) $(((i+1)*'"$TOTAL/$N"')) build/'"$L"'_$(printf %02d $i).mp4'
for i in $(seq -f %02g 0 $((N-1))); do echo "file '${L}_$i.mp4'"; done > build/$L.txt
ffmpeg -v error -y -f concat -safe 0 -i build/$L.txt -i build/music.wav -c:v copy -af 'loudnorm=I=-14:TP=-3:LRA=11,aresample=192000,alimiter=limit=0.70:level=false:attack=2:release=60,aresample=48000' -c:a aac -b:a 256k -movflags +faststart -shortest output/the-leap-$L.mp4
