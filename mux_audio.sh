#!/bin/bash
# Join picture and score, lowering the limiter until the encoded peak is under -1 dBTP: ./mux_audio.sh video-args wav out.mp4
# usage: mux_audio.sh "<ffmpeg input options for the picture>" score.wav out.mp4
lim=0.70; A=$(mktemp --suffix=.m4a)
for k in 1 2 3 4; do
  ffmpeg -v error -y -i "$2" -af "loudnorm=I=-14:TP=-3:LRA=11,aresample=192000,alimiter=limit=$lim:level=false:attack=2:release=60,aresample=48000" -c:a aac -b:a 256k "$A" || exit 1
  p=$(ffmpeg -hide_banner -nostats -i "$A" -af ebur128=peak=true -f null - 2>&1 | awk '/Peak:/{v=$2} END{print v}')
  lim=$(awk -v p="$p" -v l=$lim 'BEGIN{ if (p <= -1) print "ok"; else printf "%.3f", l*10^((-1.6-p)/20) }'); [ "$lim" = ok ] && break
done
ffmpeg -v error -y $1 -i "$A" -map 0:v -map 1:a -c copy -movflags +faststart -shortest "$3"; r=$?; rm -f "$A"; exit $r
