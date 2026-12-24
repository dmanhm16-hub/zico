# Extreme Vigilante Justice in History

Video hoạt hình người que tiếng Anh, 1920x1080, 24 fps, khoảng 7 phút. Sáu vụ dân tự xử có thật, kể xen với vụ án ai đã ăn bánh mì của Steve.

Hình, nhạc và hiệu ứng được tạo bằng code, dùng chung bộ máy ở [`../revenge-video`](../revenge-video).

| File | Việc |
| --- | --- |
| `script.json`, `voices.json` | Lời thoại, phân vai |
| `scenes.js` | Hoạt cảnh |
| `thumb.js` | Thumbnail |

## Dựng lại

Cài đặt như README của `revenge-video`, rồi chạy trong thư mục đó:

```bash
export PROJ=$PWD/../vigilante-video NAME=vigilante WORK=/thư/mục/tạm
python tts.py en 2 0 1 && python post.py en chon 0 1 && python post.py en xuly
./build.sh en
```

## Nhạc

Các bản cổ điển và dân ca đã hết bản quyền, được chép lại thành nốt trong [`orchestra.py`](../revenge-video/orchestra.py) và chơi bằng FluidSynth với bộ tiếng FluidR3_GM (Frank Wen, giấy phép MIT). Mỗi cảnh có `cue`: bản nào vào lúc nào, tắt lúc nào.

## Nguồn

- [Rebecca Riots](https://en.wikipedia.org/wiki/Rebecca_Riots): xứ Wales, 1839-1843
- [Gulabi Gang](https://en.wikipedia.org/wiki/Gulabi_Gang): Banda, Ấn Độ, 2006
- [San Francisco Committee of Vigilance](https://en.wikipedia.org/wiki/San_Francisco_Committee_of_Vigilance): 1856
- [Henry Plummer](https://en.wikipedia.org/wiki/Henry_Plummer): bị treo cổ 10/1/1864. Tội trạng còn tranh cãi; phiên tòa giả định 1993 chia 6-6
- [Ken McElroy](https://en.wikipedia.org/wiki/Ken_McElroy): Skidmore, 10/7/1981. Không ai bị truy tố
- [Johan de Witt](https://en.wikipedia.org/wiki/Johan_de_Witt): 20/8/1672. Chuyện ăn thịt dựa trên lời kể của người chứng kiến

Lời thoại nhân vật là hư cấu để gây cười.

## Giấy phép

Phông Bangers, Mali, Patrick Hand: SIL OFL. Giọng Kokoro-82M: Apache 2.0.
