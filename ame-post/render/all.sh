#!/bin/bash
# all.sh : render every frame, 4 workers, small chunks so an interrupted run can resume
cd "$(dirname "$0")"; mkdir -p $WORK/seg; N=$(node -e "console.log(require('./render').N)"); S=360
seq 0 $S $((N-1)) | xargs -P 4 -I{} bash -c 'f=$WORK/seg/$(printf %06d {}).mp4; [ -s $f ] || { node render.js frames {} $(({}+'$S')) $f.tmp.mp4 && mv $f.tmp.mp4 $f; }'
ls $WORK/seg/*.mp4 | sed "s/.*/file '&'/" > $WORK/seg.txt; ffmpeg -y -loglevel error -f concat -safe 0 -i $WORK/seg.txt -c copy $WORK/video.mp4 && echo done $N
