#!/usr/bin/env bash
# Rebuilds the cartoon: voices -> timeline -> soundtrack -> one clip per scene -> mp4. Needs node, python3, ffmpeg.
# SKIP_TTS=1 reuses the voices in $BUILD/voice.  ONLY="cat turkey" re-renders just those scenes (their length must not have changed).
set -euo pipefail; cd "$(dirname "$0")"
export BUILD=${BUILD:-build}; OUT=${OUT:-a-very-stupid-christmas-16x9.mp4}; J=${JOBS:-4}; mkdir -p "$BUILD/voice" "$BUILD/seg"
[ -d node_modules ] || npm install
PY=${PY:-$BUILD/venv/bin/python}
[ -x "$PY" ] || { python3 -m venv "$BUILD/venv"; "$PY" -m pip install -q kokoro-onnx soundfile scipy pyworld tokenizers faster-whisper; }
if [ -z "${SKIP_TTS:-}" ]; then
  M=${MODELS:-$BUILD/models}; mkdir -p "$M"
  [ -s "$M/kokoro.onnx" ] || curl -fL -o "$M/kokoro.onnx" https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX/resolve/main/onnx/model.onnx
  [ -s "$M/voices.bin" ] || curl -fL -o "$M/voices.bin" https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
  CB=${CHATTERBOX:-$M/cb}; WH=${WHISPER:-$M/wh}; mkdir -p "$CB" "$WH"; HF=https://huggingface.co
  for f in onnx/{conditional_decoder,embed_tokens,language_model_q4,speech_encoder}.onnx{,_data} tokenizer.json; do [ -s "$CB/${f##*/}" ] || curl -fL -o "$CB/${f##*/}" $HF/onnx-community/chatterbox-ONNX/resolve/main/$f; done
  for f in config.json tokenizer.json vocabulary.txt model.bin; do [ -s "$WH/$f" ] || curl -fL -o "$WH/$f" $HF/Systran/faster-whisper-base.en/resolve/main/$f; done
  "$PY" src/tts.py "$M/kokoro.onnx" "$M/voices.bin" "$BUILD/voice" sing
  "$PY" src/act.py ref "$M/kokoro.onnx" "$M/voices.bin" "$BUILD/voice"
  "$PY" src/act.py act "$CB" "$WH" "$BUILD/voice"   # slow on CPU (10+ min); unchanged lines are reused
  "$PY" src/tts.py - - "$BUILD/voice" merge
fi
node src/timeline.js "$BUILD/voice/voices.json" "$BUILD/timeline.json"
"$PY" src/mix.py "$BUILD/timeline.json" "$BUILD/voice" "$BUILD/mix.wav" & MIX=$!
q() { node -e "const s=JSON.parse(require('fs').readFileSync('$BUILD/timeline.json')).scenes;$1"; }
q "for(const x of s)console.log(\"file '\"+x.name+\".mp4'\")" > "$BUILD/seg/list.txt"
{ if [ -n "${ONLY:-}" ]; then printf '%s\n' $ONLY; else q "s.sort((a,b)=>(b.t1-b.t0)-(a.t1-a.t0)).forEach(x=>console.log(x.name))"; fi; } \
  | xargs -P "$J" -I{} node src/render.js "$BUILD/voice/voices.json" clip {} "$BUILD/seg/{}.mp4"
wait $MIX
ffmpeg -y -loglevel error -f concat -safe 0 -i "$BUILD/seg/list.txt" -i "$BUILD/mix.wav" -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$OUT"; ls -la "$OUT"
