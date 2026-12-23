#!/bin/bash
# [EP=ep2] ./build.sh [keep-frames] : rebuild one episode (default: episode 1). Use a separate WORK per episode.
# voices -> timeline -> score/mix -> frames -> final mp4
set -e; : "${WORK:?set WORK first}"; cd "$(dirname "$0")"; export EP=$(cd "${EP:-.}" && pwd); OUTD="$EP/output"; NAME=amefuri_yubinkyoku; [ "$EP" = "$PWD" ] || NAME=${NAME}_$(basename "$EP"); PY="$WORK/venv/bin/python"; mkdir -p "$OUTD"
if [ ! -d "$WORK/voice" ] && [ -d "$EP/voice" ]; then mkdir -p "$WORK/voice"; for f in "$EP"/voice/*.flac; do ffmpeg -y -loglevel error -i "$f" "$WORK/voice/$(basename "${f%.flac}").wav"; done; fi   # released takes
[ -d "$WORK/voice" ] || { $PY tts.py "$WORK" ami,amitaro,F1,F2,M1,M2; for i in 0 1 2 3; do $PY check_asr.py "$WORK" $i 4 > "$WORK/asr$i.log" & done; wait; ./retake.sh "$WORK"; $PY pick.py "$WORK"; }
$PY timeline.py "$WORK"; $PY export.py "$WORK"; $PY music.py "$WORK"; $PY mix.py "$WORK"
[ "$1" = "keep-frames" ] || rm -rf "$WORK/seg"
render/all.sh; T="$EP/thumb.js"; [ -f "$T" ] || T=render/thumb.js; node "$T" "$OUTD/thumbnail.jpg"
M=$(ffmpeg -hide_banner -i "$WORK/mix.wav" -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
j(){ echo "$M" | python3 -c "import json,sys;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -y -loglevel error -i "$WORK/video.mp4" -i "$WORK/mix.wav" -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(j input_i):measured_TP=$(j input_tp):measured_LRA=$(j input_lra):measured_thresh=$(j input_thresh):offset=$(j target_offset):linear=true,aresample=48000" -c:a aac -b:a 256k -movflags +faststart -shortest "$OUTD/${NAME}_1080p.mp4"
