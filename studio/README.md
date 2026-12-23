# studio: bộ dựng video dùng chung cho kênh なるホー研究所

Mỗi tập là một thư mục trong `ep/`. Chạy các lệnh từ bên trong thư mục tập:

1. `python3 ../../voice.py`: đọc `script.txt` bằng VOICEVOX (engine phải chạy ở cổng 50021)
2. `python3 ../../audio.py`: soạn nhạc, hiệu ứng và trộn tiếng
3. `python ../../layers.py art <thư mục Depth-Anything-V2>`: tách tranh thành 3 lớp chiều sâu
4. `node ../../render.js thumb` rồi `node ../../render.js`: xuất `thumbnail.jpg` và `video.mp4`
5. `python3 ../../text.py`: tạo phụ đề và `UPLOAD.md` từ `upload.json`

`ep/meta.py` sinh `meta.json` (tiêu đề, phụ kiện nhân vật, thumbnail). `shots.py` in các mốc giây để chụp thử bằng `render.js still`.
`video-light.mp4` là bản nén để lưu trên GitHub; bản đầy đủ `video.mp4` không được commit vì vượt 100 MB.
