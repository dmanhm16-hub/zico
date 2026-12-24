#!/bin/sh
# Ghép phim: ghep.sh <thư mục khung> <nhạc.wav> <thư mục lời kể> <thư mục phông> <ra.mp4> [rộng] [crf] [maxrate]
set -e; H=$(cd "$(dirname "$0")" && pwd); A=$(mktemp --suffix=.ass)
python3 -B - "$H" "$3" > "$A" <<'P'
import sys, wave; sys.path.insert(0, sys.argv[1])
from loi_ke import LOI
f = lambda t: '0:%02d:%05.2f' % (t // 60, t % 60)
print('''[Script Info]
PlayResX: 1920
PlayResY: 1080
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV
Style: K,Baloo 2,68,&H00E4F4FF,&H00281C3A,&H80000000,1,1,5,1.5,2,140,140,46
[Events]
Format: Layer,Start,End,Style,Text''')
for k, t, s in LOI:
    w = wave.open(f'{sys.argv[2]}/{k}.wav'); d = w.getnframes() / w.getframerate(); print(f'Dialogue: 0,{f(t - .1)},{f(t + d + .7)},K,{{\\fad(150,200)}}{s}')
P
ffmpeg -v error -y -framerate 12 -i "$1/%04d.png" -i "$2" -filter_complex "[0:v]format=gbrp,split[a][b];[b]curves=all='0/0 0.62/0 1/1',gblur=sigma=22[c];[a][c]blend=all_mode=screen:all_opacity=0.38,eq=saturation=1.12:contrast=1.03:gamma=1.07,vignette=PI/11,scale=${6:-1920}:-2:flags=lanczos,subtitles=$A:fontsdir=$4,format=yuv420p[v]" -map "[v]" -map 1:a -af "volume=-2dB" -r 24 -c:v libx264 -preset slow -crf ${7:-20} ${8:+-maxrate $8 -bufsize $8} -c:a aac -b:a 192k -shortest -movflags +faststart "$5"
rm -f "$A"
