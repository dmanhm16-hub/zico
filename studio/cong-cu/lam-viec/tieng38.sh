# làm TIẾNG tập 38: tieng38.sh [ghep] ; có "ghep" thì thay luôn tiếng trong phim đã xuất, giữ nguyên hình
cd /home/user/zico/studio; F=out/tap-38-ngon-den-nhay-ba-cai.mp4
python3 -W ignore cong-cu/lam-viec/nen38.py && python3 -W ignore nen.py ngon-den-nhay-ba-cai && cp out/am-thanh.wav out/am-thanh-hd.wav || exit 1
[ "$1" = ghep ] || exit 0
ffmpeg -v error -y -i $F -i out/am-thanh-hd.wav -map 0:v -map 1:a -c:v copy -af volume=-0.3dB -c:a aac -b:a 256k -movflags +faststart out/_t38.mp4 && mv out/_t38.mp4 $F
ffmpeg -v error -y -i out/nhe38.mp4 -i out/am-thanh-hd.wav -map 0:v -map 1:a -c:v copy -tag:v hvc1 -af volume=-0.3dB -c:a aac -b:a 48k -ac 1 -movflags +faststart out/_n38.mp4 && mv out/_n38.mp4 out/nhe38.mp4
python3 soat.py ngon-den-nhay-ba-cai $F | grep -v "nhay giua"; ls -la $F out/nhe38.mp4; sha256sum out/nhe38.mp4
ffmpeg -v error -y -i $F -vn -c copy kho-tieng/tieng-tung-tap/tap-38-ngon-den-nhay-ba-cai.m4a
