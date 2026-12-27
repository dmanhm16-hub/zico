# Short phong cách "len đan": Ông ngoại tôi có một đám thợ không lương

Video: `out/ong_ngoai_gac_keo_len.mp4` (81 giây, 1080×1920).
Phân tích từng giây 2 video mẫu và so sánh: [PHAN_TICH.md](PHAN_TICH.md).

## Dựng lại
```bash
apt-get install -y espeak-ng ffmpeg
pip install pycairo numpy pillow
mkdir -p ~/.fonts && cp fonts/*.ttf ~/.fonts/ && fc-cache -f
python3 make_video.py --preview   # ảnh mẫu từng shot -> out/preview/
python3 make_video.py             # video hoàn chỉnh (~2 phút trên 4 nhân CPU)
```

## Cấu trúc
- `shots.py`: kịch bản phân cảnh. Mỗi câu thoại là một shot, gồm phụ đề, chữ nhấn `*...*`, bối cảnh, góc máy, hoạt cảnh và hiệu ứng âm thanh.
- `chars.py`: nhân vật len (mèo Mão, ông ngoại, bà ngoại, ong).
- `world.py`: bối cảnh xóa phông (rừng tràm, sân nhà lá, phòng đêm) và đạo cụ (kèo, tổ ong, hũ mật...).
- `knit.py`: bộ tô chất liệu len (mũi đan, khối, mắt hạt cườm).
- `make_video.py`: giọng đọc, nhạc ukulele tổng hợp, hiệu ứng âm thanh, phụ đề, render và ghép.
- `fonts/`: Montserrat và Playfair Display (Google Fonts, giấy phép SIL OFL).

## Thay giọng đọc tự nhiên hơn
Tạo giọng miền Nam bằng TTS khác cho từng câu trong `shots.py`, lưu thành
`out/tmp/v_00.wav`, `v_01.wav`, ... (`v_33.wav`), rồi chạy lại `python3 make_video.py`.
