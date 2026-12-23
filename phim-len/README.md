# Cuộn Len Đỏ

Phim hoạt hình 3D ngắn (31 giây, 1280×720, 12 hình/giây kiểu stop-motion), nhân vật và bối cảnh đều "đan" bằng len.

- `cuon-len-do.mp4` (trong `trang/`): bản phim hoàn chỉnh có nhạc
- `len.py`: mũi đan chữ V, sợi xe, lông tơ, cuộn len, pompom
- `canh.py`: chú gấu, cây, trăng, tuyết, ánh sáng, máy quay
- `phim.py`: diễn xuất từng cảnh và render
- `nhac.py`: nhạc và tiếng động

## Dựng lại

```sh
python3.13 -m venv v && v/bin/pip install bpy==5.3.1 numpy scipy pillow
v/bin/python phim.py khung 0 372          # 372 hình; thêm "8 384 4" để xem nháp nhanh
v/bin/python nhac.py nhac.wav
ffmpeg -framerate 12 -i khung/%04d.png -i nhac.wav -r 24 -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart trang/cuon-len-do.mp4
```
