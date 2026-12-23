# Trí khôn của ta đây — hoạt hình TikTok dài (9:16)

Truyện dân gian Việt Nam, vẽ theo tinh thần tranh Đông Hồ. Toàn bộ hình, nhạc và tiếng động được tạo bằng mã.

| Tệp | Việc |
|---|---|
| `script.json` | Kịch bản, phân vai, giọng, khoảng nghỉ |
| `tts.py` | Thu giọng (VieNeu-TTS v3 Turbo), chọn lượt rõ nhất bằng PhoWhisper |
| `align.py` | Lấy mốc thời gian từng từ cho phụ đề |
| `timeline.py` | Dòng thời gian chung cho hình và tiếng |
| `audio.py` | Nhạc ngũ cung, tiếng động, trộn âm (−14 LUFS) |
| `render/` | Nhân vật, bối cảnh, phân cảnh (canvas) |
| `build.sh` | Dựng và ghép ra `tri-khon-cua-ta-day.mp4` |

## Dựng lại

```bash
npm install                                  # @napi-rs/canvas
pip install vieneu faster-whisper scipy soundfile   # cần thêm ffmpeg có rubberband
python tts.py && python align.py && python timeline.py && python audio.py && bash build.sh
node render/render.js still thu.png 4 0 12 63 123   # xem thử vài khung hình
```

Chỉ sửa hình thì chạy lại `build.sh`; sửa lời thì chạy lại từ `tts.py --only <mã câu>`.

## Bản quyền

- Cốt truyện: truyện dân gian. Hình, nhạc, tiếng động: tự tạo.
- Giọng đọc AI: VieNeu-TTS v3 Turbo (Apache-2.0).
- Phông chữ: Dela Gothic One, Be Vietnam Pro (SIL OFL 1.1).
