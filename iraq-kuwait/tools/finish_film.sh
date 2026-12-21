#!/bin/bash
# Join a film's chunks (out/<film>/concat.txt order) and mix narration, effects and music onto it.
film=$1
ffmpeg -y -loglevel error -f concat -safe 0 -i out/$film/concat.txt -c:v copy -an out/$film/video_only.mp4 || exit 1
python3 -I tools/film_audio.py $film out/$film/video_only.mp4 out/$film/$film.mp4 || exit 1
ffprobe -v error -show_entries format=duration:stream=nb_frames,width,height -of compact out/$film/$film.mp4
echo FINISHED out/$film/$film.mp4
