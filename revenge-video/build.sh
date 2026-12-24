#!/usr/bin/env bash
# Dựng video: WORK=/thư/mục/tạm ./build.sh <en|vi>    (cần giọng đã xử lý ở $WORK/voice, xem README)
set -euo pipefail
cd "$(dirname "$0")"; L=${1:?en hoặc vi}; : "${WORK:?đặt biến WORK}"; N=${N:-4}; NAME=${NAME:-revenge}; OUT=${OUT:-${PROJ:-.}/output}; mkdir -p "$OUT"
node timeline.js "$L" "$WORK"; python3 audio.py "$L"
if [ -z "${SKIP_VIDEO:-}" ]; then pids=(); for i in $(seq 0 $((N-1))); do node render.js "$L" "$WORK" video "$i" "$N" & pids+=($!); done; for p in "${pids[@]}"; do wait "$p"; done; fi
for i in $(seq 0 $((N-1))); do echo "file '$WORK/$L.part$i.mp4'"; done > "$WORK/$L.txt"
ffmpeg -v error -y -f concat -safe 0 -i "$WORK/$L.txt" -i "$WORK/$L.wav" -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -movflags +faststart -shortest "$OUT/$NAME-$L.mp4"
cp "$WORK/$L.srt" "$OUT/$NAME-$L.srt"; node "${PROJ:-.}/thumb.js" "$L" "$OUT/thumbnail-$L.png"; ls -la "$OUT"
