# ghép hình + tiếng tập 36
cd /home/user/zico/studio; F=out/tap-36-tiem-sua-do-choi.mp4
ffmpeg -v error -y -i out/dc-hinh.mp4 -i out/am-thanh-dc.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 20 -maxrate 9M -bufsize 18M -pix_fmt yuv420p -af volume=-0.3dB -c:a aac -b:a 256k -movflags +faststart $F
python3 soat.py tiem-sua-do-choi $F | grep -v "nhay giua"; ls -la $F; date
