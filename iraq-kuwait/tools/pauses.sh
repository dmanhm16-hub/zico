#!/bin/bash
# Clause pauses in a narration: the time each pause ends (speech resumes), for placing cuts.
ffmpeg -hide_banner -i "$1" -af silencedetect=noise=-38dB:d=0.07 -f null - 2>&1 | grep -o 'silence_end: [0-9.]*' | awk '{printf "%.2f ", $2}'; echo
