#!/bin/bash
# Render the next N films that have no video yet (default 20): ./queue_next.sh [N].  Run it again to continue.
cd "$(dirname "$0")"; N=${1:-20}; L=()
for n in $(node -e "Promise.all(require('fs').readdirSync('src/films/list').sort().map(f=>import('./src/films/list/'+f))).then(a=>console.log(a.flatMap(m=>Object.keys(m.default)).join(' ')))"); do
  [ -f output/shorts/$n.mp4 ] || L+=($n); [ ${#L[@]} -ge $N ] && break; done
[ ${#L[@]} -gt 0 ] && ./queue.sh "${L[@]}" || echo "nothing left to render"
