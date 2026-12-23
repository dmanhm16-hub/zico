#!/bin/bash
# Tập 1: ./build.sh [giọng]                          -> khong-ngu.mp4 + khong-ngu-shorts.mp4
# Tập 2: EP=tap2 NAME=mi-tom ./build.sh [giọng]      -> tap2/mi-tom.mp4 + tap2/mi-tom-shorts.mp4
# PYTHON = python có vieneu, tokenizers<0.23, scipy.  VOICE_DIR = thư mục wav có sẵn (00.wav, 01.wav, ...), khỏi tạo giọng
set -e; R=$(cd "$(dirname "$0")" && pwd); export EP=${EP:-.}; NAME=${NAME:-khong-ngu}
[ -z "$VOICE_DIR" ] || VOICE_DIR=$(cd "$VOICE_DIR" && pwd)
cd "$R/$EP"; PY=${PYTHON:-python3}; T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
D=${VOICE_DIR:-$T/voice}; [ -n "$VOICE_DIR" ] || $PY "$R/tts.py" "${1:-Mạnh Dũng}" $D; $PY "$R/mix.py" $D $T/mix.wav
N=$($PY -c "import json;print(int(json.load(open('timeline.json'))['total']*30))"); J=4
frames(){ # frames <0|1 vertical> <prefix>: render in J parallel parts
  local pids=() i; for i in $(seq 0 $((J-1))); do VERTICAL=$1 node "$R/render.js" seg $((N*i/J)) $((N*(i+1)/J)) $T/$2$i.mp4 & pids+=($!); echo "file '$T/$2$i.mp4'" >> $T/$2.txt; done
  for i in "${pids[@]}"; do wait $i; done; }
frames 0 h
ffmpeg -y -loglevel error -f concat -safe 0 -i $T/h.txt -i $T/mix.wav -c:v copy -af loudnorm=I=-15:TP=-2,aresample=192000,alimiter=limit=0.75:level=0 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart $NAME.mp4
# vertical version: same audio, own layout + burned-in captions
frames 1 v
ffmpeg -y -loglevel error -f concat -safe 0 -i $T/v.txt -i $NAME.mp4 -map 0:v -map 1:a -c copy -movflags +faststart $NAME-shorts.mp4
