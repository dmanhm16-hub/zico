cd /home/user/zico/studio; S=/home/user/zico/studio/cong-cu/lam-viec/cu; L=$(ls $S/rm-[1-9].js)
N=$(cat $L | grep -oE "^const S[0-9]+=" | grep -oE "S[0-9]+" | sed 's/^/.../' | paste -sd,); cat $S/rm-dau.js $L > scenes/remote.js; echo "const SHOTS=[$N];" >> scenes/remote.js; cat $S/rm-duoi.js >> scenes/remote.js
