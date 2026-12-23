# Video hoạt hình nhân vật Tí

- **Tập 1** (thư mục này): Điều gì xảy ra nếu bạn không ngủ nữa?
- **Tập 2** (`tap2/`): Điều gì xảy ra nếu bạn chỉ ăn mì tôm? Dựng lại: `EP=tap2 NAME=mi-tom VOICE_DIR=tap2/voice ./build.sh`; ảnh bìa: `EP=tap2 VERTICAL=1 node render.js cover tap2/bia-tiktok.png`
- **Tập mới**: tạo thư mục có `script.json` (lời thoại), `scenes.js` (cảnh vẽ), `sfx.py` (hiệu ứng, nhạc) theo mẫu `tap2/`

Video hoạt hình giải thích 1920x1080, 30fps, dựng hoàn toàn bằng code.

- `script.json`: lời thoại (`s` = cảnh, `t` = câu đọc, `gap` = khoảng nghỉ sau câu)
- `render.js`: hình ảnh, `mix.py`: nhạc + hiệu ứng + phụ đề, `tts.py`: giọng đọc
- Dựng lại: `npm i && pip install vieneu "tokenizers<0.23" scipy && ./build.sh "Mạnh Dũng"`
  (giọng nam khác: Phạm Tuyên, Thanh Bình, Minh Quân; dùng giọng tự thu: `VOICE_DIR=thư_mục_wav ./build.sh`)
- `khong-ngu.mp4`: bản ngang; `khong-ngu-shorts.mp4`: bản dọc 1080x1920, phụ đề gắn sẵn (`VERTICAL=1 node render.js ...`)
- `bia-tiktok.png`: ảnh bìa 1080x1920 (`VERTICAL=1 node render.js cover bia-tiktok.png`)
- `voice/`: lời đọc đang dùng trong video (`VOICE_DIR=voice ./build.sh` để dựng lại y hệt). Giọng: VieNeu-TTS v3 Turbo, "Mạnh Dũng" (Apache 2.0)
- Font: Baloo 2, Patrick Hand (SIL OFL)
