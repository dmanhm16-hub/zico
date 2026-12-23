#!/bin/bash
# EP=ep3 WORK=... ./voices.sh : record, transcribe, retake weak lines, keep the clearest takes
export EP=$(cd "${EP:-.}" && pwd); W=$WORK; cd "$(dirname "$0")"; PY=$W/venv/bin/python; export THREADS=1
for m in ami,amitaro M1,M2 F1 F2; do $PY tts.py $W $m > $W/tts_$m.log 2>&1 & done; wait
for i in 0 1 2 3; do $PY check_asr.py $W $i 4 > $W/asr$i.log 2>/dev/null & done; wait
./retake.sh $W; $PY pick.py $W > $W/pick.log; $PY timeline.py $W > $W/tl.log; echo ok > $W/voices.done
