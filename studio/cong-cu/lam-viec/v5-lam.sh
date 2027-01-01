# Dựng phim thử v5: cũ và mới xếp chồng, rồi phần giới thiệu, ghép nhạc guitar bản 3
cd "$(dirname "$0")/../.."; O=out/v5; R="node render.mjs --silent --jobs 4"; set -e; S=cong-cu/lam-viec; mkdir -p $O
V=4 bash $S/v5-ghep.sh ss-cu v5-soi.js v5-phim-ss.js v5-duoi.js; bash $S/v5-ghep.sh ss-moi v5-soi.js v5-phim-ss.js v5-duoi.js; bash $S/v5-ghep.sh gt-v5 v5-soi.js v5-soi2.js v5-soi4.js v5-phim-gt.js v5-duoi.js
for f in ss-cu ss-moi gt-v5; do echo '[]' > scenes/$f.giong.json; echo '[0]' > scenes/$f.mieng.json; done
SCENE=ss-cu npm run -s build; $R --w 1080 --h 960 --dir $O/f-cu --out $O/ss-cu.mp4
SCENE=ss-moi npm run -s build; $R --w 1080 --h 960 --dir $O/f-moi --out $O/ss-moi.mp4
SCENE=gt-v5 npm run -s build; $R --w 1080 --h 1920 --dir $O/f-gt --out $O/gt.mp4
[ -f $O/nhac.wav ] || python3 nhac_dan3.py $O/nhac.wav
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $O/ss-cu.mp4); E=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $O/gt.mp4); T=$(python3 -c "print($D+$E)")
ffmpeg -v error -y -i $O/ss-cu.mp4 -i $O/ss-moi.mp4 -i $O/gt.mp4 -stream_loop -1 -i $O/nhac.wav -filter_complex "[0][1]vstack,drawbox=x=0:y=956:w=1080:h=8:color=white:t=fill,setsar=1[a];[2]setsar=1[b];[a][b]concat=n=2:v=1:a=0[v];[3:a]atrim=0:$T,loudnorm=I=-16:TP=-1.5,afade=t=out:st=$(python3 -c "print($T-1.5)"):d=1.5[m]" -map "[v]" -map "[m]" -t $T -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -movflags +faststart $O/nang-cap-v5.mp4
echo XONG $T
