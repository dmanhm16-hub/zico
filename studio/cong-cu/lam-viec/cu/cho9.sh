cd /home/user/zico/studio; V=out/tap-9-cuoc-thi-la-to-nhat-xom.mp4
while pgrep -f "frames-lt3 --out" >/dev/null; do sleep 3; done; tail -c 200 out/lt.log
[ -f out/tap-9-ban-2.mp4 ] || cp $V out/tap-9-ban-2.mp4
SCENE=la-to npm run -s build 2>&1 | grep -iA5 error
node render.mjs --silent --jobs 4 --dir out/frames-lt3 --shots 6 --out out/lt-hinh.mp4 > out/lt.log 2>&1; tail -c 200 out/lt.log
ffmpeg -v error -y -i out/lt-hinh.mp4 -i out/am-thanh.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart $V
bash /home/user/zico/studio/cong-cu/lam-viec/cu/nhe.sh $PWD/$V $PWD/out/drive/tap-9.mp4 > /home/user/zico/studio/cong-cu/lam-viec/cu/nhe9.log 2>&1 &
python3 soat.py la-to $V; ls -la $V; wait; ls -la out/drive/tap-9.mp4; sha256sum out/drive/tap-9.mp4; date
