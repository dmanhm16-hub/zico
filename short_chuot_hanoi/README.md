# Short hoạt hình: "Hà Nội trả tiền diệt chuột... và chuột còn nhiều hơn"

Video dọc 1080×1920, dài 57 giây, làm theo thể loại **true-story cartoon short**
(kiểu Ricks Clips): kể một chuyện có thật nhưng khó tin, mở bằng hook, có cú twist và câu chốt.

**File video:** `out/chuot_hanoi_1902.mp4`

## Câu chuyện (có thật)
Năm 1902, chính quyền Pháp ở Hà Nội treo thưởng 1 xu cho mỗi đuôi chuột nộp lên.
Người dân bắt chuột, cắt đuôi rồi thả ra cho chúng đẻ tiếp, thậm chí có người nuôi chuột.
Chương trình bị hủy, và năm 1903 dịch hạch bùng phát.
Nguồn: nhà sử học Michael G. Vann, *"Of Rats, Rice, and Race: The Great Hanoi Rat Massacre"*.

## Cấu trúc video
| Cảnh | Nội dung |
|---|---|
| Hook | "Năm 1902, Hà Nội trả tiền cho người dân để diệt chuột. Và kết quả là... chuột còn nhiều hơn." |
| Bối cảnh | Cống ngầm hiện đại → chuột kéo đến → hàng vạn con |
| Leo thang | Thuê thợ bắt 20.000 con/ngày → ông quan nghĩ ra "1 đuôi = 1 xu" |
| Twist | Chuột **không có đuôi** chạy khắp phố → cắt đuôi rồi thả → trại nuôi chuột |
| Hậu quả | Chương trình bị hủy, dịch hạch 1903 |
| Câu chốt | "Khi bạn trả tiền cho đuôi chuột... bạn sẽ có rất nhiều đuôi chuột." |

## Dựng lại / chỉnh sửa
```bash
apt-get install -y espeak-ng ffmpeg
pip install pycairo numpy
python3 make_video.py --preview   # xuất ảnh mẫu từng cảnh vào out/preview/
python3 make_video.py             # dựng video hoàn chỉnh (~40 giây trên 4 nhân CPU)
```
- `script.py`: lời thoại và phụ đề. Sửa ở đây là thời lượng, phụ đề và giọng đọc tự cập nhật theo.
- `draw.py`: nhân vật (chuột, quan Pháp, người đội nón lá), bối cảnh (phố Hà Nội, cống ngầm, văn phòng, trại chuột).
- `make_video.py`: giọng đọc, dòng thời gian, hoạt cảnh, phụ đề tô sáng từng chữ, nhạc nền và hiệu ứng âm thanh tự tổng hợp.

Giọng đọc hiện dùng espeak-ng (máy, chưa tự nhiên). Để có giọng hay hơn, thu âm hoặc tạo giọng
bằng TTS khác (ElevenLabs, FPT.AI, Vbee, CapCut...) theo lời trong `script.py`, lưu thành
`out/tmp/v_<cảnh>_<câu>.wav` (ví dụ `v_00_0.wav`), rồi chạy lại `make_video.py`:
thời lượng và phụ đề sẽ tự khớp theo file giọng mới.
