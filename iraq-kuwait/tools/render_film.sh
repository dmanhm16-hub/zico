#!/bin/bash
# Render a film in parallel frame ranges (one GPU process each): tools/render_film.sh <film> <a-b> <c-d> ...
# Chunks go to out/<film>/chunks/c<i>.mp4; join them with tools/finish_film.sh.
film=$1; shift
mkdir -p out/$film/chunks && rm -f out/$film/chunks/*
i=0
for r in "$@"; do
  i=$((i+1))
  nohup npx remotion render build F-$film out/$film/chunks/c$i.mp4 --frames=$r --muted --scale=1 --concurrency=1 --gl=angle --timeout=240000 --chrome-mode=chrome-for-testing --browser-executable=/usr/bin/google-chrome --log=error > out/$film/chunks/c$i.log 2>&1 &
done
wait
echo done
