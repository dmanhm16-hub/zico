cd /home/user/zico/studio; S=/home/user/zico/studio/cong-cu/lam-viec/cu; L=$(ls $S/ct-[1-9].js)
N=$(cat $L | grep -oE "^const S[0-9]+=" | grep -oE "S[0-9]+" | sed 's/^/.../' | paste -sd,); cat $S/ct-dau.js $S/ct-0.js $L > scenes/can-trang.js; echo "const SHOTS=[$N];" >> scenes/can-trang.js; cat $S/ct-duoi.js >> scenes/can-trang.js
