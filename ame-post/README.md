# あめふり郵便局 (Bưu điện Ngày Mưa)

Phim hoạt hình gốc tiếng Nhật, 8 phút 44 giây, 1920×1080, 24 fps. Hình vẽ, nhạc và hiệu ứng âm thanh đều sinh bằng code; giọng nói dùng Style-Bert-VITS2.

| Đường dẫn | Nội dung |
|---|---|
| `output/` | Video 720p (bản 1080p do `build.sh` xuất ra, quá 100 MB nên không commit), thumbnail, phụ đề Nhật/Việt, nội dung đăng YouTube |
| `story.py` | Kịch bản Nhật + bản dịch Việt, phân vai, nhịp nghỉ |
| `voices.sh` (`tts.py`, `check_asr.py`, `retake.py`) | Lồng tiếng, nghe lại bằng Whisper, thu lại câu yếu |
| `timeline.py` | Ghép thoại thành timeline và dữ liệu khớp miệng |
| `render/` | `chars.js` nhân vật, `sets.js` và `sets2.js` bối cảnh, `kit.js` công cụ dựng cảnh, `shots.js` từng cảnh, `render.js` xuất khung hình |
| `music.py`, `mix.py`, `check_mix.py` | Nhạc nền, hiệu ứng, hoà âm, kiểm tra âm lượng |
| `setup.sh`, `build.sh` | Cài công cụ / dựng lại toàn bộ phim |
| `render/quick.js`, `render/sets3.js`, `render/sets4.js`, `prev.sh` | Công cụ dựng cảnh nhanh (camera và ánh mắt tự theo người nói), bối cảnh của các tập ngày lễ, ảnh xem thử từng cảnh |
| `autosfx.py`, `ytdoc.py` | Hiệu ứng ghi ngay trong `story.py` (`fx`/`fe`), mẫu nội dung đăng YouTube |
| `finish.sh`, `contact.sh`, `ytch.py`, `faketl.py` | Xuất và kiểm tra bản phát hành, ảnh tổng hợp, điền chương vào mô tả, timeline tạm để xem hình trước khi có giọng |

## Dựng lại
```bash
export WORK=$PWD/work     # nơi chứa model, font, file trung gian (~3 GB)
./setup.sh && ./build.sh
```
`voice/` chứa đúng các bản thu dùng trong phim. Muốn lồng tiếng lại từ đầu thì xoá `voice/` và `work/voice/` trước khi chạy `build.sh`.

Xem thử một khung hình: `node render/render.js still out.png 130`

