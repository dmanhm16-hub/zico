# chỉ đổi TIẾNG tập 36, giữ nguyên hình đã xuất: tieng36.sh
cd /home/user/zico/studio; F=out/tap-36-tiem-sua-do-choi.mp4
python3 -W ignore cong-cu/lam-viec/nen36.py && python3 -W ignore nen.py tiem-sua-do-choi && cp out/am-thanh.wav out/am-thanh-dc.wav || exit 1
ffmpeg -v error -y -i $F -i out/am-thanh-dc.wav -map 0:v -map 1:a -c:v copy -af volume=-0.3dB -c:a aac -b:a 256k -movflags +faststart out/_t36.mp4 && mv out/_t36.mp4 $F
ffmpeg -v error -y -i out/nhe36.mp4 -i out/am-thanh-dc.wav -map 0:v -map 1:a -c:v copy -tag:v hvc1 -af volume=-0.3dB -c:a aac -b:a 48k -ac 1 -movflags +faststart out/_n36.mp4 && mv out/_n36.mp4 out/nhe36.mp4
python3 soat.py tiem-sua-do-choi $F | grep -v "nhay giua"; ls -la $F out/nhe36.mp4; sha256sum out/nhe36.mp4
ffmpeg -v error -y -i $F -vn -c copy kho-tieng/tieng-tung-tap/tap-36-tiem-sua-do-choi.m4a
