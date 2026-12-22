#!/bin/bash
# Render one frame range of a film to out/<film>/patch/<a-b>.mp4: tools/patch_render.sh <film> <a-b>
# One browser draws on one core, so run several of these side by side (e.g. xargs -P 4).
film=$1; r=$2; B=${BUILD:-build_check}; o=out/$film/patch/$r; mkdir -p out/$film/patch
for try in 1 2; do
  npx remotion render $B F-$film ${o}_tmp.mp4 --frames=$r --muted --scale=1 --concurrency=1 --gl=angle --timeout=240000 --chrome-mode=chrome-for-testing --browser-executable=/usr/bin/google-chrome --log=error && mv ${o}_tmp.mp4 $o.mp4 && echo DONE $film $r && exit 0
done
echo FAILED $film $r; exit 1
