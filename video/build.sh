#!/bin/bash
# ./build.sh [giọng] : script.json -> khong-ngu.mp4 + khong-ngu-shorts.mp4   (PYTHON = python có vieneu, tokenizers<0.23, scipy)
set -e; cd "$(dirname "$0")"; PY=${PYTHON:-python3}; T=$(mktemp -d)
# VOICE_DIR = dùng lại các file wav đã có (hoặc giọng tự thu 00.wav, 01.wav, ...)
D=${VOICE_DIR:-$T/voice}; [ -n "$VOICE_DIR" ] || $PY tts.py "${1:-Phạm Tuyên}" $D; $PY mix.py $D $T/mix.wav
N=$($PY -c "import json;print(int(json.load(open('timeline.json'))['total']*30))"); J=4; pids=()
for i in $(seq 0 $((J-1))); do node render.js seg $((N*i/J)) $((N*(i+1)/J)) $T/$i.mp4 & pids+=($!); echo "file '$T/$i.mp4'" >> $T/list; done
for p in "${pids[@]}"; do wait $p; done
ffmpeg -y -loglevel error -f concat -safe 0 -i $T/list -i $T/mix.wav -c:v copy -af loudnorm=I=-15:TP=-2,aresample=192000,alimiter=limit=0.75:level=0 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart khong-ngu.mp4
# vertical version for Shorts: same audio, own layout + burned-in captions
rm $T/list; pids=()
for i in $(seq 0 $((J-1))); do VERTICAL=1 node render.js seg $((N*i/J)) $((N*(i+1)/J)) $T/v$i.mp4 & pids+=($!); echo "file '$T/v$i.mp4'" >> $T/list; done
for p in "${pids[@]}"; do wait $p; done
ffmpeg -y -loglevel error -f concat -safe 0 -i $T/list -i khong-ngu.mp4 -map 0:v -map 1:a -c copy -movflags +faststart khong-ngu-shorts.mp4
rm -rf $T
