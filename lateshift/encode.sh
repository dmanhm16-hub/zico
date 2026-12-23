#!/bin/sh
# encode.sh <framesDir> <wav> <out.mp4>
ffmpeg -v error -y -framerate 30 -i "$1/%05d.jpg" -i "$2" -c:v libx264 -preset medium -crf 16 -maxrate 24M -bufsize 48M -pix_fmt yuv420p -color_range tv -vf "scale=in_range=pc:out_range=tv" -c:a aac -b:a 320k -af "volume=-2.2dB,aresample=192000,alimiter=limit=0.6:attack=2:release=60:level=disabled,lowpass=f=17000,aresample=48000" -movflags +faststart -shortest "$3"
