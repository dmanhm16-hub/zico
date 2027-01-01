# chỉ đổi TIẾNG tập 35, giữ nguyên hình đã xuất: tieng35.sh
cd /home/user/zico/studio; F=out/tap-35-chuyen-xe-cuoi.mp4
python3 -W ignore cong-cu/lam-viec/nen35.py && python3 -W ignore nen.py chuyen-xe-cuoi && cp out/am-thanh.wav out/am-thanh-xb.wav || exit 1
ffmpeg -v error -y -i $F -i out/am-thanh-xb.wav -map 0:v -map 1:a -c:v copy -af volume=-0.3dB -c:a aac -b:a 256k -movflags +faststart out/_t35.mp4 && mv out/_t35.mp4 $F
ffmpeg -v error -y -i out/nhe35.mp4 -i out/am-thanh-xb.wav -map 0:v -map 1:a -c:v copy -tag:v hvc1 -af volume=-0.3dB -c:a aac -b:a 48k -ac 1 -movflags +faststart out/_n35.mp4 && mv out/_n35.mp4 out/nhe35.mp4
python3 soat.py chuyen-xe-cuoi $F | grep -v "nhay giua"; ls -la $F out/nhe35.mp4; sha256sum out/nhe35.mp4
ffmpeg -v error -y -i $F -vn -c copy kho-tieng/tieng-tung-tap/tap-35-chuyen-xe-cuoi.m4a
