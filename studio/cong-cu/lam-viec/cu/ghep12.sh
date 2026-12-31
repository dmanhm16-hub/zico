cd /home/user/zico/studio; S=/home/user/zico/studio/cong-cu/lam-viec/cu; L=""; for i in 1 2 3 4 5; do [ -f $S/dm-$i.js ] && L="$L $S/dm-$i.js"; done
N=$(cat $L | grep -oE "^const S[0-9]+=" | grep -oE "S[0-9]+" | sed 's/^/.../' | paste -sd,); cat $S/dm-dau.js $S/dm-bc.js $L > scenes/de-mai.js; echo "const SHOTS=[$N];" >> scenes/de-mai.js; cat $S/dm-duoi.js >> scenes/de-mai.js
