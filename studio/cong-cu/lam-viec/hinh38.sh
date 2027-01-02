# xuất hình tập 38: soát dính TRƯỚC, có chỗ dính chưa rõ lý do thì dừng. hinh38.sh [--shots 1,2]
cd /home/user/zico/studio; S=cong-cu/lam-viec
bash $S/hd-ghep.sh; SCENE=ngon-den-nhay-ba-cai npm run -s build >/dev/null 2>&1 || { echo loi build; exit 1; }
node soat-xuyen.mjs ngon-den-nhay-ba-cai | tee out/soat38.txt | tail -1; grep -q "^0 chỗ chưa có lý do" out/soat38.txt || { echo CON DINH; exit 1; }
SCENE=ngon-den-nhay-ba-cai npm run -s build >/dev/null 2>&1
node render.mjs --silent --jobs 4 --w 1080 --h 1920 --dir out/frames-hd --out out/hd-hinh.mp4 "$@" 2>&1 | tail -c 200; date
