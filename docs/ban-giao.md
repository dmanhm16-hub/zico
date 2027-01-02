# Bàn giao dự án Xóm Lá (đọc file này trước khi làm tiếp)

> **Chủ kênh dặn ngày 1/1/2027:** từ tập 34 đổi bối cảnh, lên thành thị hoặc đi nơi khác, không quanh quẩn trong xóm nữa. Mỗi tập mới: đề xuất vài chủ đề, vài nơi cho chủ kênh chọn.
>
> **KHÔNG để nhân vật và phụ kiện dính vào nhau** (chủ kênh nhắc lại nhiều lần): đọc mục "CHỐNG DÍNH" cuối SKILL.md, `soat-xuyen.mjs` sạch rồi mới dựng, rồi soi mắt cả 45 cảnh.

- **Dự án:** kho GitHub `dmanhm16-hub/zico`, kênh TikTok **Xóm Lá**, phim hoạt hình 3D dọc.
- **Nhánh riêng của dự án:** `xom-la` (đủ mã nguồn, giọng, nhạc, kịch bản). Nhánh `main` chỉ có README. Nhánh làm việc mới phải tách từ `xom-la`; xong mỗi tập thì đưa trở lại `xom-la`. Nhánh cũ `claude/admiring-brown-im98ha` giống hệt lúc bàn giao.
- **Đã xong:** tập 1–38 (từ tập 32 dựng bằng máy v5; tập 34 "Tầng mười ba", 35 "Chuyến xe buýt cuối"). Giọng Tí Mập, chị Lành, anh Tám, bà Mười, chú Bảy, chú Năm (kiểu 2), chị Út (kiểu 1) chủ kênh ĐÃ CHỐT 1/1/2027. **Tập 36 "Tiệm sửa đồ chơi" ĐÃ GIAO 2/1/2027**, giọng chốt: ông Vít kiểu 1, cô Nhi kiểu 2. **Tập 37 "Quầy đồ thất lạc" ĐÃ GIAO 2/1/2027** (`docs/kich-ban-quay-do-that-lac.md`), giọng chốt: ông Đợi kiểu 2, bà Sen kiểu 2 (`loi37.py 2 2` rồi `ghim37.py cũ.giong.json` để giữ nguyên mốc giây). Mẫu khối ở `studio/src/nha-ga.js`, cảnh ở `studio/cong-cu/lam-viec/qd-*.js`. **Tập 38 "Ngọn đèn nháy ba cái" ĐÃ GIAO 2/1/2027** (`docs/kich-ban-ngon-den-nhay-ba-cai.md`); khối ở `studio/src/hai-dang.js`, `kho-nhan-vat.js`, cảnh ở `studio/cong-cu/lam-viec/hd-*.js`. Giọng ĐÃ CHỐT: ông Thức kiểu 1, ông Sáng kiểu 2, thằng Chớp kiểu 1 (`loi38.py 1 2 1` rồi `ghim38.py cũ.giong.json`). **Tập 39 "Lớp học một học trò"** (`docs/kich-ban-lop-hoc-mot-hoc-tro.md`): chủ kênh đã chọn chủ đề, kịch bản viết 2/1/2027, CHỜ DUYỆT; chưa thu giọng. Giọng mới cần cho chủ kênh chọn: cô Mây, thằng Sín. Ý còn để dành: thùng xốp biết lạnh trên tàu đêm. Tập 33 còn nhiều chỗ dính nhau; đã đề nghị sửa, chủ kênh chưa trả lời, không tự sửa. "Nồi bánh gõ cửa" (`docs/kich-ban-noi-banh.md`) để dành.

- **Máy dựng v5 (1/1/2027):** nâng cấp lớn về đồ hoạ, cử động, thêm 8 nhân vật. Cách dùng ở mục "MÁY DỰNG v5" và "BÀI HỌC TẬP 32" trong SKILL.md. Dùng từ tập 32; tập 1–31 không đổi.

