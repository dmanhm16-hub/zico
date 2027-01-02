# xuất hình tập 39: soát dính TRƯỚC, có chỗ dính chưa rõ lý do thì dừng. hinh39.sh [--shots 1,2]
cd /home/user/zico/studio; S=cong-cu/lam-viec
bash $S/lh-ghep.sh; SCENE=lop-hoc-mot-hoc-tro npm run -s build >/dev/null 2>&1 || { echo loi build; exit 1; }
node soat-xuyen.mjs lop-hoc-mot-hoc-tro | tee out/soat39.txt | tail -1; grep -q "^0 chỗ chưa có lý do" out/soat39.txt || { echo CON DINH; exit 1; }
SCENE=lop-hoc-mot-hoc-tro npm run -s build >/dev/null 2>&1
node render.mjs --silent --jobs 4 --w 1080 --h 1920 --dir out/frames-hd --out out/lh-hinh.mp4 "$@" 2>&1 | tail -c 200; date
