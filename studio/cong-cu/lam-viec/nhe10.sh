# nhe.sh vào.mp4 ra.mp4 — nén 2 lượt x265 xuống khoảng 6,6 MB
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1"); V=$(python3 -c "print(int(6.55e6*8/$D/1000-50))"); L=$(mktemp -d /home/user/zico/studio/cong-cu/lam-viec/x265.XXXX); cd $L
nice -n 10 ffmpeg -v error -y -i "$1" -an -vf scale=720:-2:flags=lanczos -c:v libx265 -preset medium -b:v ${V}k -x265-params pass=1:log-level=error:stats=s.log -f null /dev/null
nice -n 10 ffmpeg -v error -y -i "$1" -vf scale=720:-2:flags=lanczos -c:v libx265 -preset slow -b:v ${V}k -x265-params pass=2:log-level=error:stats=s.log -tag:v hvc1 -pix_fmt yuv420p -c:a aac -b:a 48k -ac 1 -movflags +faststart "$2"; ls -la "$2"
