# Điều gì xảy ra nếu bạn không ngủ nữa?
Video hoạt hình giải thích 1920x1080, 30fps, dựng hoàn toàn bằng code.

- `script.json`: lời thoại (`s` = cảnh, `t` = câu đọc, `gap` = khoảng nghỉ sau câu)
- `render.js`: hình ảnh, `mix.py`: nhạc + hiệu ứng + phụ đề, `tts.py`: giọng đọc
- Dựng lại: `npm i && pip install piper-tts numpy scipy && ./build.sh vi_VN-vais1000-medium.onnx`
  (giọng tải tại huggingface.co/rhasspy/piper-voices, thư mục `vi/vi_VN/vais1000/medium`)
- `khong-ngu.mp4`: bản ngang; `khong-ngu-shorts.mp4`: bản dọc 1080x1920, phụ đề gắn sẵn (`VERTICAL=1 node render.js ...`)
- Font: Baloo 2, Patrick Hand (SIL OFL)
