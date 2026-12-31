cd /home/user/zico/studio; S=/home/user/zico/studio/cong-cu/lam-viec/cu; L=$(ls $S/ge-[1-9].js)
N=$(cat $L | grep -oE "^const S[0-9]+=" | grep -oE "S[0-9]+" | sed 's/^/.../' | paste -sd,); cat $S/ge-dau.js $L > scenes/gieng.js; echo "const SHOTS=[$N];" >> scenes/gieng.js; cat $S/ge-duoi.js >> scenes/gieng.js
