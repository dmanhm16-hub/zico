#!/bin/sh
# encode.sh <framesDir> <score.wav> <out.mp4>
set -e
mkdir -p "$(dirname "$3")"
ffmpeg -v error -y -framerate 24 -i "$1/%05d.jpg" -i "$2" -af "loudnorm=I=-14:TP=-1.5:LRA=13,aresample=48000,volume=-1.3dB" -vf "scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p" -c:v libx264 -preset faster -crf 20 -maxrate 9M -bufsize 18M -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 320k -shortest -movflags +faststart "$3"
