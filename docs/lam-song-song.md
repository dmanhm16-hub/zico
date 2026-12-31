# Làm song song bằng một phiên Claude khác

Bắt đầu từ `docs/ban-giao.md`, file đó mới và đầy đủ hơn.

Dự án: `dmanhm16-hub/zico`. Mã nguồn phim nằm ở nhánh `claude/admiring-brown-im98ha`; nhánh `main` chỉ có README.

**Trước khi làm:** đọc `.claude/skills/phim-hoat-hinh-3d/SKILL.md` (toàn bộ yêu cầu của chủ kênh), rồi `docs/kich-ban-cho-noi.md` làm mẫu. Chạy `cd studio && npm i`.

**Tránh giẫm chân nhau**
- Mỗi phiên một tập khác nhau, một nhánh riêng tách từ nhánh trên. Không đẩy lên nhánh của phiên kia.
- Đồ mới để trong file mới (`scenes/<phim>.js`, `src/<phim>.js`). Hạn chế sửa `src/main.js`, `src/nhan-vat.js`, `src/ve4.js`, `nen.py`, `giong_vai.py` vì cả hai phiên cùng dùng.
- Hai phiên dùng chung số dư Speko: xem số dư trước khi thu.

**Không có trên GitHub:** phim đã render (`studio/out/`). Giọng đã thu nằm ở `studio/kho-tieng/`. Mẫu giọng gốc và ghi chú cách dùng giọng ở Google Drive, thư mục "Xóm Lá - Giọng gốc". Giọng kể chuyện: lấy từ `voice_clones_list` của Speko, KHÔNG thay giọng khác.

**Công cụ** (`studio/cong-cu/`): `canh.sh` xem thử cảnh, `xem.sh` xem thử theo giây, `lan.py` tìm chỗ nhạc lấn lời, `do-giong.py` và `cum-tu.py` đo giọng, `nhe.sh` nén bản nhẹ cho Drive, `mau-loi.py` và `mau-nhac.py` làm mẫu.
