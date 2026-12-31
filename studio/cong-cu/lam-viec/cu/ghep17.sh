cd /home/user/zico/studio; S=/home/user/zico/studio/cong-cu/lam-viec/cu; L=$(ls $S/mc-[1-9].js)
N=$(cat $L | grep -oE "^const S[0-9]+=" | grep -oE "S[0-9]+" | sed 's/^/.../' | paste -sd,); cat $S/mc-dau.js $L > scenes/may-con.js; echo "const SHOTS=[$N];" >> scenes/may-con.js; cat $S/mc-duoi.js >> scenes/may-con.js
