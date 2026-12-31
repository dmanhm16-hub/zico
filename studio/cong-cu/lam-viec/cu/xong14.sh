# ghép tiếng, nén, soát bản nhanh tập 21
cd /home/user/zico/studio; V=out/tap-21-ban-nhanh-nang.mp4; F=out/tap-21-nuoi-tam-an-com-dung-nhanh.mp4
ffmpeg -v error -y -i out/ac14-hinh.mp4 -i out/am-thanh-ac14.wav -map 0:v -map 1:a -c:v copy -af volume=-0.4dB -c:a aac -b:a 256k -movflags +faststart $V || exit 1
python3 soat.py an-com-dung-nhanh $V | grep -v "nhay giua"
ffmpeg -v error -y -i $V -c:v libx264 -preset medium -crf 23 -maxrate 4.5M -bufsize 10M -pix_fmt yuv420p -c:a copy -movflags +faststart $F; ls -la $F; date
