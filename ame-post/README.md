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

## Các tập
| Tập | Thư mục | Dựng lại |
|---|---|---|
| 1. あめふり郵便局 (8:44) | thư mục gốc | `./build.sh` |
| 2. サンタさんへ、ありがとう, tập Noel (8:15) | `ep2/` | `EP=ep2 WORK=$PWD/work2 ./build.sh` |

Mỗi tập có `story.py` (thoại), `score.py` (nhạc), `sfx.py` (hiệu ứng), `shots.js` (từng cảnh), `voice/`, `output/`. Công cụ, nhân vật và bối cảnh dùng chung. Mỗi tập cần một thư mục `WORK` riêng: `voice/`, `seg/` và `timeline.json` không dùng chung được, còn `venv`, `models`, `fonts`, `node_modules` thì có thể tạo liên kết (`ln -s`) từ tập trước.

## Làm tập mới
Chép `ep2/` thành `ep3/`, viết lại các file trên rồi chạy `EP=ep3 ./build.sh`.

## Giấy phép nguồn dùng trong phim
- Giọng 小春音アミ / あみたろ: [あみたろの声素材工房](https://amitaro.net/), dùng thương mại được, bắt buộc ghi credit, không dùng cho nội dung 18+, tôn giáo hay chính trị.
- Giọng JVNV: CC BY-SA 4.0. Font Zen Maru Gothic, Kiwi Maru, Klee One, Yusei Magic: SIL OFL. FluidR3 GM: MIT.
