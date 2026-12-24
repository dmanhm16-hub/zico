# Extreme Stories of Revenge from History

Video hoạt hình người que, 1920x1080, 24 fps, hai bản: tiếng Việt và tiếng Anh. Toàn bộ hình, nhạc và hiệu ứng được tạo bằng code.

| File | Việc |
| --- | --- |
| `script.json` | Kịch bản song ngữ. `say_*` là cách đọc riêng cho giọng AI |
| `voices.json` | Phân vai: giọng, cao độ (nửa cung), tốc độ |
| `lib.js` | Người que, biểu cảm, mũ, đạo cụ |
| `scenes1.js`, `scenes2.js` | Hoạt cảnh và mốc hiệu ứng âm thanh |
| `props.js` | Cảnh nền, đạo cụ, con vật dùng chung cho các video sau |
| `tts.py`, `post.py` | Thu giọng, chọn bản rõ nhất, xử lý giọng |
| `audio.py` | Nhạc nền, hiệu ứng, trộn âm |
| `orchestra.py` | Dàn nhạc cho cảnh có `cue`: chép nốt các bản hết bản quyền, chơi bằng FluidSynth. Chạy thẳng để kiểm tra đủ phách |
| `timeline.js`, `render.js`, `thumb.js`, `build.sh` | Ghép thời gian, render, thumbnail, xuất file |

## Dựng lại

```bash
npm install && export WORK=$PWD/work
apt install fluidsynth fluid-soundfont-gm
pip install kokoro-onnx vieneu faster-whisper soundfile scipy mido   # kèm ffmpeg có rubberband
# Đặt vào $WORK/models: kokoro.onnx, voices.bin (bản phát hành model-files-v1.0 của thewh1teagle/kokoro-onnx)
# và thư mục whisper/ (Systran/faster-whisper-small)
python tts.py vi 2 0 1 && python post.py vi chon 0 1 && python post.py vi xuly
./build.sh vi
```

Đổi thoại: sửa `script.json`, xóa file thô của câu đó trong `$WORK/raw/<ngôn ngữ>/`, rồi chạy lại từ `tts.py`.

Bộ máy này cũng dựng `../urban-legends-video` và `../vigilante-video`: đặt `PROJ` là thư mục kịch bản, `NAME` là tên file xuất.

## Nguồn và độ chính xác

- Caesar và cướp biển: Plutarch, *Caesar* 1-2
- Phiên tòa xác chết: năm 897, Giáo hoàng Stêphanô VI và Formosus
- Jeanne de Clisson: thế kỷ 14; tàu đen buồm đỏ và chuyện chừa người sống phần nhiều là giai thoại
- Thành Cát Tư Hãn và Khwarazm: Juvayni và các sử gia cùng thời; con số 100.000 quân là ước lượng
- Olga: *Biên niên sử Rus (Primary Chronicle)*; nhiều chi tiết mang tính truyền thuyết

Lời thoại nhân vật là hư cấu để gây cười. Riêng câu Olga hỏi về "vinh dự" phỏng theo biên niên sử.

## Giấy phép

Phông chữ Bangers, Mali, Patrick Hand: SIL OFL. Giọng Kokoro-82M và VieNeu-TTS v3: Apache 2.0.
