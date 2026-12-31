cd /home/user/zico/studio; S=/home/user/zico/studio/cong-cu/lam-viec/cu; F=out/demo-khen-nhau.mp4
while pgrep -f "va26.sh|nhe10.sh" >/dev/null; do sleep 3; done
SCENE=khen-nhau npm run -s build >/dev/null 2>&1 || { echo loi build; exit 1; }
node render.mjs --silent --jobs 4 --w 1080 --h 1920 --dir out/frames-kn --out out/kn-hinh.mp4 $1 2>&1 | tail -c 200
ffmpeg -v error -y -i out/kn-hinh.mp4 -i out/am-thanh-kn.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 20 -maxrate 9M -bufsize 18M -pix_fmt yuv420p -af volume=-0.3dB -c:a aac -b:a 256k -movflags +faststart $F
python3 soat.py khen-nhau $F | grep -v "nhay giua"; ls -la $F; date
