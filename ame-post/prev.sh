#!/bin/bash
# prev.sh <ep> <work> <out-prefix> [shots…] : contact sheets of every shot (start of each line or 45 %), 9 per sheet, 2 processes
export EP=$PWD/$1 WORK=$2; O=$3; shift 3
L=$(node -e "const T=JSON.parse(require('fs').readFileSync(process.env.WORK+'/timeline.json'));const a=process.argv.slice(1);const o=[];for(const s of T.shots){if(a.length&&!a.includes(s.id))continue;if(a.length)s.lines.forEach(l=>o.push(s.id+':'+((l.a+l.b)/2/s.d).toFixed(3)));else o.push(s.id+':'+(s.lines.length?((s.lines[s.lines.length-1].a+s.lines[s.lines.length-1].b)/2/s.d).toFixed(3):.5));}console.log(o.join('\n'))" -- "$@")
echo "$L" | split -l 9 - $O.part.; ls $O.part.* | xargs -P 2 -I{} sh -c 'node render/render.js sheet {}.jpg $(paste -sd, {})'; ls $O.part.*.jpg
