cd /home/user/zico/studio; S=/home/user/zico/studio/cong-cu/lam-viec/cu; V=out/tap-10-doi-nguoi.mp4
while pgrep -f "scratchpad/cho10c.sh" >/dev/null; do sleep 2; done
ls -la $V; tail -c 100 out/dn3.log
mv $V out/tap-10-ban-nang.mp4
ffmpeg -v error -y -i out/tap-10-ban-nang.mp4 -c:v libx264 -preset medium -crf 21 -maxrate 9M -bufsize 18M -pix_fmt yuv420p -c:a copy -movflags +faststart $V
ls -la $V; date
