cd /home/user/zico/studio; V=out/tap-10-doi-nguoi.mp4
while pgrep -f "dir out/frames-dn" >/dev/null; do sleep 3; done; tail -c 200 out/dn.log
SCENE=doi-nguoi npm run -s build 2>&1 | grep -iA5 error
node render.mjs --silent --jobs 4 --w 1080 --h 1920 --dir out/frames-dn --shots 18,46 --out out/dn-hinh.mp4 > out/dn2.log 2>&1; tail -c 200 out/dn2.log
ffmpeg -v error -y -i out/dn-hinh.mp4 -i out/am-thanh.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart $V
python3 soat.py doi-nguoi $V; ls -la $V; date
