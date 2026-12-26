# robox-rt: engine dựng hình 3D bằng ISPC và C++

Dò đường đi của ánh sáng (path tracing) hoàn toàn trên CPU: bóng đổ thật, ánh sáng dội giữa các bề mặt, phản chiếu, đèn phát sáng.
Engine đọc thẳng cảnh Three.js của các tập phim, nên không phải dựng lại nhân vật hay bối cảnh.

## Dùng

```sh
tools/get_ispc.sh                                             # tải trình biên dịch ISPC (một lần)
ISPC_HOME=$PWD/ispc cmake -S . -B build -G Ninja && ninja -C build    # máy không có AVX-512: thêm -DISA=avx2-i32
build/rt-test                                                 # kiểm tra
node tools/render.cjs ../videos/first-lie phim.mp4 build/robox-rt --from 0 --to 5 --spp 4
node tools/frames.cjs ../videos/first-lie thu-muc build/robox-rt 4 1.8,46,60       # vài khung để xem thử
```

`--spp` là số mẫu mỗi điểm ảnh. 4 là đủ cho phim, tăng lên thì sạch hơn và chậm theo tỉ lệ thuận.

## Bên trong

| Tệp | Việc |
|---|---|
| `src/bvh.cpp` | Cây tìm kiếm 8 nhánh, dựng song song. Phần đứng yên chỉ dựng một lần mỗi cảnh, phần chuyển động dựng lại từng khung |
| `src/trace.ispc` | Một tia so với 8 hộp hoặc 8 tam giác cùng lúc |
| `src/packet.ispc` | Tia đầu tiên của các điểm ảnh cạnh nhau đi chung một gói qua cây tìm kiếm, hình ra y hệt mà nhanh hơn |
| `src/shade.ispc` | Vật liệu, nắng, đèn, sương, đường ướt, tính 16 tia cùng lúc |
| `src/image.ispc` | Khử nhiễu, xoá phông, quầng sáng, chỉnh màu |
| `src/scene.cpp`, `src/main.cpp` | Đọc cảnh, chia việc cho các nhân, ghi ảnh |
| `web/export.js` | Chạy trong trang phim: biến cảnh Three.js thành tam giác, vật liệu, hình ảnh (có xương, lông, hạt, bảng luôn quay về máy quay) |
| `web/look.js` | Đọc đèn, trời, sương, tiêu cự của phim. Chỉnh không khí chung ở biến `TUNE` |
| `tools/render.cjs` | Dựng phim: xuất cảnh, dựng hình, chồng phụ đề, ghép âm thanh |

Trang phim phải có `window.film = { scene, cam, renderer, W, lens, renderAt, dur, starts }` và `light.js` xuất ra `LM`, `WET`, như trong `videos/first-lie`.

## Lưu ý khi làm phim

- Cảnh đứng yên được giữ lại giữa các khung (`keep` trong `web/export.js`), phần đã gửi được xoá dần để không đầy bộ nhớ.
- Vật liệu có `userData.noShadow = true` cho nắng đi qua: dùng cho tường, trần của cảnh trong nhà.
- Vật có hình dạng đổi theo thời gian (nước, tuyết tan) được gửi lại từng khung.
- Tia được đi xuyên thêm tối đa 32 lớp trong suốt (khói, kính) ngoài số lần dội.

## Chưa có

Nhoè chuyển động, kính khúc xạ, da trong mờ, và dùng lại kết quả của khung trước để chạy nhanh hơn.
