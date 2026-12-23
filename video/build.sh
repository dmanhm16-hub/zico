#!/bin/bash
# ./build.sh <piper-voice.onnx> : script.json -> khong-ngu.mp4   (PYTHON = python có piper-tts, numpy, scipy)
set -e; cd "$(dirname "$0")"; PY=${PYTHON:-python3}; T=$(mktemp -d)
$PY tts.py "$1" $T/voice; $PY mix.py $T/voice $T/mix.wav
N=$($PY -c "import json;print(int(json.load(open('timeline.json'))['total']*30))"); J=4; pids=()
for i in $(seq 0 $((J-1))); do node render.js seg $((N*i/J)) $((N*(i+1)/J)) $T/$i.mp4 & pids+=($!); echo "file '$T/$i.mp4'" >> $T/list; done
for p in "${pids[@]}"; do wait $p; done
ffmpeg -y -loglevel error -f concat -safe 0 -i $T/list -i $T/mix.wav -c:v copy -af loudnorm=I=-15:TP=-2,aresample=192000,alimiter=limit=0.75:level=0 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart khong-ngu.mp4
rm -rf $T
