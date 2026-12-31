cd /home/user/zico/studio; S=/home/user/zico/studio/cong-cu/lam-viec/cu; V=out/tap-11-ban-nang.mp4
while pgrep -f "scratchpad/cho11.sh" >/dev/null; do sleep 2; done
SCENE=bi-teo npm run -s build 2>&1 | grep -iA5 error
node render.mjs --silent --jobs 4 --w 1080 --h 1920 --dir out/frames-bt --shots ${1:-21} --out out/bt-hinh.mp4 > out/bt2.log 2>&1; tail -c 200 out/bt2.log
ffmpeg -v error -y -i out/bt-hinh.mp4 -i out/am-thanh-bt.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart $V
python3 soat.py bi-teo $V; ls -la $V; date
