cd /home/user/zico/studio; V=out/tap-10-doi-nguoi.mp4
while pgrep -f "scratchpad/cho10.sh" >/dev/null; do sleep 2; done
SCENE=doi-nguoi npm run -s build 2>&1 | grep -iA5 error
node render.mjs --silent --jobs 4 --w 1080 --h 1920 --dir out/frames-dn --shots 2,5,6,14,43,53 --out out/dn-hinh.mp4 > out/dn3.log 2>&1; tail -c 200 out/dn3.log
ffmpeg -v error -y -i out/dn-hinh.mp4 -i out/am-thanh.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart $V
python3 soat.py doi-nguoi $V; ls -la $V; date
