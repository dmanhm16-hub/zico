#!/bin/bash
# Re-render only some frame ranges of a finished film and splice them in: tools/patch_film.sh <film> <a-b> [<a-b> ...]
# (ranges ascending; pieces already made by tools/patch_render.sh are reused). Uses the bundle in $BUILD (default build_check). The mix is rebuilt; the old file is kept as <film>_prev.mp4.
film=$1; shift; B=${BUILD:-build_check}; D=out/$film
mkdir -p $D/patch; in=(-i $D/video_only.mp4); fc=""; lab=""; pos=0; k=0
for r in "$@"; do
  a=${r%-*}; b=${r#*-}; k=$((k+1))
[ -s $D/patch/$r.mp4 ] || tools/patch_render.sh $film $r || exit 1
  in+=(-i $D/patch/$r.mp4)
  if [ $a -gt $pos ]; then fc+="[0:v]trim=start_frame=$pos:end_frame=$a,setpts=PTS-STARTPTS[k$k];"; lab+="[k$k]"; fi
  fc+="[$k:v]setpts=PTS-STARTPTS[n$k];"; lab+="[n$k]"; pos=$((b+1))
done
total=$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 $D/video_only.mp4 | tr -dc 0-9)
if [ $pos -lt $total ]; then fc+="[0:v]trim=start_frame=$pos,setpts=PTS-STARTPTS[z];"; lab+="[z]"; fi
n=$(grep -o "\[[a-z0-9]*\]" <<< "$lab" | wc -l)
ffmpeg -y -loglevel error "${in[@]}" -filter_complex "$fc$lab concat=n=$n:v=1:a=0[v]" -map "[v]" -r 30 -c:v libx264 -crf 15 -preset medium -pix_fmt yuv420p $D/patched.mp4 || exit 1
got=$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 $D/patched.mp4 | tr -dc 0-9)
[ "$got" = "$total" ] || { echo "FAILED frame count $got vs $total"; exit 1; }
cp $D/$film.mp4 $D/${film}_prev.mp4 && mv $D/patched.mp4 $D/video_only.mp4
python3 -I tools/film_audio.py $film $D/video_only.mp4 $D/$film.mp4 && echo PATCHED $film
