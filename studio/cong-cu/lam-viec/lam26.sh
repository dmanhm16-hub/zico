# đợi tập 13 render xong rồi mới dựng tập 14
cd /home/user/zico/studio; S=/home/user/zico/studio/cong-cu/lam-viec; V=out/tap-26-ban-nang.mp4; F=out/tap-26-meo-khen-meo.mp4
SCENE=meo-dai-duoi npm run -s build >/dev/null 2>&1 || { echo loi build; exit 1; }
node render.mjs --silent --tiep --jobs 4 --w 1080 --h 1920 --dir out/frames-md --out out/md-hinh.mp4 2>&1 | tail -20
ffmpeg -v error -y -i out/md-hinh.mp4 -i out/am-thanh-md.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart $V
python3 soat.py meo-dai-duoi $V | grep -v "nhay giua"; ls -la $V; date
