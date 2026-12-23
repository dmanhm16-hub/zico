#!/bin/bash
# Stand-alone films (src/solo). ./solo.sh name ...  -> output/shorts/<name>.mp4      ./solo.sh -s name t1,t2,... -> build/look/<name>.jpg
cd "$(dirname "$0")"; mkdir -p build/look output/shorts
if [ "$1" = -s ]; then rm -rf "build/st_$2"; node src/solo/run.js $2 still $3 "build/st_$2" >/dev/null || exit 1; n=$(ls "build/st_$2" | wc -l); c=${4:-6}; ffmpeg -v error -y -pattern_type glob -i "build/st_$2/*.jpg" -vf "tile=${c}x$(((n+c-1)/c)):padding=6" -frames:v 1 -q:v 3 "build/look/$2.jpg"; exit; fi
exec 9>build/render.lock; flock 9; export SC=${SC:-1.3333333333} FPS=${FPS:-60}; J=$(nproc); N=$((J*4))
for L in "$@"; do s=$(date +%s); D=$(node src/solo/run.js $L dur); T=$(awk "BEGIN{print int($D*$FPS+.5)}"); python3 src/solo/score.py $L build/$L.wav $D || { echo "$L FAILED (score)"; continue; }
seq 0 $((N-1)) | xargs -P $J -I{} bash -c 'i={}; node src/solo/run.js '"$L"' $((i*'"$T/$N"')) $(((i+1)*'"$T/$N"')) build/'"$L"'_$(printf %02d $i).mp4' || { echo "$L FAILED (picture)"; continue; }
for i in $(seq -f %02g 0 $((N-1))); do echo "file '${L}_$i.mp4'"; done > build/$L.txt
./mux_audio.sh "-f concat -safe 0 -i build/$L.txt" build/$L.wav build/$L.final.mp4 && mv build/$L.final.mp4 output/shorts/$L.mp4 && echo "$L ok $(( $(date +%s)-s ))s $(du -h output/shorts/$L.mp4 | cut -f1)" || echo "$L FAILED (join)"; rm -f build/${L}_[0-9][0-9].mp4; done
