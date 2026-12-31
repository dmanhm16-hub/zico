cd /home/user/zico/studio; S=/home/user/zico/studio/cong-cu/lam-viec; F=out/tap-27-dom-dom-an-chu.mp4
bash $S/ghep27.sh; SCENE=dom-dom-an-chu npm run -s build >/dev/null 2>&1 || { echo loi build; exit 1; }
node render.mjs --silent --jobs 4 --w 1080 --h 1920 --dir out/frames-dd --out out/dd-hinh.mp4 --shots $1 2>&1 | tail -c 200
ffmpeg -v error -y -i out/dd-hinh.mp4 -i out/am-thanh-dd.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 20 -maxrate 9M -bufsize 18M -pix_fmt yuv420p -af volume=-0.3dB -c:a aac -b:a 256k -movflags +faststart $F
python3 soat.py dom-dom-an-chu $F | grep -v "nhay giua"; ls -la $F; mkdir -p out/drive
bash $S/nhe10.sh $PWD/$F $PWD/out/drive/tap-27.mp4; ls -la out/drive/tap-27.mp4; date
