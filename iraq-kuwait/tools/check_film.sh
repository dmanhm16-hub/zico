#!/bin/bash
# After a render: decode test, loudness, length, and a contact sheet of every 4 s: tools/check_film.sh <film> -> out/<film>/sheet.jpg
f=$1; m=out/$f/$f.mp4
ffprobe -v error -show_entries format=duration,size -of csv=p=0 $m
echo "decode errors: $(ffmpeg -v error -i $m -f null - 2>&1 | wc -l)"
ffmpeg -hide_banner -nostats -i $m -vn -af ebur128 -f null - 2>&1 | grep "I:" | tail -1
if [ "$(ffprobe -v error -select_streams v -show_entries stream=width -of csv=p=0 $m | tr -dc 0-9)" = 1080 ]; then t="scale=216:-1,tile=9x3"; else t="scale=480:-1,tile=5x5"; fi # vertical films get narrow tiles
ffmpeg -y -loglevel error -i $m -vf "fps=1/3,$t" -frames:v 1 out/$f/sheet.jpg
cat out/${f}_run.log
