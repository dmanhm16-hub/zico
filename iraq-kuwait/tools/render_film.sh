#!/bin/bash
# Render a film in parallel frame ranges (one GPU process each), then join and mix it.
#   tools/render_film.sh <film> [n=4]     (bundle in build_<film>, chunks in out/<film>/chunks, result out/<film>/<film>.mp4)
# A chunk whose browser crashes (it happens when memory runs short) is rendered again in two halves, up to twice.
film=$1; n=${2:-4}
B=build_$film
rm -rf $B && npx remotion bundle src/index.ts --out-dir=$B --log=error >/dev/null 2>&1 || exit 1
mkdir -p out/$film/chunks && rm -f out/$film/chunks/*
render() { # name range
  npx remotion render $B F-$film out/$film/chunks/$1.mp4 --frames=$2 --muted --scale=1 --concurrency=1 --gl=angle --timeout=240000 --chrome-mode=chrome-for-testing --browser-executable=/usr/bin/google-chrome --log=error > out/$film/chunks/$1.log 2>&1
}
list=()
i=0
for r in $(python3 -I tools/ranges.py $film $n); do i=$((i+1)); list+=("c$i:$r"); render c$i $r & done
wait
for pass in 1 2; do
  new=()
  for e in "${list[@]}"; do
    name=${e%%:*}; r=${e#*:}
    if [ -s out/$film/chunks/$name.mp4 ]; then new+=("$e"); continue; fi
    a=${r%-*}; b=${r#*-}; m=$(( (a + b) / 2 ))
    echo "retry $name $r"
    new+=("${name}a:$a-$m" "${name}b:$((m+1))-$b")
    render ${name}a $a-$m & render ${name}b $((m+1))-$b &
  done
  wait
  list=("${new[@]}")
done
: > out/$film/concat.txt
for e in "${list[@]}"; do
  name=${e%%:*}
  [ -s out/$film/chunks/$name.mp4 ] || { echo "FAILED $name"; exit 1; }
  echo "file 'chunks/$name.mp4'" >> out/$film/concat.txt
done
tools/finish_film.sh $film
