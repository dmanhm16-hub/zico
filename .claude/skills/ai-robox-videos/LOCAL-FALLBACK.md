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

## Speko (preferred over Kokoro when its connector is available)

- Voice: `Aiden`, `allowedProviders: {tts: ["alibaba"]}` (qwen3-tts-flash), then pitched up 4.3 semitones into a bright 12-year-old boy by `videos/cat-sun-v2/tools/voice_speko.py`. The user picked this voice and rejected `Alex` and the other adult male narrators. Keep it for every episode.
- Pace: 262 words per minute, as the user asked (this replaces the 195-210 target above).
- Bursts: the user wants sudden high-pitched emphasis and twists. List the loud words in `PUNCH` (3-4 = burst, 5-6 = twist), about one line in three, and leave 0.35-0.85 s of silence before a twist. The film, captions and mix read them from `words.json`.
- Call `audio.synthesize` once per act with a blank line between sentences and the loud words in CAPITALS. If one word is misheard, retake just that line as `line-<id>.flac`.
- Write numbers as words ("three hundred"). A script costs about $0.03.
- Music: when the user attaches a track, fit it with `videos/cat-sun-v2/tools/bed.py` in place of the generated bed. Keep the track, `mix.wav` and the render out of the public repository.
- ElevenLabs voices on Speko unlock only after the account's first top-up.
