# diem38.sh "20:0.1,29:1.5" ra.jpg cột [w h]   xem nhanh từng cảnh:giây (không ghép lại)
cd "$(dirname "$0")/../.."; T=$(python3 -c "
import json;J=json.load(open('scenes/ngon-den-nhay-ba-cai.giong.json'))
print(','.join(str(round(sum(j['dur'] for j in J[:int(q.split(':')[0])-1])+float(q.split(':')[1]),3)) for q in '$1'.split(',')))"); rm -f $2; bash cong-cu/xem.sh ngon-den-nhay-ba-cai $T $2 $3 ${4:-360} ${5:-640}
