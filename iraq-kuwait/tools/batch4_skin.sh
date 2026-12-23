#!/bin/bash
# Re-render the scenes whose characters got corrected skin tones, four browsers side by side, and splice them in.
# A film is spliced as soon as its own pieces are there. Safe to run again: complete pieces are reused.
cd "$(dirname "$0")/.."
export BUILD=build_skin
[ -f $BUILD/index.html ] || npx remotion bundle src/index.ts --out-dir=$BUILD --log=error || { echo "BUNDLE FAILED"; exit 1; }
O="iraq2003 partition47 kargil israel48 desertstorm afghan01"
declare -A R
R[iraq2003]="723-826 827-930 931-1034"
R[partition47]="278-371 372-465 466-560 1107-1191 1192-1277 1278-1377 1378-1478 1653-1768"
R[kargil]="301-400 401-500 501-601 602-695 696-802 803-910 1034-1189 1294-1418 1419-1543 1544-1619 1620-1701 1702-1784 1785-1943"
R[israel48]="351-454 455-559 560-664 843-941 942-1041 1690-1850 1851-1956 1957-2062"
R[desertstorm]="222-332 1344-1447 1539-1672"
R[afghan01]="397-490 491-585 586-689 690-794 795-886 887-979 1746-1849"
for f in $O; do for r in ${R[$f]}; do [ -s out/$f/patch/$r.mp4 ] || echo $f $r; done; done | xargs -r -P 4 -L 1 tools/patch_render.sh & X=$!
for f in $O; do
  [ -f out/$f/patch/SPLICED ] && continue
  for r in ${R[$f]}; do until [ -s out/$f/patch/$r.mp4 ]; do kill -0 $X 2>/dev/null || { [ -s out/$f/patch/$r.mp4 ] && break; echo "MISSING $f $r"; exit 1; }; sleep 5; done; done
  tools/patch_film.sh $f ${R[$f]} && touch out/$f/patch/SPLICED || { echo "PATCH FAILED $f"; exit 1; }
done
wait; echo SKIN DONE
