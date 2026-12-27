# "Ông ngoại tui có một đám thợ kỳ cục lắm": bản len 3D

Đây là bản làm lại bằng **3D** của video len `short_len_gac_keo`. Giữ nguyên ngoại hình nhân vật: Mão (mèo mướp đội nón lá, quàng khăn rằn xanh), ông ngoại (áo bà ba chàm, khăn rằn đen trắng, râu tóc bạc), bà ngoại (áo bà ba đỏ mận, búi tóc, lược gỗ) và đàn ong.

Những gì đã sửa so với bản cũ nằm trong [`DANH_GIA.md`](DANH_GIA.md) (soi từng giây). Phân tích âm thanh từng giây của 2 video mẫu nằm trong [`PHAN_TICH_AM_THANH.md`](PHAN_TICH_AM_THANH.md).

## Bản 2: `out/ong_ngoai_gac_keo_len3d_v2.mp4`

Bản này bám theo các thông số đo được ở video mẫu, nhưng vẫn dùng nhân vật riêng.

- **Kịch bản:** 42 câu, lời kể miền Tây của Mão ("Tui"), theo đúng công thức của mẫu: câu đố mở đầu → "Tui là…, còn … là …" → các bước làm → câu hỏi bẫy "Hổng có!" → thu hoạch → tiền → "đâu có sướng" → "không bỏ thứ gì" → lời ông + câu chốt hài.
- **Nhịp cắt:** 42 shot dài 0,8–3,5 giây (mẫu cắt 2–4 giây), 30 hình/giây như mẫu.
- **Giọng:** dùng bộ mã hoá WORLD chỉnh cao độ trung vị về ~173 Hz (mẫu 163–177 Hz). Ngữ điệu giãn ×1,22, dao động 4,8 bán cung (mẫu 4,5–5,3). Tốc độ ~4,0 âm tiết/giây (mẫu 3,7–4,1). Nghỉ giữa câu 0,08 giây, gần như đọc liền như mẫu.
- **Nhạc:** 117 BPM như mẫu, Rê trưởng ngũ cung. Hộp nhạc chơi giai điệu, marimba rải móc đơn, bass D2/G2 ngân và pad rất nhẹ, không có trống. Nhạc nhỏ hơn giọng ~12 dB. Nhạc tắt hẳn ở câu "Hổng có!" và câu chốt cuối, giống chỗ mẫu cắt nhạc để nhấn. Có tiếng gió chuyển cảnh.
- **Cảnh mới:** con kênh với nhà lá, cầu ván, dừa nước, ông chống xuồng; ông vỗ kèo, ông dang tay đón ong; cận cảnh ong lừ đừ trong khói; vắt mật; Mão cười híp mắt; Mão sưng híp mắt, quờ quạng.
- **Phụ đề không che mặt:** lúc render, máy ghi khung mặt từng nhân vật (`out/faces/`). Khi ghép, mỗi shot chọn độ cao phụ đề không đè lên mặt.

## Bản 1: `out/ong_ngoai_gac_keo_len3d.mp4`

- Khổ dọc 1080×1920, 24 hình/giây, ~69 giây, 34 shot. Gốc render 576×1024, đúng độ phân giải video mẫu.
- **Hình:** nhân vật và bối cảnh dựng 3D trong Blender, render Cycles. Chất liệu len có vân mũi đan, độ xù (sheen) và nổi khối (bump). Hậu cảnh mờ sâu (DOF) như máy quay macro chụp búp bê len.
- **Giọng đọc:** giọng neural Piper/VITS `vi_VN-vais1000-medium` chạy qua sherpa-onnx, thay cho espeak.
- **Nhạc:** kalimba sóng sin, pad êm và bass tròn, lọc thông thấp 3,2 kHz, không dùng nguồn nhiễu.
- **Hiệu ứng:** tiếng ong làm bằng sóng sin rung, không còn sóng răng cưa.
- **Âm lượng:** năng lượng dải >4 kHz tương đương video mẫu (đo trên cùng tần số lấy mẫu), không clip, chuẩn −14 LUFS.

## Chạy lại

```bash
pip install bpy sherpa-onnx"<2" pyworld soundfile scipy pycairo pillow numpy
# mô hình giọng: tải vits-piper-vi_VN-vais1000-medium.tar.bz2 (k2-fsa/sherpa-onnx, tts-models)
# rồi giải nén vào models/
python3 audio.py              # giọng + nhạc + timeline -> out/timeline.json, out/tmp/audio.wav
python3 render.py --samples 10  # render khung 3D -> out/frames/ (chạy lại để render tiếp phần dở)
python3 tach_nhac_mau.py <video_mau_A.mp4>   # (tuỳ chọn, cần quyền dùng nhạc mẫu) tách nhạc nền mẫu -> models/nhac_mau_A.wav
python3 kiem_khung.py          # tìm cảnh nhân vật bị cắt mép -> out/framing.json (thu nhỏ khung từng cảnh)
python3 compose.py            # phóng 1080x1920 + phụ đề né mặt + âm thanh -> out/ong_ngoai_gac_keo_len3d_v5.mp4 (bản 5: Full HD 50 fps, hoạt ảnh chi tiết, âm thanh to và cuốn hơn; xem DANH_GIA_V4.md)
```

Xem nhanh bố cục mỗi shot: `python3 render.py --mid --scale 0.5 --samples 6` (ảnh nằm ở `out/preview/`).

## Tệp

| Tệp | Nội dung |
|---|---|
| `script.py` | Lời thoại 42 câu, hiệu ứng âm thanh, chỗ tắt nhạc |
| `audio.py` | Giọng TTS, nhạc nền, hiệu ứng, phân phụ đề, timeline |
| `lib3d.py` | Vật liệu len, nỉ, hạt cườm; khối cơ bản; cài đặt render |
| `actors.py` | Nhân vật 3D và tư thế: đi, vẫy tay, nói, chớp mắt, cảm xúc |
| `sets.py` | Rừng tràm và kèo ong, tổ ong, sân nhà lá, phòng học, con kênh; đạo cụ (xuồng, sào, tàng mật…) |
| `shots3d.py` | Hoạt cảnh và góc máy cho từng shot |
| `render.py` | Chạy Blender để render khung hình |
| `compose.py` | Ghép phụ đề và âm thanh thành video |
