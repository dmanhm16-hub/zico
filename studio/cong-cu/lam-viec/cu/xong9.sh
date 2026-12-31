cd /home/user/zico/studio; V=out/tap-9-cuoc-thi-la-to-nhat-xom.mp4
while pgrep -f "frames-lt --out" >/dev/null; do sleep 4; done; tail -c 200 out/lt.log
SCENE=la-to npm run -s build 2>&1 | grep -iA5 error
node render.mjs --silent --jobs 4 --dir out/frames-lt --shots ${1:-14,40} --out out/lt-hinh.mp4 > out/lt.log 2>&1; tail -c 200 out/lt.log
python3 nen.py la-to
ffmpeg -v error -y -i out/lt-hinh.mp4 -i out/am-thanh.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart $V
python3 soat.py la-to $V; ls -la $V; date
