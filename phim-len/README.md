# Cuộn Len Đỏ

Phim hoạt hình 3D 68 giây, nhân vật và bối cảnh đều "đan" bằng len, 1080p, 12 hình/giây kiểu stop-motion, có lời kể và phụ đề tiếng Việt.

- `KICH-BAN.md`: kịch bản phân cảnh
- `trang/`: trang xem phim (`cuon-len-do-av1.mp4` 1080p, `cuon-len-do.mp4` 720p H.264 cho máy cũ)
- `len.py`: mũi đan, sợi xe, lông tơ, cuộn len · `canh.py`: nhân vật, bối cảnh, ánh sáng · `phim.py`: diễn xuất và render
- `loi_ke.py`: lời kể · `nhac.py`: nhạc, tiếng động, trộn âm · `ghep.sh`: chỉnh màu, phụ đề, ghép phim

## Dựng lại

```sh
python3.13 -m venv v && v/bin/pip install bpy==5.3.1 numpy scipy pillow piper-tts
mkdir -p giong ke phong                   # giong: vi_VN-vais1000-medium.onnx + .json (rhasspy/piper-voices); phong: Baloo2.ttf (google/fonts)
v/bin/python loi_ke.py giong ke
v/bin/python nhac.py nhac.wav ke          # bỏ "ke" để có bản chỉ nhạc
v/bin/python phim.py khung 0 816          # khoảng 2,5 giờ với 4 nhân CPU, 4 GB RAM mỗi tiến trình; thêm "8 384 3" để xem nháp
./ghep.sh khung nhac.wav ke phong phim.mp4
```

Giọng kể: Piper `vi_VN-vais1000-medium`, dữ liệu VAIS-1000, giấy phép CC BY 4.0. Phông phụ đề: Baloo 2 (OFL).
