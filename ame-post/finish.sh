#!/bin/bash
# EP=ep3 WORK=... ./finish.sh : frames -> 1080p master (two-pass loudness) -> 720p copy -> voice flacs -> checks
cd "$(dirname "$0")"; export EP=$(cd "$EP" && pwd) WORK; n=$(basename $EP); OUTD=$EP/output; NAME=amefuri_yubinkyoku_$n; mkdir -p $OUTD $EP/voice
render/all.sh || exit 1
M=$(ffmpeg -hide_banner -i $WORK/mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p'); j(){ echo "$M" | python3 -c "import json,sys;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -y -loglevel error -i $WORK/video.mp4 -i $WORK/mix.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(j input_i):measured_TP=$(j input_tp):measured_LRA=$(j input_lra):measured_thresh=$(j input_thresh):offset=$(j target_offset):linear=true,aresample=48000" -c:a aac -b:a 256k -movflags +faststart -shortest $OUTD/${NAME}_1080p.mp4
N=$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 $WORK/video.mp4); Q=$((N/4+1))
for i in 0 1 2 3; do ffmpeg -y -loglevel error -ss $(python3 -c "print(max(0, ($i*$Q-.5)/24))") -i $WORK/video.mp4 -frames:v $Q -vf "setpts=PTS-STARTPTS,scale=1280:720:flags=lanczos" -an -c:v libx264 -preset fast -threads 1 -b:v 1150k -maxrate 2500k -bufsize 5000k -pix_fmt yuv420p -r 24 $WORK/p$i.mp4 & done; wait
for i in 0 1 2 3; do echo "file '$WORK/p$i.mp4'"; done > $WORK/p.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i $WORK/p.txt -i $OUTD/${NAME}_1080p.mp4 -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -movflags +faststart $OUTD/${NAME}_720p.mp4
ls $WORK/voice/*.wav | xargs -P 4 -I{} sh -c 'ffmpeg -y -loglevel error -i "$1" "$2/$(basename "$1" .wav).flac"' _ {} $EP/voice
for f in $OUTD/${NAME}_*.mp4; do ffprobe -v error -count_packets -show_entries stream=codec_name,width,height,nb_read_packets,duration -of csv=p=0 $f; ls -l $f | awk '{print $5/1e6" MB"}'; done
ffmpeg -hide_banner -i $OUTD/${NAME}_1080p.mp4 -vn -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +(I|Peak):"
./contact.sh $OUTD/${NAME}_720p.mp4 $WORK/contact.jpg
rm -f $WORK/p?.mp4; [ "$KEEP" ] || rm -rf $WORK/seg; echo finished
