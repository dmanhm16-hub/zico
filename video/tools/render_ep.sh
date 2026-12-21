#!/usr/bin/env bash
# Renders one episode in four parallel frame ranges at 960x540, then joins, upscales and lays the mix on top.
# usage: bash tools/render_ep.sh <episode id, e.g. six_day> <output name>
set -euo pipefail
cd "$(dirname "$0")/.."
id=$1; name=$2; comp="EP-${id//_/-}"; dir="out/ep/$id"
mkdir -p "$dir"
n=$(python3 -c "import json;print(round(json.load(open('out/events.json'))['$id']['len']*30))")
q=$(( (n + 3) / 4 ))
for k in 0 1 2 3; do
  a=$(( k * q )); b=$(( (k + 1) * q - 1 )); (( b > n - 1 )) && b=$(( n - 1 ))
  if [ ! -s "$dir/p$k.mp4" ]; then
    npx remotion render build "$comp" "$dir/p$k.mp4" --frames=$a-$b --scale=0.5 --concurrency=1 --gl=swangle --crf=16 --timeout=240000 \
      --chrome-mode=chrome-for-testing --browser-executable=/opt/pw-browsers/chromium 2>&1 | tr '\r' '\n' > "$dir/p$k.log" &
  fi
done
wait
ls "$dir"/p?.mp4 | sed "s#^$dir/#file '#; s#\$#'#" > "$dir/list.txt"
ffmpeg -v error -y -f concat -safe 0 -i "$dir/list.txt" -c copy "$dir/full_540.mp4"
ffmpeg -v error -y -i "$dir/full_540.mp4" -i "public/ep/$id/mix.wav" \
  -vf "scale=1920:1080:flags=lanczos,unsharp=5:5:0.6" -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p \
  -af "loudnorm=I=-14:TP=-1:LRA=11,aresample=48000" -c:a aac -b:a 192k -map 0:v -map 1:a -shortest -movflags +faststart "out/$name.mp4"
ffmpeg -v error -y -i "out/$name.mp4" -vf "fps=2,scale=320:-1,tile=10x13" -frames:v 1 "$dir/contact.jpg"
ffprobe -v error -show_entries format=duration:stream=codec_name,width,height -of compact "out/$name.mp4"
