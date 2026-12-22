#!/bin/bash
# After the batch 3 queue: re-render the corrected shots of four films, four browsers side by side, and splice them in.
# Safe to run again: pieces that are already complete are reused.
cd "$(dirname "$0")/.."
until grep -q "QUEUE DONE" out/queue.log; do sleep 10; done
export BUILD=build_ck2
[ -f $BUILD/index.html ] || npx remotion bundle src/index.ts --out-dir=$BUILD --log=error || { echo "BUNDLE FAILED"; exit 1; }
declare -A R
R[grenada]="292-411 412-529 792-936 1509-1612"
R[sinoindia]="269-404 405-541 769-890 891-1012 1013-1134 1135-1257"
R[sixday]="259-370 371-481"
R[bangladesh]="611-706 707-801"
for f in grenada sinoindia sixday bangladesh; do for r in ${R[$f]}; do [ -s out/$f/patch/$r.mp4 ] || echo $f $r; done; done | xargs -P 4 -L 1 tools/patch_render.sh
for f in grenada sinoindia sixday bangladesh; do tools/patch_film.sh $f ${R[$f]}; done
echo FIXES DONE
