#!/bin/bash
# Usage: ./build_short.sh <name>   -> output/shorts/<name>.mp4
set -e; cd "$(dirname "$0")"; L=$1; mkdir -p build output/shorts; export SC=${SC:-1.3333333333} FPS=${FPS:-60} CRF=${CRF:-24}
if [ -f src/shorts/$L.js ]; then BPM=$(grep -o 'bpm = [0-9]*' src/shorts/$L.js | grep -o '[0-9]*'); else BPM=$(node src/films/load.js $L bpm); fi; TOTAL=$((3600*FPS/BPM)); J=$(nproc); N=$((J*4))
python3 src/music_short.py $L build/$L.wav
seq 0 $((N-1)) | xargs -P "$J" -I{} bash -c 'i={}; node src/render_short.js '"$L"' $((i*'"$TOTAL/$N"')) $(((i+1)*'"$TOTAL/$N"')) build/'"$L"'_$(printf %02d $i).mp4'
for i in $(seq -f %02g 0 $((N-1))); do echo "file '${L}_$i.mp4'"; done > build/$L.txt
ffmpeg -v error -y -f concat -safe 0 -i build/$L.txt -i build/$L.wav -c:v copy -af 'loudnorm=I=-14:TP=-3:LRA=11,aresample=192000,alimiter=limit=0.70:level=false:attack=2:release=60,aresample=48000' -c:a aac -b:a 256k -movflags +faststart -shortest build/${L}.final.mp4; mv build/${L}.final.mp4 output/shorts/$L.mp4; rm -f build/${L}_*.mp4
