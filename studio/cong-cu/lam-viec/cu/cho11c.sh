cd /home/user/zico/studio; S=/home/user/zico/studio/cong-cu/lam-viec/cu
while pgrep -f "scratchpad/cho11b.sh 21" >/dev/null; do sleep 1; done
bash $S/cho11b.sh 13,15 2>&1 | cut -c1-300
ffmpeg -v error -y -i out/tap-11-ban-nang.mp4 -c:v libx264 -preset medium -crf 24 -maxrate 4.6M -bufsize 10M -pix_fmt yuv420p -c:a copy -movflags +faststart out/tap-11-teo-bi-teo.mp4
ls -la out/tap-11-teo-bi-teo.mp4; date
