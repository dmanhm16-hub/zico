#!/bin/sh
# Ghép MV: ghep.sh <thư mục khung> <nhạc> <ra.mp4> [rộng] [crf] [lời.ass] [thư mục phông] [hình/giây của khung]
# Nhạc là "-" thì xuất phim không tiếng. Giữ nguyên âm thanh gốc; chỉ thêm phụ đề khi có lời.ass (không để lời bài hát trong kho).
set -e; SUB=""; [ -n "$6" ] && SUB=",subtitles=$6:fontsdir=$7"
if [ "$2" = - ]; then A="-an"; M=""; else A="-map 1:a -c:a aac -b:a 192k -shortest"; M=1; fi
ffmpeg -v error -y -framerate "${8:-12}" -pattern_type glob -i "$1/*.png" ${M:+-i "$2"} -filter_complex "[0:v]fps=24,format=gbrp,split[a][b];[b]curves=all='0/0 0.62/0 1/1',gblur=sigma=22[c];[a][c]blend=all_mode=screen:all_opacity=0.38,eq=saturation=1.12:contrast=1.03:gamma=1.07,vignette=PI/11,scale=${4:-1920}:-2:flags=lanczos$SUB,fade=t=out:st=59.1:d=0.85,format=yuv420p[v]" -map "[v]" $A -r 24 -c:v libx264 -preset slow -crf "${5:-19}" -movflags +faststart "$3"
