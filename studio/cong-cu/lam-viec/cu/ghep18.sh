cd /home/user/zico/studio; S=/home/user/zico/studio/cong-cu/lam-viec/cu; L=$(ls $S/cn8-[1-9].js)
N=$(cat $L | grep -oE "^const S[0-9]+=" | grep -oE "S[0-9]+" | sed 's/^/.../' | paste -sd,); cat $S/cn8-dau.js $S/cn8-0.js $L > scenes/cai-nut.js; echo "const SHOTS=[$N];" >> scenes/cai-nut.js; cat $S/cn8-duoi.js >> scenes/cai-nut.js
