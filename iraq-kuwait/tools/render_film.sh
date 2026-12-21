#!/bin/bash
# Render a film in parallel frame ranges (one GPU process each), then join and mix it.
#   tools/render_film.sh <film> [n=4]     (bundle in build_<film>, chunks in out/<film>/chunks, result out/<film>/<film>.mp4)
film=$1; n=${2:-4}
B=build_$film
rm -rf $B && npx remotion bundle src/index.ts --out-dir=$B --log=error >/dev/null 2>&1 || exit 1
mkdir -p out/$film/chunks && rm -f out/$film/chunks/*
i=0; : > out/$film/concat.txt
for r in $(python3 -I tools/ranges.py $film $n); do
  i=$((i+1))
  echo "file 'chunks/c$i.mp4'" >> out/$film/concat.txt
  npx remotion render $B F-$film out/$film/chunks/c$i.mp4 --frames=$r --muted --scale=1 --concurrency=1 --gl=angle --timeout=240000 --chrome-mode=chrome-for-testing --browser-executable=/usr/bin/google-chrome --log=error > out/$film/chunks/c$i.log 2>&1 &
done
wait
for c in out/$film/chunks/c*.mp4; do :; done
missing=$(grep -o "c[0-9]*.mp4" out/$film/concat.txt | while read c; do [ -s out/$film/chunks/$c ] || echo $c; done)
[ -n "$missing" ] && { echo "FAILED chunks: $missing"; exit 1; }
tools/finish_film.sh $film
