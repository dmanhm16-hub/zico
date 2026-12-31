# đợi tập 13 render xong rồi mới dựng tập 14
cd /home/user/zico/studio; S=/home/user/zico/studio/cong-cu/lam-viec/cu; V=out/tap-24-ban-nang.mp4; F=out/tap-24-nuoi-kien-day-to.mp4
SCENE=nuoi-kien npm run -s build >/dev/null 2>&1 || { echo loi build; exit 1; }
node render.mjs --silent --tiep --jobs 4 --w 1080 --h 1920 --dir out/frames-nk --out out/nk-hinh.mp4 2>&1 | tail -20
ffmpeg -v error -y -i out/nk-hinh.mp4 -i out/am-thanh-nk.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart $V
python3 soat.py nuoi-kien $V | grep -v "nhay giua"; ls -la $V; date
