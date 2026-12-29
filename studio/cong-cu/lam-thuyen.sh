# Render trọn phim "Chiếc thuyền giấy": hình 1080x1920, ghép tiếng, soát lỗi
cd "$(dirname "$0")/.."; V=out/demo-ban-nang.mp4
SCENE=thuyen-giay npm run -s build >/dev/null 2>&1 || { echo loi build; exit 1; }
node render.mjs --silent --jobs 4 --w 1080 --h 1920 --dir out/frames-tg --out out/tg-hinh.mp4 "$@" 2>&1 | tail -c 200
ffmpeg -v error -y -i out/tg-hinh.mp4 -i out/am-thanh-tg.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart $V
python3 soat.py thuyen-giay $V | grep -v "nhay giua"; ls -la $V; date
