# làm TIẾNG tập 39: tieng39.sh [ghep] ; có "ghep" thì thay luôn tiếng trong phim đã xuất, giữ nguyên hình
cd /home/user/zico/studio; F=out/tap-39-lop-hoc-mot-hoc-tro.mp4
python3 -W ignore cong-cu/lam-viec/nen39.py && python3 -W ignore nen.py lop-hoc-mot-hoc-tro && cp out/am-thanh.wav out/am-thanh-hd.wav || exit 1
[ "$1" = ghep ] || exit 0
ffmpeg -v error -y -i $F -i out/am-thanh-hd.wav -map 0:v -map 1:a -c:v copy -af volume=-0.3dB -c:a aac -b:a 256k -movflags +faststart out/_t39.mp4 && mv out/_t39.mp4 $F
ffmpeg -v error -y -i out/nhe39.mp4 -i out/am-thanh-hd.wav -map 0:v -map 1:a -c:v copy -tag:v hvc1 -af volume=-0.3dB -c:a aac -b:a 48k -ac 1 -movflags +faststart out/_n39.mp4 && mv out/_n39.mp4 out/nhe39.mp4
python3 soat.py lop-hoc-mot-hoc-tro $F | grep -v "nhay giua"; ls -la $F out/nhe39.mp4; sha256sum out/nhe39.mp4
ffmpeg -v error -y -i $F -vn -c copy kho-tieng/tieng-tung-tap/tap-39-lop-hoc-mot-hoc-tro.m4a
