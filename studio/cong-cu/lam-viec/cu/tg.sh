# tg.sh "<cảnh>" "<tỉ lệ>" ra.jpg cột w h
cd /home/user/zico/studio; S=/home/user/zico/studio/cong-cu/lam-viec/cu; T=$(python3 - "$1" "$2" <<'P'
import re,sys
D=[float(x) for x in re.findall(r'^const S\d+=\{ dur:([\d.]+)',open('scenes/thuyen-giay.js').read(),re.M)]; I=range(len(D)) if sys.argv[1]=='all' else [int(x)-1 for x in sys.argv[1].split(',')]
print(','.join(str(round(sum(D[:i])+D[i]*float(f),3)) for i in I for f in sys.argv[2].split(',')))
P
); rm -f $3; bash $S/xem.sh thuyen-giay $T $3 $4 $5 $6