## Đọc theo thứ tự
1. `.claude/skills/phim-hoat-hinh-3d/SKILL.md`: toàn bộ yêu cầu của chủ kênh và các lỗi đã gặp.
2. `docs/kich-ban-ngon-den-nhay-ba-cai.md`: mẫu kịch bản mới nhất. `docs/dang-tiktok-tap-38.md`: mẫu bài đăng. Bản gộp tiêu đề, mô tả 38 tập: `docs/xom-la-tieu-de-mo-ta-38-tap.txt`, (thêm tập mới vào đây). Trên Drive, thư mục phim: một Google Doc gộp 31 tập đầu, từ tập 32 mỗi tập một Google Doc riêng tên "Xóm Lá - Tập N: tiêu đề và mô tả".
3. `studio/cong-cu/lam-viec/hd-*.js`, `studio/src/hai-dang.js` (tập 38: hải đăng, biển đêm, ghe câu mực), `dc-*.js`, `studio/src/do-choi.js`, `studio/src/tiem-do-choi.js` (tập 36: đồ chơi dây cót, tiệm, chợ đêm), `xb-*.js`, `studio/src/xe-buyt.js` (xe buýt, trạm, quán cơm tấm, bến xe, mèo Bến), `cx-*.js`, `studio/src/chung-cu.js` (thang máy, hành lang, phòng, thành phố đêm), `studio/src/xom-gia.js` (xóm giả, dừa chai, khăn len), `cv-*.js`, `studio/src/cho-ven.js` (chó, xương, bông), `bk-*.js`, `studio/src/binh-tra.js`: mẫu dựng cảnh mới nhất (máy v5).

## Cách chủ kênh muốn làm việc
- Trả lời bằng tiếng Việt. Viết kịch bản cho xem, chờ chữ "duyệt" rồi mới thu giọng và dựng.
- "Đạo diễn khó tính": 3 giây đầu bí ẩn, cuốn hút; nhịp nhanh, khoảng 3 giây một cảnh; mỗi cảnh một ý máy quay riêng; đồ hoạ bằng hoặc hơn tập 1; không sửa lại các tập cũ.
- Phóng to TẤT CẢ các cảnh (ít nhất 6 khung mỗi cảnh, rộng từ 324 px), sửa kỹ rồi mới gửi.
- Giữ giọng kể gốc: 150 Hz, lên xuống 6 nửa cung, nhấn nhá tinh nghịch, không gồng, không khàn. Vịt kêu "Quạc!". Dùng "Ớ", không dùng "Á".
- Nhạc: bản 3 guitar đồng quê (`"dango":{"v":3}`), vui, không ru ngủ.
- Lỗi hay bị chê: đồ vật lơ lửng, tay chân thẳng đơ, chân cắm xuống đất, nhân vật dính nhau, chữ hay đồ vật che mặt, mặt bị cắt mép, dây lơ lửng, lộ lõi dưới lông.
- Gửi mỗi tập: bản chính 1080x1920, bài đăng TikTok, và bản nhẹ dưới 7 MB lên thư mục phim trên Google Drive.
- Kịch bản để dành: `mot-sang-khon`, `ai-nuoi-ai`, `cai-lu`, `de-danh-oc-sen-bo-ngang` (trong `docs/kich-ban-*.md`).

## Giọng (Speko, `cartesia:sonic-3.6`)
| Vai | Giọng |
|---|---|
| Người kể | giọng nhân bản "Giọng kể chuyện", lấy mã bằng `voice_clones_list`; thu xong chạy `nhan-nha.py thu.wav ke-hoach.json ra.wav 150 6 220` |
| Tèo | `8e8f222d-c817-4cc5-822b-8bf76ca7e98d` |
| Ông Sáu, anh Hai | `0e58d60a-2f1a-4252-81bd-3db6af45fb41` |
| Chị Lành | `8e8f222d-c817-4cc5-822b-8bf76ca7e98d` (kiểu 1) |
| Anh Tám | `0e58d60a-2f1a-4252-81bd-3db6af45fb41` (kiểu 1) |
| Bà Mười | `935a9060-373c-49e4-b078-f4ea6326987a` (kiểu 1, `BM` trong `giong_vai.py`) |
| Chú Bảy bảo vệ | `0e58d60a-2f1a-4252-81bd-3db6af45fb41` (kiểu 1, `CB` trong `giong_vai.py`) |
| Chú Năm tài xế | `Iapetus` (`google-tts`, kiểu 2, `CN2` trong `giong_vai.py`), kèm lời dặn giọng Nam Bộ trầm, hiền |
| Chị Út cơm tấm | `935a9060-373c-49e4-b078-f4ea6326987a` (kiểu 1, `CU` trong `giong_vai.py`) |
| Ông Vít, cô Nhi (tập 36) | `OV`, `NH` trong `giong_vai.py` và `loi36.py` (ông Vít kiểu 1, cô Nhi kiểu 2, ĐÃ CHỐT; `loi36.py 1 2`) |
| Ông Đợi, bà Sen (tập 37) | `OD2`, `BS2` trong `giong_vai.py` và `loi37.py` (kiểu 2 cả hai, ĐÃ CHỐT) |
| Ông Thức, ông Sáng, thằng Chớp (tập 38) | `UT`/`UT2`, `SG`/`SG2`, `CH`/`CH2` trong `giong_vai.py` và `loi38.py` (ĐÃ CHỐT: ông Thức 1, ông Sáng 2, thằng Chớp 1) |
| Tí Mập | `b8cd71e3-bc14-4538-a530-d6314731c036` (kiểu 1) |
| Bà Tư, Mận | `935a9060-373c-49e4-b078-f4ea6326987a` |
| Bi, Na | `b8cd71e3-bc14-4538-a530-d6314731c036` |

