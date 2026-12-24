#!/bin/bash
# EP=ep3 WORK=... ./voices.sh : record, transcribe, retake weak lines, keep the clearest takes
export EP=$(cd "${EP:-.}" && pwd); W=$WORK; cd "$(dirname "$0")"; PY=$W/venv/bin/python; export THREADS=1
[ -s $W/asr3.log ] || { for m in ami,amitaro M1,M2 F1,F2; do SKIP=1 $PY tts.py $W $m > $W/tts_$m.log 2>&1 & done; wait
grep -l Traceback $W/tts_*.log && exit 1   # a crashed recorder must not pass unnoticed
for i in 0 1 2; do $PY check_asr.py $W $i 3 > $W/asr$i.log 2>/dev/null & done; wait; echo > $W/asr3.log; }
for i in 0 1; do $PY retake.py $W $i 2 > $W/retake$i.log 2> $W/retake$i.err & done; wait
cat $W/retake?.log > $W/pick.log; $PY timeline.py $W > $W/tl.log; echo ok > $W/voices.done
