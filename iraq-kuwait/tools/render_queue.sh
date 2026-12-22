#!/bin/bash
# Render several films one after another (each uses the whole machine): tools/render_queue.sh <film> [<film> ...]
# Each film logs to out/<film>_run.log; out/queue.log records when each one starts and ends.
for f in "$@"; do
  grep -q "^FINISHED" "out/${f}_run.log" 2>/dev/null && continue # done in an earlier run
  echo "$(date -u +%H:%M) start $f" >> out/queue.log
  tools/render_film.sh "$f" 4 > "out/${f}_run.log" 2>&1
  echo "$(date -u +%H:%M) end $f" >> out/queue.log
done
echo "$(date -u +%H:%M) QUEUE DONE" >> out/queue.log
