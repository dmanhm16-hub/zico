cd /home/user/zico/studio; S=/home/user/zico/studio/cong-cu/lam-viec/cu; V=out/tap-12-ban-nang.mp4
while pgrep -f "scratchpad/cho12.sh" >/dev/null; do sleep 2; done
SCENE=de-mai npm run -s build 2>&1 | grep -iA5 error
node render.mjs --silent --jobs 4 --w 1080 --h 1920 --dir out/frames-dm --shots ${1:-21} --out out/dm-hinh.mp4 > out/dm2.log 2>&1; tail -c 200 out/dm2.log
ffmpeg -v error -y -i out/dm-hinh.mp4 -i out/am-thanh-dm.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart $V
python3 soat.py de-mai $V; ls -la $V; date