## Các tập
| Tập | Thư mục | Dựng lại |
|---|---|---|
| 1. あめふり郵便局 (8:44) | thư mục gốc | `./build.sh` |
| 2. サンタさんへ、ありがとう, tập Noel (8:15) | `ep2/` | `EP=ep2 WORK=$PWD/work2 ./build.sh` |
| 3. 今年こそ、会いましょう, tập Năm mới (8:14) | `ep3/` | `EP=ep3 WORK=$PWD/work3 ./build.sh` |
| 4. 二十歳の、あなたへ, tập Lễ Thành nhân (8:46) | `ep4/` | `EP=ep4 WORK=$PWD/work4 ./build.sh` |
| 5. 鬼は、そと？, tập Setsubun (8:21) | `ep5/` | `EP=ep5 WORK=$PWD/work5 ./build.sh` |
| 6. とまった時計と、チョコレート, tập Valentine (8:44) | `ep6/` | `EP=ep6 WORK=$PWD/work6 ./build.sh` |
| 7. おひなさま、海へ行く, tập Lễ Búp bê (8:44) | `ep7/` | `EP=ep7 WORK=$PWD/work7 ./build.sh` |
| Đặc biệt 1. はじめての、こんにちは, ngày Quốc khánh 11/2 (9:02) | `sp1/` | `EP=sp1 WORK=$PWD/work_sp1 ./build.sh` |
| Đặc biệt 2. お休みの日に、生まれた子, sinh nhật Thiên hoàng 23/2 (8:12) | `sp2/` | `EP=sp2 WORK=$PWD/work_sp2 ./build.sh` |
| 8. 夜が、こなかった日, tập Xuân phân (8:30) | `ep8/` | `EP=ep8 WORK=$PWD/work_ep8 ./build.sh` |
| 9. 五円のツケ, tập Ngày Showa 昭和の日 (8:54) | `ep9/` | `EP=ep9 WORK=$PWD/work_ep9 ./build.sh` |
| 10. だれもいない公園, tập Ngày Hiến pháp 憲法記念日 (8:29) | `ep10/` | `EP=ep10 WORK=$PWD/work_ep10 ./build.sh` |
| 11. わすれてくれて、ありがとう, tập Ngày Xanh みどりの日 (8:12) | `ep11/` | `EP=ep11 WORK=$PWD/work_ep11 ./build.sh` |
| 12. およげない、こいのぼり, tập Ngày Trẻ em こどもの日 (8:31) | `ep12/` | `EP=ep12 WORK=$PWD/work_ep12 ./build.sh` |
| 13. きらい、のほんとうの名前, tập Ngày của Mẹ 母の日 (8:27) | `ep13/` | `EP=ep13 WORK=$PWD/work_ep13 ./build.sh` |
| 14. お父さんは、いつもねている, tập Ngày của Cha 父の日 (8:46) | `ep14/` | `EP=ep14 WORK=$PWD/work_ep14 ./build.sh` |
| 15. 千回めの、はじめまして, tập Thất Tịch 七夕 (9:29) | `ep15/` | `EP=ep15 WORK=$PWD/work_ep15 ./build.sh` |
| 16. 自分の光を、知らない灯台, tập Ngày của Biển 海の日 (8:31) | `ep16/` | `EP=ep16 WORK=$PWD/work_ep16 ./build.sh` |
| 17. おくれてきた、やまびこ, tập Ngày của Núi 山の日 (8:13) | `ep17/` | `EP=ep17 WORK=$PWD/work_ep17 ./build.sh` |
| 18. 犬も、かえってきますか, tập Lễ Obon お盆 (8:21) | `ep18/` | `EP=ep18 WORK=$PWD/work_ep18 ./build.sh` |
| 19. やさしいうその、お月見, tập Tết Trông trăng お月見 (8:27) | `ep19/` | `EP=ep19 WORK=$PWD/work_ep19 ./build.sh` |
| 20. よばれなくなった、名前, tập Ngày Kính lão 敬老の日 (8:22) | `ep20/` | `EP=ep20 WORK=$PWD/work_ep20 ./build.sh` |
| 21. あえない、花と葉っぱ, tập Thu phân 秋分の日 (8:38) | `ep21/` | `EP=ep21 WORK=$PWD/work_ep21 ./build.sh` |
| 22. さいごの子を、まっている, tập Ngày Thể thao スポーツの日 (8:11) | `ep22/` | `EP=ep22 WORK=$PWD/work_ep22 ./build.sh` |
| 23. かかしが、歩いた夜, tập Halloween ハロウィン (8:47) | `ep23/` | `EP=ep23 WORK=$PWD/work_ep23 ./build.sh` |
| 24. ひとつ、たりない音, tập Ngày Văn hóa 文化の日 (8:35) | `ep24/` | `EP=ep24 WORK=$PWD/work_ep24 ./build.sh` |
| 25. せのびの、ものさし, tập Lễ Shichi-Go-San 七五三 (8:36) | `ep25/` | `EP=ep25 WORK=$PWD/work_ep25 ./build.sh` |
| 26. なんにも、おこらない朝, tập Ngày Cảm tạ Lao động 勤労感謝の日 (8:31) | `ep26/` | `EP=ep26 WORK=$PWD/work_ep26 ./build.sh` |
| 27. ことしさんの、さいごの夜, tập Đêm giao thừa 大晦日 (9:19) | `ep27/` | `EP=ep27 WORK=$PWD/work_ep27 ./build.sh` |

Mỗi tập có `story.py` (thoại), `score.py` (nhạc), `sfx.py` (hiệu ứng), `shots.js` (từng cảnh), `voice/`, `output/`. Công cụ, nhân vật và bối cảnh dùng chung. Mỗi tập cần một thư mục `WORK` riêng: `voice/`, `seg/` và `timeline.json` không dùng chung được, còn `venv`, `models`, `fonts`, `node_modules` thì có thể tạo liên kết (`ln -s`) từ tập trước.

## Làm tập mới
Chép `sp1/` sang thư mục mới, viết lại các file trên, chạy `voices.sh` rồi `timeline.py`, `export.py`, `music.py`, `mix.py`, cuối cùng là `finish.sh` (đều đặt `EP=... WORK=...`). Xem thử hình trước khi có giọng: `faketl.py` rồi `./prev.sh <tập> <WORK> <ảnh ra>`.

## Giấy phép nguồn dùng trong phim
- Giọng 小春音アミ / あみたろ: [あみたろの声素材工房](https://amitaro.net/), dùng thương mại được, bắt buộc ghi credit, không dùng cho nội dung 18+, tôn giáo hay chính trị.
- Giọng JVNV: CC BY-SA 4.0. Font Zen Maru Gothic, Kiwi Maru, Klee One, Yusei Magic: SIL OFL. FluidR3 GM: MIT.
