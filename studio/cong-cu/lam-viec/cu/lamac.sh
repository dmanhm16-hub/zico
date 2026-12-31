# đợi tập 13 render xong rồi mới dựng tập 14
cd /home/user/zico/studio; S=/home/user/zico/studio/cong-cu/lam-viec/cu; V=out/tap-21-ban-nang.mp4; F=out/tap-21-nuoi-tam-an-com-dung.mp4
SCENE=an-com-dung npm run -s build >/dev/null 2>&1 || { echo loi build; exit 1; }
node render.mjs --silent --tiep --jobs 4 --w 1080 --h 1920 --dir out/frames-ac --out out/ac-hinh.mp4 2>&1 | tail -20
ffmpeg -v error -y -i out/ac-hinh.mp4 -i out/am-thanh-ac.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart $V
python3 soat.py an-com-dung $V | grep -v "nhay giua"; ls -la $V; date
