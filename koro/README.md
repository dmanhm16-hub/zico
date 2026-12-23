# KORO: The Last Light

Phim ngắn hoạt hình 3D không lời (2:13, 1920x1080, 24fps). Nhân vật, cốt truyện, hình ảnh, nhạc và âm thanh đều là bản gốc.

- `src/`: thế giới, nhân vật, cảnh quay (Three.js). `src/timeline.json` là thời lượng từng cảnh.
- `audio/score.py`: tổng hợp nhạc và âm thanh (numpy, scipy).
- `render.cjs`: xuất khung hình; `still.cjs`: xuất ảnh thử.

```sh
npm install && npm run build
node render.cjs 1080 24 frames 4        # cần playwright
python3 audio/score.py audio/score.wav
./encode.sh frames audio/score.wav out/koro_the_last_light.mp4
```
