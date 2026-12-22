#!/bin/bash
# Render a film in many short frame ranges, n at a time (one browser, one core each), then join and mix it.
#   tools/render_film.sh <film> [n=4]     (bundle in build_<film>, chunks in out/<film>/chunks, result out/<film>/<film>.mp4)
# Safe to run again after an interruption: complete chunks are kept (delete out/<film> to start afresh).
# A chunk whose browser crashes (it happens when memory runs short) is tried up to four times.
film=$1; n=${2:-4}
export film B=build_$film C=out/$film/chunks
mkdir -p $C
if [ ! -f out/$film/ranges.txt ] || [ ! -f $B/index.html ]; then
  rm -rf $B && npx remotion bundle src/index.ts --out-dir=$B --log=error >/dev/null 2>&1 || exit 1
  [ -f out/$film/ranges.txt ] || python3 -I tools/ranges.py $film $((n * 3)) > out/$film/ranges.txt
fi
whole() { # range: is the chunk there with every frame?
  [ -s $C/$1.mp4 ] && [ "$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 $C/$1.mp4 | tr -dc 0-9)" = $(( ${1#*-} - ${1%-*} + 1 )) ]
}
chunk() {
  for try in 1 2 3 4; do
    whole $1 && return 0
    [ $try -gt 1 ] && echo "retry $1"
    npx remotion render $B F-$film $C/$1_tmp.mp4 --frames=$1 --muted --scale=1 --concurrency=1 --gl=angle --timeout=240000 --chrome-mode=chrome-for-testing --browser-executable=/usr/bin/google-chrome --log=error > $C/$1.log 2>&1 && mv $C/$1_tmp.mp4 $C/$1.mp4
  done
  whole $1
}
export -f whole chunk
tr ' ' '\n' < out/$film/ranges.txt | xargs -P $n -I{} bash -c 'chunk {}'
: > out/$film/concat.txt
for r in $(cat out/$film/ranges.txt); do
  whole $r || { echo "FAILED $r"; exit 1; }
  echo "file 'chunks/$r.mp4'" >> out/$film/concat.txt
done
tools/finish_film.sh $film
