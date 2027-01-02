# làm TIẾNG tập 37: tieng37.sh [ghep] ; có "ghep" thì thay luôn tiếng trong phim đã xuất, giữ nguyên hình
cd /home/user/zico/studio; F=out/tap-37-quay-do-that-lac.mp4
python3 -W ignore cong-cu/lam-viec/nen37.py && python3 -W ignore nen.py quay-do-that-lac && cp out/am-thanh.wav out/am-thanh-qd.wav || exit 1
[ "$1" = ghep ] || exit 0
ffmpeg -v error -y -i $F -i out/am-thanh-qd.wav -map 0:v -map 1:a -c:v copy -af volume=-0.3dB -c:a aac -b:a 256k -movflags +faststart out/_t37.mp4 && mv out/_t37.mp4 $F
ffmpeg -v error -y -i out/nhe37.mp4 -i out/am-thanh-qd.wav -map 0:v -map 1:a -c:v copy -tag:v hvc1 -af volume=-0.3dB -c:a aac -b:a 48k -ac 1 -movflags +faststart out/_n37.mp4 && mv out/_n37.mp4 out/nhe37.mp4
python3 soat.py quay-do-that-lac $F | grep -v "nhay giua"; ls -la $F out/nhe37.mp4; sha256sum out/nhe37.mp4
ffmpeg -v error -y -i $F -vn -c copy kho-tieng/tieng-tung-tap/tap-37-quay-do-that-lac.m4a
