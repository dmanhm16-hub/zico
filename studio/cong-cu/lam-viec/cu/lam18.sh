# đợi tập 13 render xong rồi mới dựng tập 14
cd /home/user/zico/studio; S=/home/user/zico/studio/cong-cu/lam-viec/cu; V=out/tap-18-ban-nang.mp4; F=out/tap-18-cai-nut-cua-dong-song.mp4
SCENE=cai-nut npm run -s build >/dev/null 2>&1 || { echo loi build; exit 1; }
node render.mjs --silent --jobs 4 --w 1080 --h 1920 --dir out/frames-cn8 --out out/cn8-hinh.mp4 2>&1 | tail -c 200
ffmpeg -v error -y -i out/cn8-hinh.mp4 -i out/am-thanh-cn.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart $V
python3 soat.py cai-nut $V | grep -v "nhay giua"; ls -la $V; date
