#!/usr/bin/env bash
# Dựng video: bash build.sh [thư_mục_tạm]  → tri-khon-cua-ta-day.mp4  (cần node, ffmpeg và audio/ đã tạo)
set -e; cd "$(dirname "$0")"; P=${1:-/tmp/tri-khon-parts}; mkdir -p "$P"; N=4; pids=()
for i in $(seq 0 $((N-1))); do node render/render.js part $i $N "$P/p$i.mp4" & pids+=($!); done
for p in "${pids[@]}"; do wait "$p"; done
for i in $(seq 0 $((N-1))); do echo "file '$P/p$i.mp4'"; done > "$P/list.txt"
ffmpeg -y -v error -f concat -safe 0 -i "$P/list.txt" -i audio/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart tri-khon-cua-ta-day.mp4
ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height,r_frame_rate,nb_frames -of compact tri-khon-cua-ta-day.mp4
