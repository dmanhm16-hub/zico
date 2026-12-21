#!/usr/bin/env bash
# Joins the rendered parts, upscales 960x540 -> 1920x1080, lays the mix on top, and makes a 2 fps contact sheet.
# usage: bash tools/finish.sh   (from the video folder, after the parts are in out/parts/p0..p3.mp4)
set -euo pipefail
cd "$(dirname "$0")/.."
ls out/parts/p?.mp4 | sed "s#^out/parts/#file '#; s#\$#'#" > out/parts/list.txt
ffmpeg -v error -y -f concat -safe 0 -i out/parts/list.txt -c copy out/kuwait_540.mp4
ffmpeg -v error -y -i out/kuwait_540.mp4 -i public/kuwait_mix.wav \
  -vf "scale=1920:1080:flags=lanczos,unsharp=5:5:0.6" -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p \
  -af "loudnorm=I=-14:TP=-1:LRA=11,aresample=48000" -c:a aac -b:a 192k -map 0:v -map 1:a -shortest -movflags +faststart out/why_iraq_invaded_kuwait.mp4
ffmpeg -v error -y -i out/why_iraq_invaded_kuwait.mp4 -vf "fps=2,scale=320:-1,tile=10x12" -frames:v 1 out/contact.jpg
ffprobe -v error -show_entries format=duration:stream=codec_name,width,height -of compact out/why_iraq_invaded_kuwait.mp4
