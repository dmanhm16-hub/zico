# あめふり郵便局 (Bưu điện Ngày Mưa)

Phim hoạt hình gốc tiếng Nhật, 8 phút 44 giây, 1920×1080, 24 fps. Hình vẽ, nhạc và hiệu ứng âm thanh đều sinh bằng code; giọng nói dùng Style-Bert-VITS2.

| Đường dẫn | Nội dung |
|---|---|
| `output/` | Video 720p (bản 1080p do `build.sh` xuất ra, quá 100 MB nên không commit), thumbnail, phụ đề Nhật/Việt, nội dung đăng YouTube |
| `story.py` | Kịch bản Nhật + bản dịch Việt, phân vai, nhịp nghỉ |
| `tts.py`, `check_asr.py`, `retake.sh`, `pick.py` | Lồng tiếng, nghe lại bằng Whisper, thu lại câu yếu |
| `timeline.py` | Ghép thoại thành timeline và dữ liệu khớp miệng |
| `render/` | `chars.js` nhân vật, `sets.js` bối cảnh, `shots.js` từng cảnh, `render.js` xuất khung hình |
| `music.py`, `mix.py`, `check_mix.py` | Nhạc nền, hiệu ứng, hoà âm, kiểm tra âm lượng |
| `setup.sh`, `build.sh` | Cài công cụ / dựng lại toàn bộ phim |

## Dựng lại
```bash
export WORK=$PWD/work     # nơi chứa model, font, file trung gian (~3 GB)
./setup.sh && ./build.sh
```
`voice/` chứa đúng các bản thu dùng trong phim. Muốn lồng tiếng lại từ đầu thì xoá `voice/` và `work/voice/` trước khi chạy `build.sh`.

Xem thử một khung hình: `node render/render.js still out.png 130`

## Làm tập mới
Sửa `story.py` (thoại) và thêm cảnh trong `render/shots.js`; nhân vật và bối cảnh dùng lại được.

## Giấy phép nguồn dùng trong phim
- Giọng 小春音アミ / あみたろ: [あみたろの声素材工房](https://amitaro.net/), dùng thương mại được, bắt buộc ghi credit, không dùng cho nội dung 18+, tôn giáo hay chính trị.
- Giọng JVNV: CC BY-SA 4.0. Font Zen Maru Gothic, Kiwi Maru, Klee One, Yusei Magic: SIL OFL. FluidR3 GM: MIT.
