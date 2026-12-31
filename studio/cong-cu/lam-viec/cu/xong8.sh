cd /home/user/zico/studio; V=out/tap-8-ca-sau-nuot-teo.mp4
while pgrep -f "frames-cs --out" >/dev/null; do sleep 4; done; tail -c 200 out/cs.log
SCENE=ca-sau npm run -s build 2>&1 | grep -iA5 error
node render.mjs --silent --jobs 4 --dir out/frames-cs --shots ${1:-14,40} --out out/cs-hinh.mp4 > out/cs2.log 2>&1; tail -c 200 out/cs2.log
python3 nen.py ca-sau
ffmpeg -v error -y -i out/cs-hinh.mp4 -i out/am-thanh.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart $V
python3 soat.py ca-sau $V; ls -la $V; date
