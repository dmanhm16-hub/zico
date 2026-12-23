#!/bin/bash
# Re-make only the sound of finished shorts (new score file, peak under -1 dBTP), keeping the picture: ./fix_audio.sh name ...
cd "$(dirname "$0")"; mkdir -p build
one() { f=output/shorts/$1.mp4; w=build/fix_$1.wav; python3 src/music_short.py $1 $w >/dev/null && ./mux_audio.sh "-i $f" $w build/fix_$1.mp4 && mv build/fix_$1.mp4 $f && echo "$1 sound redone"; rm -f $w; }
export -f one; printf '%s\n' "$@" | xargs -P 2 -I{} bash -c 'one {}'
