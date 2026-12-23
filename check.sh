#!/bin/bash
# Verify finished shorts: format, length, loudness, dark/frozen stretches and a contact sheet over the whole film: ./check.sh name ...
cd "$(dirname "$0")"; mkdir -p build/check
one() { f=output/shorts/$1.mp4; i=$(ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate:format=duration,size -of csv=p=0 "$f" | tr '\n' ' '); l=$(ffmpeg -hide_banner -nostats -i "$f" -vn -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +(I|Peak):" | tail -2 | tr -s ' ' | tr '\n' ' '); d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f"); z=$(ffmpeg -hide_banner -nostats -i "$f" -an -vf "fps=10,scale=180:-1,blackdetect=d=.4:pix_th=.06,freezedetect=n=.0005:d=.6" -f null - 2>&1 | grep -cE "black_start|freeze_start"); ffmpeg -v error -y -i "$f" -an -vf "fps=20/$d,scale=200:-1,tile=20x1" -frames:v 1 build/check/$1.png; echo "$1 | $i| $l| black/freeze: $z"; }
export -f one; printf '%s\n' "$@" | xargs -P 2 -I{} bash -c 'one {}'
