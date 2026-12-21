#!/bin/bash
# Make the narration clearer and firmer: cut rumble and mud, lift presence and air, compress, then -16 LUFS.
#   tools/voice_fx.sh <in.wav> <out.mp3>
ffmpeg -y -loglevel error -i "$1" -af "highpass=f=80,equalizer=f=250:t=q:w=1.2:g=-3,equalizer=f=3200:t=q:w=1.0:g=4,equalizer=f=7500:t=q:w=1.5:g=2,acompressor=threshold=0.1:ratio=4:attack=5:release=90:makeup=2,loudnorm=I=-16:TP=-1.5:LRA=7,aresample=44100" -ar 44100 -ac 2 -c:a libmp3lame -b:a 192k "$2"
