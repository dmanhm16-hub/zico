# va15.sh "9,46,..." : render lại vài cảnh tập 14, ghép tiếng, soát, làm bản gửi và bản nhẹ
cd /home/user/zico/studio; S=/home/user/zico/studio/cong-cu/lam-viec/cu; V=out/tap-16-ban-nang.mp4; F=out/tap-16-con-vit-cuop-remote.mp4
bash $S/ghep16.sh; SCENE=remote npm run -s build >/dev/null 2>&1 || { echo loi build; exit 1; }
node render.mjs --silent --jobs 4 --w 1080 --h 1920 --dir out/frames-rm --out out/rm-hinh.mp4 --shots $1 2>&1 | tail -c 200
cp out/rm51-goc/*.jpg out/frames-rm/; python3 tua-nguoc.py out/frames-rm remote 51 || exit 1
ffmpeg -v error -y -framerate 30 -i out/frames-rm/%05d.jpg -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p -movflags +faststart out/rm-hinh.mp4
ffmpeg -v error -y -i out/rm-hinh.mp4 -i out/am-thanh-rm.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart $V
python3 soat.py remote $V | grep -v "nhay giua"
ffmpeg -v error -y -i $V -c:v libx264 -preset medium -crf 24 -maxrate 3.6M -bufsize 8M -pix_fmt yuv420p -c:a copy -movflags +faststart $F; ls -la $F; date
