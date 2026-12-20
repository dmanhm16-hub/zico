# "Ông ngoại tôi có một đám thợ kỳ cục lắm": bản len 3D

Đây là bản làm lại bằng **3D** của video len `short_len_gac_keo`. Giữ nguyên kịch bản và ngoại hình nhân vật: Mão (mèo mướp đội nón lá, quàng khăn rằn xanh), ông ngoại (áo bà ba chàm, khăn rằn đen trắng, râu tóc bạc), bà ngoại (áo bà ba đỏ mận, búi tóc, lược gỗ) và đàn ong.

Những gì đã sửa so với bản cũ nằm trong [`DANH_GIA.md`](DANH_GIA.md) (soi từng giây).

## Kết quả

`out/ong_ngoai_gac_keo_len3d.mp4`

- Khổ dọc 1080×1920, 24 hình/giây, ~69 giây, 34 shot. Gốc render 576×1024, đúng độ phân giải video mẫu.
- **Hình:** nhân vật và bối cảnh dựng 3D trong Blender, render Cycles. Chất liệu len có vân mũi đan, độ xù (sheen) và nổi khối (bump). Hậu cảnh mờ sâu (DOF) như máy quay macro chụp búp bê len.
- **Giọng đọc:** giọng neural Piper/VITS `vi_VN-vais1000-medium` chạy qua sherpa-onnx, thay cho espeak.
- **Nhạc:** kalimba sóng sin, pad êm và bass tròn, lọc thông thấp 3,2 kHz, không dùng nguồn nhiễu.
- **Hiệu ứng:** tiếng ong làm bằng sóng sin rung, không còn sóng răng cưa.
- **Âm lượng:** năng lượng dải >4 kHz tương đương video mẫu (đo trên cùng tần số lấy mẫu), không clip, chuẩn −14 LUFS.

## Chạy lại

```bash
pip install bpy sherpa-onnx"<2" soundfile scipy pycairo pillow numpy
# mô hình giọng: tải vits-piper-vi_VN-vais1000-medium.tar.bz2 (k2-fsa/sherpa-onnx, tts-models)
# rồi giải nén vào models/
python3 audio.py              # giọng + nhạc + timeline -> out/timeline.json, out/tmp/audio.wav
python3 render.py --samples 10  # render khung 3D -> out/frames/ (chạy lại để render tiếp phần dở)
python3 compose.py            # phóng 1080x1920 + phụ đề + âm thanh -> out/*.mp4
```

Xem nhanh bố cục mỗi shot: `python3 render.py --mid --scale 0.5 --samples 6` (ảnh nằm ở `out/preview/`).

## Tệp

| Tệp | Nội dung |
|---|---|
| `script.py` | Lời thoại 34 câu, hiệu ứng âm thanh |
| `audio.py` | Giọng TTS, nhạc nền, hiệu ứng, phân phụ đề, timeline |
| `lib3d.py` | Vật liệu len, nỉ, hạt cườm; khối cơ bản; cài đặt render |
| `actors.py` | Nhân vật 3D và tư thế: đi, vẫy tay, nói, chớp mắt, cảm xúc |
| `sets.py` | Rừng tràm và kèo ong, tổ ong, sân nhà lá, phòng học; đạo cụ |
| `shots3d.py` | Hoạt cảnh và góc máy cho từng shot |
| `render.py` | Chạy Blender để render khung hình |
| `compose.py` | Ghép phụ đề và âm thanh thành video |
