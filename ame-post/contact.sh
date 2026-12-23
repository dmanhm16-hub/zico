#!/bin/bash
# contact.sh <video> <out.jpg> : 36 stills spread over the film, taken by seeking
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $1); T=$(mktemp -d)
seq 0 35 | xargs -P 4 -I{} sh -c 'ffmpeg -y -loglevel error -ss $(python3 -c "print(($2+.5)*$3/36)") -i $1 -frames:v 1 -vf scale=320:-1 $4/$(printf %02d $2).jpg' _ $1 {} $D $T
ffmpeg -y -loglevel error -i $T/%02d.jpg -vf tile=6x6 -frames:v 1 $2; rm -r $T
