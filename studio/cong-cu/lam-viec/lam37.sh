# ghép hình + tiếng tập 37
cd /home/user/zico/studio; F=out/tap-37-quay-do-that-lac.mp4
ffmpeg -v error -y -i out/qd-hinh.mp4 -i out/am-thanh-qd.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 20 -maxrate 9M -bufsize 18M -pix_fmt yuv420p -af volume=-0.3dB -c:a aac -b:a 256k -movflags +faststart $F
python3 soat.py quay-do-that-lac $F | grep -v "nhay giua"; ls -la $F; date
