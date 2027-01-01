# xuất hình tập 36: soát dính TRƯỚC, có chỗ dính chưa rõ lý do thì dừng. hinh36.sh [--shots 1,2]
cd /home/user/zico/studio; S=cong-cu/lam-viec
bash $S/dc-ghep.sh; SCENE=tiem-sua-do-choi npm run -s build >/dev/null 2>&1 || { echo loi build; exit 1; }
node soat-xuyen.mjs tiem-sua-do-choi | tee out/soat36.txt | tail -1; grep -q "^0 chỗ chưa có lý do" out/soat36.txt || { echo CON DINH; exit 1; }
SCENE=tiem-sua-do-choi npm run -s build >/dev/null 2>&1
node render.mjs --silent --jobs 4 --w 1080 --h 1920 --dir out/frames-dc --out out/dc-hinh.mp4 "$@" 2>&1 | tail -c 200; date
