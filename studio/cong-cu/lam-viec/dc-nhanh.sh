# xem nhiều cảnh, tự lưu: bash dc-nhanh.sh "<cảnh>" "<tỉ lệ>" ra.jpg cột   (không ghép lại)
cd "$(dirname "$0")/../.."; GHEP=0 bash cong-cu/lam-viec/dc-t.sh "$1" "$2" "$3" "$4" ${5:-432} ${6:-768} 2>&1 | head -12
