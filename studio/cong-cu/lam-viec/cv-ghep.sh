# Ghép tập 33: bash cv-ghep.sh
cd "$(dirname "$0")/../.."; bash cong-cu/lam-viec/v5-ghep.sh con-cho-chon-loi-hua cv-0.js $(cd cong-cu/lam-viec; ls cv-[1-9].js; ls cv-g*.js | grep -v ghep) cv-duoi.js
