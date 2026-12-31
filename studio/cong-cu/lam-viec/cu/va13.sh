cd /home/user/zico/studio; S=/home/user/zico/studio/cong-cu/lam-viec/cu; V=out/tap-13-ban-nang.mp4; F=out/tap-13-lo-ban-ong-sau.mp4
while pgrep -f "scratchpad/lai13.sh" >/dev/null; do sleep 5; done
[ $(ls out/frames-cn2 | wc -l) -ge 5410 ] || { echo "thieu khung"; exit 1; }
SCENE=cho-noi npm run -s build >/dev/null 2>&1 || exit 1
node render.mjs --silent --jobs 4 --w 1080 --h 1920 --dir out/frames-cn2 --out out/cn-hinh.mp4 --shots 21 2>&1 | tail -c 200
ffmpeg -v error -y -i out/cn-hinh.mp4 -i out/am-thanh-cn.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart $V
python3 soat.py cho-noi $V | grep -v "nhay giua"
for i in 1 2 3 4; do a=$(( (i-1)*14+1 )); b=$(( i*14 )); [ $b -gt 55 ] && b=55; python3 $S/tam13b.py $a $b out/k13-$i.jpg; done; ls -la $V; date