Xem số dư trước khi thu. Nếu đổi cả tài khoản Speko thì tạo lại giọng kể từ `giong-goc.wav` trong thư mục Drive "Xóm Lá - Giọng gốc" (chủ kênh đã có sự đồng ý của chủ giọng).

## Dựng một tập
1. Cài: `cd studio && npm i`; `pip install numpy scipy soundfile opencv-python-headless praat-parselmouth`; `apt-get install -y fluidsynth musescore-general-soundfont` (tiếng guitar thu thật).
2. Lời: `scenes/<phim>.loi.json`, rồi `python3 giong_vai.py <phim>` ra mốc thời gian và `out/audio.wav`.
3. Tiếng: `scenes/<phim>.nen.json`, rồi `python3 nen.py <phim>` ra `out/am-thanh.wav`; chép ra tên riêng vì lần sau bị ghi đè.
4. Hình: bộ lệnh tập 26–31 ở `studio/cong-cu/lam-viec/`. Tập 31 gồm các mảnh `hg-*.js`:
   - `ghep31.sh` ghép mảnh thành `scenes/hat-gao-be.js`; `sua.py` thay chữ an toàn trong mảnh; `thieu31.py` tìm hàm chưa khai báo.
   - `t31.sh "11,38" ".2,.5,.9" out/a.jpg cột rộng cao` xem thử cảnh.
   - `lam31.sh` dựng cả phim; `va31.sh "16,25"` chỉ dựng lại vài cảnh rồi ghép, soát và nén; `xem31.py 1,2,3 out/x.jpg` tấm soi lớn.
   - Làm tập mới: chép bộ này, đổi số tập, tên phim và chữ viết tắt `hg`. Đường dẫn trong lệnh giả định dự án nằm ở `/home/user/zico`.
5. Dựng khoảng 85–140 khung mỗi phút (30–50 phút một tập). Không chạy hai lượt dựng cùng lúc.

## Tiếng đã lưu trong `studio/kho-tieng/`
- `giong/`: 365 file lời thu của mọi tập (FLAC, không mất chất lượng). Khôi phục để dùng lại: `cd studio && python3 kho-tieng/khoi-phuc.py` (ra `out/giong/`), rồi mới chạy `giong_vai.py`, `nen.py`.
- `giong-goc/`: `giong-goc-mau.wav` là mẫu để tạo lại giọng kể trên Speko; `giong-goc-hien-tai-150Hz.flac` là tiếng chuẩn đang dùng, để nghe đối chiếu.
- `nhac/`: `nhac-guitar-quay-ban-3-DANG-DUNG` là nhạc nền hiện tại (tập 26 trở đi; `nhac_dan3.py` tự viết lại cho khớp từng phim). **Từ tập 35 nhạc phải theo cảm xúc từng cảnh** bằng `studio/nhac_canh.py` (bản 4): ban guitar này chỉ còn dùng cho cảnh vui, xem mục NHẠC THEO CẢNH trong SKILL.md, và nhạc chủ đề điện tử.
- `tieng-tung-tap/`: tiếng hoàn chỉnh từng tập, tách nguyên từ phim đã giao. Chỉ sửa hình thì ghép thẳng: `ffmpeg -i hinh.mp4 -i tap-XX.m4a -map 0:v -map 1:a -c copy phim.mp4`.

`studio/anh-bia/`: ảnh bìa các tập và ảnh kênh. `studio/cong-cu/lam-viec/cu/`: lệnh và mảnh cảnh của các tập trước 26, giữ để tra cứu.

## KHÔNG có trên GitHub
Phim đã dựng (`studio/out/`, không lưu trong kho): bản chính gửi thẳng chủ kênh, bản nhẹ ở thư mục phim trên Google Drive. Trước khi ghi "đã lên Drive", mở thư mục kiểm tra lại: lần bàn giao 31/12 ghi đủ 31 tập nhưng trên Drive chưa có tập 31.

Kho `zico` là kho chung và CÔNG KHAI, mỗi dự án một nhánh; không đụng vào nhánh của dự án khác. Tải nhanh: `git clone --single-branch --depth 1 -b xom-la <địa chỉ kho>`.
