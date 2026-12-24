#!/usr/bin/env bash
# Rebuilds the whole cartoon: voices -> timeline -> soundtrack -> frames -> mp4. Needs node, python3, ffmpeg.
# Usage: ./build.sh            (SKIP_TTS=1 reuses the voices already in $BUILD/voice)
set -euo pipefail; cd "$(dirname "$0")"
BUILD=${BUILD:-build}; OUT=${OUT:-a-very-stupid-christmas.mp4}; J=${JOBS:-4}; mkdir -p "$BUILD/voice" "$BUILD/seg"
[ -d node_modules ] || npm install
if [ -z "${SKIP_TTS:-}" ]; then
  PY=${PY:-$BUILD/venv/bin/python}
  [ -x "$PY" ] || { python3 -m venv "$BUILD/venv"; "$PY" -m pip install -q kokoro-onnx soundfile scipy pyworld; }
  M=${MODELS:-$BUILD/models}; mkdir -p "$M"
  [ -s "$M/kokoro.onnx" ] || curl -fL -o "$M/kokoro.onnx" https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX/resolve/main/onnx/model.onnx
  [ -s "$M/voices.bin" ] || curl -fL -o "$M/voices.bin" https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
  pids=(); for p in 0/3 1/3 2/3 sing; do "$PY" src/tts.py "$M/kokoro.onnx" "$M/voices.bin" "$BUILD/voice" $p & pids+=($!); done; for p in "${pids[@]}"; do wait "$p"; done
  "$PY" src/tts.py - - "$BUILD/voice" merge
fi
PY=${PY:-$BUILD/venv/bin/python}; V="$BUILD/voice/voices.json"
node src/timeline.js "$V" "$BUILD/timeline.json"
F=$(node -p "Math.round(JSON.parse(require('fs').readFileSync('$BUILD/timeline.json')).total*30)")
pids=(); "$PY" src/mix.py "$BUILD/timeline.json" "$BUILD/voice" "$BUILD/mix.wav" & pids+=($!)
: > "$BUILD/seg/list.txt"
for ((i=0;i<J;i++)); do printf "file 's%d.mp4'\n" $i >> "$BUILD/seg/list.txt"; node src/render.js "$V" clip $((F*i/J)) $((F*(i+1)/J)) "$BUILD/seg/s$i.mp4" & pids+=($!); done
for p in "${pids[@]}"; do wait "$p"; done
ffmpeg -y -loglevel error -f concat -safe 0 -i "$BUILD/seg/list.txt" -i "$BUILD/mix.wav" -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$OUT"; ls -la "$OUT"
