cd /home/user/zico/studio; S=/home/user/zico/studio/cong-cu/lam-viec/cu; V=out/tap-13-ban-nang.mp4; F=out/tap-13-lo-ban-ong-sau.mp4; rm -f $S/co13
while pgrep -f "scratchpad/va13.sh" >/dev/null; do sleep 3; done
SCENE=cho-noi npm run -s build >/dev/null 2>&1 || exit 1
node render.mjs --silent --jobs 4 --w 1080 --h 1920 --dir out/frames-cn2 --out out/cn-hinh.mp4 --shots 24,25,39,47,52 2>&1 | tail -c 200
touch $S/co13
ffmpeg -v error -y -i out/cn-hinh.mp4 -i out/am-thanh-cn.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart $V
python3 soat.py cho-noi $V | grep -v "nhay giua"
ffmpeg -v error -y -i $V -c:v libx264 -preset medium -crf 24 -maxrate 3.6M -bufsize 8M -pix_fmt yuv420p -c:a copy -movflags +faststart $F
bash $S/nhe10.sh $PWD/$V $PWD/out/drive/tap-13.mp4; ls -la $F out/drive/tap-13.mp4; sha256sum out/drive/tap-13.mp4; date
