# va14.sh "9,46,..." : render lại vài cảnh tập 14, ghép tiếng, soát, làm bản gửi và bản nhẹ
cd /home/user/zico/studio; S=/home/user/zico/studio/cong-cu/lam-viec/cu; V=out/tap-14-ban-nang.mp4; F=out/tap-14-cai-bong-nghi-choi.mp4
bash $S/ghep14.sh; SCENE=cai-bong npm run -s build >/dev/null 2>&1 || { echo loi build; exit 1; }
node render.mjs --silent --jobs 4 --w 1080 --h 1920 --dir out/frames-cb --out out/cb-hinh.mp4 --shots $1 2>&1 | tail -c 200
ffmpeg -v error -y -i out/cb-hinh.mp4 -i out/am-thanh-cb.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart $V
python3 soat.py cai-bong $V | grep -v "nhay giua"
ffmpeg -v error -y -i $V -c:v libx264 -preset medium -crf 24 -maxrate 3.6M -bufsize 8M -pix_fmt yuv420p -c:a copy -movflags +faststart $F; ls -la $F; date
