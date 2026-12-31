cd /home/user/zico/studio; S=/home/user/zico/studio/cong-cu/lam-viec/cu; L=$(ls $S/cn-[1-9].js)
N=$(cat $L | grep -oE "^const S[0-9]+=" | grep -oE "S[0-9]+" | sed 's/^/.../' | paste -sd,); cat $S/cn-dau.js $L > scenes/cho-noi.js; echo "const SHOTS=[$N];" >> scenes/cho-noi.js; cat $S/cn-duoi.js >> scenes/cho-noi.js
