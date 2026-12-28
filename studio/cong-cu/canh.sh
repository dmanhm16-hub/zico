# Xem thử vài cảnh: canh.sh <phim> "<số cảnh, cách nhau bởi phẩy | all>" "<tỉ lệ .1,.5,.9>" ra.jpg cột rộng cao
cd "$(dirname "$0")/.."; T=$(python3 -c "
import json;J=json.load(open('scenes/$1.giong.json'));o=[];S='$2'
I=[int(x)-1 for x in S.split(',')] if S!='all' else range(len(J))
for i in I:
  t=sum(j['dur'] for j in J[:i]); o+=[round(t+J[i]['dur']*float(f),3) for f in '$3'.split(',')]
print(','.join(map(str,o)))"); bash cong-cu/xem.sh $1 $T $4 $5 $6 $7
