#!/bin/bash
# Render several shorts one after another, from a snapshot of src so editing can go on: ./batch.sh name name ...
exec 9>"$(dirname "$0")/build/render.lock"; while pgrep -f "bash ./batch.sh" >/dev/null; do sleep 2; done
R="$(cd "$(dirname "$0")" && pwd)"; S="$R/build/snap_$$"; mkdir -p "$S" "$R/output/shorts"; cp -r "$R/src" "$R/build_short.sh" "$R/package.json" "$S"; ln -s "$R/node_modules" "$S/node_modules"; ln -s "$R/output" "$S/output"
flock 9; for n in "$@"; do s=$(date +%s); "$S/build_short.sh" $n && echo "$n ok $(( $(date +%s)-s ))s $(du -h "$R/output/shorts/$n.mp4" | cut -f1)" || echo "$n FAILED"; done
rm -rf "$S"
