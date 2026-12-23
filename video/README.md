# Điều gì xảy ra nếu bạn không ngủ nữa?
Video hoạt hình giải thích 1920x1080, 30fps, dựng hoàn toàn bằng code.

- `script.json`: lời thoại (`s` = cảnh, `t` = câu đọc, `gap` = khoảng nghỉ sau câu)
- `render.js`: hình ảnh, `mix.py`: nhạc + hiệu ứng + phụ đề, `tts.py`: giọng đọc
- Dựng lại: `npm i && pip install vieneu "tokenizers<0.23" scipy && ./build.sh "Phạm Tuyên"`
  (giọng nam khác: Mạnh Dũng, Thanh Bình, Minh Quân; dùng giọng tự thu: `VOICE_DIR=thư_mục_wav ./build.sh`)
- `khong-ngu.mp4`: bản ngang; `khong-ngu-shorts.mp4`: bản dọc 1080x1920, phụ đề gắn sẵn (`VERTICAL=1 node render.js ...`)
- `voice/`: lời đọc đang dùng trong video (`VOICE_DIR=voice ./build.sh` để dựng lại y hệt). Giọng: VieNeu-TTS v3 Turbo, "Phạm Tuyên" (Apache 2.0)
- Font: Baloo 2, Patrick Hand (SIL OFL)
