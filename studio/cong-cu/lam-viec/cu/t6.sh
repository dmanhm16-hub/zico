# t2.sh "<cảnh cách nhau bởi phẩy>" "<các tỉ lệ>" ra.jpg cột w h
cd /home/user/zico/studio; T=$(python3 -c "
import json,sys;J=json.load(open('scenes/vit-so-chuong.giong.json'));o=[];S='$1'
I=[int(x)-1 for x in S.split(',')] if S!='all' else range(len(J))
for i in I:
  t=sum(j['dur'] for j in J[:i]); o+=[round(t+J[i]['dur']*float(f),3) for f in '$2'.split(',')]
print(','.join(map(str,o)))"); /home/user/zico/studio/cong-cu/lam-viec/cu/xem.sh vit-so-chuong $T $3 $4 $5 $6
