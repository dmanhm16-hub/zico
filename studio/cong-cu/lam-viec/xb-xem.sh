# xem nhiều cảnh một lượt: bash xb-xem.sh "4,5,6" ["tỉ lệ"] ; mỗi cảnh một hàng
cd "$(dirname "$0")/../.."; bash cong-cu/lam-viec/xb-t.sh "$1" "${2:-0.06,0.25,0.42,0.6,0.8,0.97}" out/a.jpg 6 432 768 2>&1 | head -12
