# Every Urban Legend in 8 Minutes

Video hoạt hình người que tiếng Anh, 1920x1080, 24 fps. 48 truyền thuyết đô thị và một con vịt. Đồng hồ góc phải đếm đúng 8 phút thật.

Hình, nhạc và hiệu ứng được tạo bằng code, dùng chung bộ máy ở [`../revenge-video`](../revenge-video).

| File | Việc |
| --- | --- |
| `script.json`, `voices.json` | Lời thoại, phân vai |
| `scenes.js` | Hoạt cảnh. `POST` chỉnh khoảng nghỉ sau mỗi cảnh để đồng hồ khớp 480 giây |
| `thumb.js` | Thumbnail |

## Dựng lại

Cài đặt như README của `revenge-video`, rồi chạy trong thư mục đó:

```bash
export PROJ=$PWD/../urban-legends-video NAME=urban-legends WORK=/thư/mục/tạm
python tts.py en 2 0 1 && python post.py en chon 0 1 && python post.py en xuly
./build.sh en
```

## Nguồn

- Nessie 1934: [hoaxes.org](https://hoaxes.org/nessie.html). Bermuda: [NOAA](https://oceanservice.noaa.gov/facts/bermudatri.html)
- [Mothman](https://en.wikipedia.org/wiki/Mothman), [Bunny Man](https://en.wikipedia.org/wiki/Bunny_Man), [Chupacabra](https://en.wikipedia.org/wiki/Chupacabra), [Polybius](https://en.wikipedia.org/wiki/Polybius_(urban_legend)), [Aka Manto](https://en.wikipedia.org/wiki/Aka_Manto)
- [Cá sấu cống ngầm 1935](https://en.wikipedia.org/wiki/Sewer_alligator), [kẹo Halloween có độc](https://en.wikipedia.org/wiki/Poisoned_candy), [nàng tiên cá Fiji](https://en.wikipedia.org/wiki/Fiji_mermaid), [jackalope](https://hoaxes.org/tall-tales/jackalope.html)
- [Lật bò](https://en.wikipedia.org/wiki/Cow_tipping), [chết vì quạt](https://en.wikipedia.org/wiki/Fan_death), [thuốc nhuộm hồ bơi](https://en.wikipedia.org/wiki/Urine-indicator_dye), [bọ tai](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8172003/), [rắn trong bồn cầu](https://www.snopes.com/fact-check/toilet-python-bit-mans-bum/), [chó hóa chuột](https://www.snopes.com/critters/lurkers/mexpet.htm)

"Every" là nói vui: còn rất nhiều truyền thuyết khác. Tên người và thương hiệu có thật chỉ xuất hiện vì chính tin đồn về họ.

## Giấy phép

Phông Bangers, Mali, Patrick Hand: SIL OFL. Giọng Kokoro-82M: Apache 2.0.
