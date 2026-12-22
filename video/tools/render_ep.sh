#!/usr/bin/env bash
# Renders one episode at 960x540 in chunks of about 120 frames, four at a time, retrying a chunk that fails;
# then joins them, upscales to 1080p (1080x1920 for a tall episode) and lays the mix on top.
# usage: bash tools/render_ep.sh <episode id, e.g. six_day> <output name>
set -euo pipefail
cd "$(dirname "$0")/.."
id=$1; name=$2; comp="EP-${id//_/-}"; dir="out/ep/$id"
mkdir -p "$dir"
size=$(python3 -c "import json;print('1080:1920' if json.load(open('out/events.json'))['$id'].get('tall') else '1920:1080')")
n=$(python3 -c "import json;print(round(json.load(open('out/events.json'))['$id']['len']*30))")
chunk() { # <index> <first> <last>
  local f="$dir/c$(printf %02d "$1").mp4"
  for try in 1 2 3; do
    [ -s "$f" ] && return 0
    npx remotion render build "$comp" "$f.tmp.mp4" --frames="$2-$3" --scale=0.5 --concurrency=1 --gl=swangle --crf=16 --timeout=240000 \
      --chrome-mode=chrome-for-testing --browser-executable=/opt/pw-browsers/chromium 2>&1 | tr '\r' '\n' > "$f.log" \
      && [ -s "$f.tmp.mp4" ] && mv "$f.tmp.mp4" "$f"
  done
  [ -s "$f" ]
}
export -f chunk; export dir comp
k=0; jobs=()
for ((a = 0; a < n; a += 120)); do b=$((a + 119)); ((b > n - 1)) && b=$((n - 1)); jobs+=("$k $a $b"); k=$((k + 1)); done
printf '%s\n' "${jobs[@]}" | xargs -P 4 -L 1 bash -c 'chunk "$0" "$1" "$2"'
for ((i = 0; i < k; i++)); do [ -s "$dir/c$(printf %02d $i).mp4" ] || { echo "missing chunk $i" >&2; exit 1; }; done
ls "$dir"/c??.mp4 | sed "s#^$dir/#file '#; s#\$#'#" > "$dir/list.txt"
ffmpeg -v error -y -f concat -safe 0 -i "$dir/list.txt" -c copy "$dir/full_540.mp4"
got=$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 "$dir/full_540.mp4" | tr -dc 0-9)
[ "$got" -eq "$n" ] || { echo "frame count $got, expected $n" >&2; exit 1; }
ffmpeg -v error -y -i "$dir/full_540.mp4" -i "public/ep/$id/mix.wav" \
  -vf "scale=$size:flags=lanczos,unsharp=5:5:0.6" -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p \
  -af "loudnorm=I=-14:TP=-1:LRA=11,aresample=48000" -c:a aac -b:a 192k -map 0:v -map 1:a -shortest -movflags +faststart "out/$name.mp4"
tile=320:-1,tile=10x13; [ "$size" = 1080:1920 ] && tile=180:-1,tile=16x9
ffmpeg -v error -y -i "out/$name.mp4" -vf "fps=2,scale=$tile" "$dir/contact%d.jpg"  # one sheet per 65 s
ffprobe -v error -show_entries format=duration:stream=codec_name,width,height -of compact "out/$name.mp4"
