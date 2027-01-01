# xuất hình tập 34: soát dính TRƯỚC, có chỗ dính chưa rõ lý do thì dừng. hinh34.sh [--shots 1,2]
cd /home/user/zico/studio; S=cong-cu/lam-viec
bash $S/cx-ghep.sh; SCENE=tang-muoi-ba npm run -s build >/dev/null 2>&1 || { echo loi build; exit 1; }
node soat-xuyen.mjs tang-muoi-ba | tee out/soat34.txt | tail -1; grep -q "^0 chỗ chưa có lý do" out/soat34.txt || { echo CON DINH; exit 1; }
SCENE=tang-muoi-ba npm run -s build >/dev/null 2>&1
node render.mjs --silent --jobs 4 --w 1080 --h 1920 --dir out/frames-cx --out out/cx-hinh.mp4 "$@" 2>&1 | tail -c 200; date
