#!/bin/sh
# Ghép MV: ghep.sh <thư mục khung> <nhạc> <ra.mp4> [rộng] [crf] [lời.srt] [thư mục phông] [hình đầu]
# Giữ nguyên âm thanh gốc; chỉ thêm phụ đề khi có lời.srt.
set -e; SUB=""; [ -n "$6" ] && SUB=",subtitles=$6:fontsdir=$7:force_style='Fontname=Baloo 2,Fontsize=17,Bold=1,Outline=1.3,Shadow=0.4,MarginV=14'"
N=${8:-0}; T=$(awk "BEGIN{print $N/12}")
ffmpeg -v error -y -framerate 12 -start_number "$N" -i "$1/%04d.png" -ss "$T" -i "$2" -filter_complex "[0:v]format=gbrp,split[a][b];[b]curves=all='0/0 0.62/0 1/1',gblur=sigma=22[c];[a][c]blend=all_mode=screen:all_opacity=0.38,eq=saturation=1.12:contrast=1.03:gamma=1.07,vignette=PI/11,scale=${4:-1920}:-2:flags=lanczos$SUB,format=yuv420p[v]" -map "[v]" -map 1:a -r 24 -c:v libx264 -preset slow -crf "${5:-19}" -c:a aac -b:a 192k -shortest -movflags +faststart "$3"
