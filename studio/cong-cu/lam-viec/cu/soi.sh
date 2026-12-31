cd /home/user/zico/studio; # soi.sh a b : các cảnh a..b, 5 thời điểm mỗi cảnh, 3 cảnh một tấm
for a in $(seq $1 3 $2); do T=$(python3 -c "
import json;J=json.load(open('scenes/con-do.giong.json'));t=0;o=[]
for i,j in enumerate(J):
  if $a<=i+1<$a+3: o+=[round(t+f*j['dur'],2) for f in(.04,.27,.5,.74,.96)]
  t+=j['dur']
print(','.join(map(str,o)))"); /home/user/zico/studio/cong-cu/lam-viec/cu/xem.sh con-do $T out/soi$a.jpg 5 480 853; done
