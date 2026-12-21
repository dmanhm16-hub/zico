#!/bin/bash
# Make the narration clear and firm: cut rumble and mud, strong presence lift, a touch of harmonic exciter for
# crisp consonants, de-ess, tight compression, then -15 LUFS.   tools/voice_fx.sh <in.wav> <out.mp3>
ffmpeg -y -loglevel error -i "$1" -af "aresample=48000,highpass=f=100,equalizer=f=220:t=q:w=1.0:g=-4,equalizer=f=2500:t=q:w=0.9:g=5,equalizer=f=4500:t=q:w=1.2:g=3,aexciter=amount=2.5:drive=6:freq=3500:ceil=11000,deesser=i=0.4,acompressor=threshold=0.08:ratio=5:attack=3:release=70:makeup=3,alimiter=limit=0.9,loudnorm=I=-15:TP=-1:LRA=5,aresample=44100" -ar 44100 -ac 2 -c:a libmp3lame -b:a 192k "$2"
