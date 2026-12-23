#!/bin/bash
# retake.sh <work> : re-record weak lines with several seeds, keep the clearest take
W=$1; PY=$W/venv/bin/python
grep -hE "^0\.([0-8][0-9]|9[0-3]) " $W/asr?.log | awk '{print $2}' | sort -u > $W/weak.txt
ids=$(cat $W/weak.txt)
one(){ OUT=take_$1 SEED=$1 THREADS=1 $PY tts.py $W ami,amitaro,F1,F2,M1,M2 $ids >/dev/null 2>&1; OUT=take_$1 $PY check_asr.py $W 0 1 $ids > $W/take_$1.log 2>/dev/null; }
for s in 1 2 3; do one $s & done; wait
for s in 4 5 6; do one $s & done; wait
