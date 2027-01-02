# to38.sh cột a=33:.5,36:.7 b=… : nhiều nhóm song song, "cảnh:TỈ LỆ" (0..1), ảnh to 480x854 → out/a.jpg, out/b.jpg
cd "$(dirname "$0")/../.."; C=$1; shift; bash cong-cu/lam-viec/hd-ghep.sh >/dev/null
for g in "$@"; do Q=$(python3 -c "
import json;J=json.load(open('scenes/ngon-den-nhay-ba-cai.giong.json'))
print(','.join(q.split(':')[0]+':'+str(round(J[int(q.split(':')[0])-1]['dur']*float(q.split(':')[1]),3)) for q in '${g#*=}'.split(',')))"); bash cong-cu/lam-viec/diem38.sh "$Q" out/${g%%=*}.jpg $C 480 854 & done; wait
