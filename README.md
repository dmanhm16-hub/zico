# zico: A Very Stupid Christmas

Phim hoạt hình người que hài Giáng sinh, thoại và phụ đề tiếng Anh, khổ dọc 1080x1920.
Xem: [`a-very-stupid-christmas.mp4`](a-very-stupid-christmas.mp4)

Toàn bộ phim được tạo bằng code:

| File | Việc |
|---|---|
| `src/script.json` | Lời thoại, giọng đọc, tốc độ, màu phụ đề |
| `src/tts.py` | Lồng tiếng (Kokoro TTS) và phần hát (WORLD vocoder) |
| `src/ink.js`, `src/cast.js` | Nét vẽ tay và các nhân vật |
| `src/scenes.js` | Cảnh phim: thời điểm, hành động, máy quay |
| `src/mix.py` | Nhạc Giáng sinh, hiệu ứng âm thanh, trộn tiếng |
| `src/render.js` | Xuất khung hình; chế độ `sheet` để xem nhanh ảnh mẫu |

Dựng lại: `./build.sh` (thêm `SKIP_TTS=1` nếu không đổi lời thoại). Cần node, python3, ffmpeg.

Bản quyền: giai điệu là dân ca Giáng sinh thuộc phạm vi công cộng, nhạc và hiệu ứng tự tổng hợp.
Giọng: Kokoro-82M (Apache-2.0). Font: Luckiest Guy (Apache-2.0).
