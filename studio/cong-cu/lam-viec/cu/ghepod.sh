cd /home/user/zico/studio; S=/home/user/zico/studio/cong-cu/lam-viec/cu; L=$(ls $S/od-[1-9].js)
N=$(cat $L | grep -oE "^const S[0-9]+=" | grep -oE "S[0-9]+" | sed 's/^/.../' | paste -sd,); cat $S/od-dau.js $S/od-0.js $L > scenes/ong-demo.js; echo "const SHOTS=[$N];" >> scenes/ong-demo.js; cat $S/od-duoi.js >> scenes/ong-demo.js
