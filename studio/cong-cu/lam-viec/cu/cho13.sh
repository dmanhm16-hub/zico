cd /home/user/zico/studio; V=out/tap-13-ban-nang.mp4
while pgrep -f "^node render.mjs --silent" >/dev/null; do sleep 2; done; tail -c 200 out/cn.log
ffmpeg -v error -y -i out/cn-hinh.mp4 -i out/am-thanh-cn.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart $V
python3 soat.py cho-noi $V; ls -la $V; date
