# xuất hình tập 37: soát dính TRƯỚC, có chỗ dính chưa rõ lý do thì dừng. hinh37.sh [--shots 1,2]
cd /home/user/zico/studio; S=cong-cu/lam-viec
bash $S/qd-ghep.sh; SCENE=quay-do-that-lac npm run -s build >/dev/null 2>&1 || { echo loi build; exit 1; }
node soat-xuyen.mjs quay-do-that-lac | tee out/soat37.txt | tail -1; grep -q "^0 chỗ chưa có lý do" out/soat37.txt || { echo CON DINH; exit 1; }
SCENE=quay-do-that-lac npm run -s build >/dev/null 2>&1
node render.mjs --silent --jobs 4 --w 1080 --h 1920 --dir out/frames-qd --out out/qd-hinh.mp4 "$@" 2>&1 | tail -c 200; date
