cd /home/user/zico/studio; S=/home/user/zico/studio/cong-cu/lam-viec/cu; L=$(ls $S/cb-[1-9].js)
N=$(cat $L | grep -oE "^const S[0-9]+=" | grep -oE "S[0-9]+" | sed 's/^/.../' | paste -sd,); cat $S/cb-dau.js $L > scenes/cai-bong.js; echo "const SHOTS=[$N];" >> scenes/cai-bong.js; cat $S/cb-duoi.js >> scenes/cai-bong.js
