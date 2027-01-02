# ghép hình + tiếng tập 38
cd /home/user/zico/studio; F=out/tap-38-ngon-den-nhay-ba-cai.mp4
ffmpeg -v error -y -i out/hd-hinh.mp4 -i out/am-thanh-hd.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 20 -maxrate 9M -bufsize 18M -pix_fmt yuv420p -af volume=-0.3dB -c:a aac -b:a 256k -movflags +faststart $F
python3 soat.py ngon-den-nhay-ba-cai $F | grep -v "nhay giua"; ls -la $F; date
