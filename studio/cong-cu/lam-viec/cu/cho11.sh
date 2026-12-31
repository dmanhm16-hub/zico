cd /home/user/zico/studio; V=out/tap-11-ban-nang.mp4
while pgrep -f "render.mjs --silent" >/dev/null; do sleep 2; done; tail -c 200 out/bt.log
ffmpeg -v error -y -i out/bt-hinh.mp4 -i out/am-thanh-bt.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart $V
python3 soat.py bi-teo $V; ls -la $V; date
