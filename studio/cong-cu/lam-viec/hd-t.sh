# hd-t.sh "<cảnh,...>" "<tỉ lệ,...>" ra.jpg cột [w h]   (ảnh soát tập 38)   GHEP=0: khỏi ghép lại
cd "$(dirname "$0")/../.."; [ "$GHEP" = 0 ] || bash cong-cu/lam-viec/hd-ghep.sh; T=$(python3 -c "
import json;J=json.load(open('scenes/ngon-den-nhay-ba-cai.giong.json'));o=[];S='$1'
for i in ([int(x)-1 for x in S.split(',')] if S!='all' else range(45)):
  t=sum(j['dur'] for j in J[:i]); o+=[round(t+J[i]['dur']*float(f),3) for f in '$2'.split(',')]
print(','.join(map(str,o)))"); rm -f $3; bash cong-cu/xem.sh ngon-den-nhay-ba-cai $T $3 $4 ${5:-720} ${6:-1280}
