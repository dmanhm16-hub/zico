# va15.sh "9,46,..." : render lại vài cảnh tập 14, ghép tiếng, soát, làm bản gửi và bản nhẹ
cd /home/user/zico/studio; S=/home/user/zico/studio/cong-cu/lam-viec/cu; V=out/tap-23-ban-nang.mp4; F=out/tap-23-trung-khon-hon-vit.mp4
bash $S/ghep23.sh; SCENE=trung-khon-hon-vit npm run -s build >/dev/null 2>&1 || { echo loi build; exit 1; }
node render.mjs --silent --jobs 4 --w 1080 --h 1920 --dir out/frames-tk --out out/tk-hinh.mp4 --shots $1 2>&1 | tail -c 200
ffmpeg -v error -y -i out/tk-hinh.mp4 -i out/am-thanh-tk.wav -map 0:v -map 1:a -c:v copy -af volume=-0.4dB -c:a aac -b:a 256k -movflags +faststart $V
python3 soat.py trung-khon-hon-vit $V | grep -v "nhay giua"
ffmpeg -v error -y -i $V -c:v libx264 -preset medium -crf 23 -maxrate 4.5M -bufsize 10M -pix_fmt yuv420p -c:a copy -movflags +faststart $F; ls -la $F; date
