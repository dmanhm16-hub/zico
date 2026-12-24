# Khi chưa kết nối ElevenLabs / Epidemic Sound

Dự án mẫu chạy được từ đầu đến cuối: `videos/cat-sun/`. Sao chép rồi sửa.

| Bước | Lệnh / file | Ghi chú |
|---|---|---|
| Giọng | `tools/script.json` -> `tools/voice.py <model.onnx> <voices.npz> <project> [voice]` | Kokoro-82M (Apache-2.0). Giọng kênh: **`am_puck`** (~203 WPM). Xuất `vo.wav` + `words.json` có mốc từng từ |
| Mốc từ | tạo lại `words.js` từ `words.json` | `film.js` lấy mọi điểm cắt cảnh từ đây, đổi giọng là hình tự khớp lại |
| Nhạc | `tools/music.py words.json bed.wav FluidR3_GM.sf2` | nhạc tự soạn, đổi theo từng hồi |
| SFX + mix | `tools/mix.py <project> bed.wav assets/audio/mix.wav` | SFX tổng hợp, tự hạ nhạc dưới giọng, -14.1 LUFS |
| Render | `npx hyperframes render <project> -o out.mp4 --no-browser-gpu -w 4` | |

Nếu có ElevenLabs: chỉ thay `vo.wav` và lấy lại mốc từ. Nói rõ với người dùng khi đang dùng giọng/nhạc thay thế.

Bài học khi dựng hình:
- Mặt nhân vật phải nằm trên y = 60%, vì phụ đề ở y = 67%.
- Vật liệu phát sáng vàng cần `toneMapped: false`, nếu không sẽ ngả hồng.
- Manh mối phải có mặt ở khung hình 0 nhưng bị vật khác lấn át (quầng sáng che vân len).
- Câu quá ngắn dễ bị TTS nuốt chữ: nghe lại bằng whisper, câu nào sai thì viết lại.
