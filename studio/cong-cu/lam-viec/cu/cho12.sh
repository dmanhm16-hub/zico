cd /home/user/zico/studio; V=out/tap-12-ban-nang.mp4
while pgrep -f "render.mjs --silent" >/dev/null; do sleep 2; done; tail -c 200 out/dm.log
ffmpeg -v error -y -i out/dm-hinh.mp4 -i out/am-thanh-dm.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart $V
python3 soat.py de-mai $V; ls -la $V; date
