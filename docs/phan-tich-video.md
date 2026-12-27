# Phân tích video tham khảo (720×1280, 30fps, 104 giây)

**[đo]** = đo từ file; **[quan sát]** = nhìn khung hình; **[suy đoán]** = không chứng minh được từ file.

## 1. Công thức kể chuyện: "tưởng ma, hoá ra người tốt"
| Thời gian | Vai trò | Nội dung |
|---|---|---|
| 0–8,6s | **Móc câu**: 3 điều phi lý liên tiếp | Cả làng "bị ma", tự dỡ nhà, bà cụ đòi khiêng quan tài của chính mình |
| 8,6–24,7s | Đưa người xem vào vai một người | Bình 19 tuổi hỏi, không ai trả lời; lời cảnh báo "mất xác" |
| 24,7–37,5s | Sợ tăng dần | Đốm lửa đứng im → quan tài rỗng → "cái này để cho cháu đấy" |
| 37,5–52,4s | Hành động + manh mối | Sa lầy, vớ được nắp quan tài, dưới nắp là cửa, cột nhà |
| 52,4–67s | **Cú lật** (57–64%) | Khối đen gầm rú = xe của chính đoàn cậu; nhà làm đường |
| 67–81s | Sự thật + con số | 13/8/1968, làng Hạ Lội; 130 ngôi nhà |
| 81–94s | Giải đáp từng manh mối | Đốm lửa = cọc tiêu sống; quan tài = quà của bà Đinh Thị Trí |
| 94–104s | **Câu chốt đảo nghĩa** | "Không phải để chôn cậu, mà để cậu được đi tiếp" |

Bí quyết: *mọi chi tiết đáng sợ ở nửa đầu đều được giải nghĩa lại ở nửa sau*. Lời đầy đủ: [loi-thoai.txt](loi-thoai.txt).
Các chi tiết lịch sử là lời của video, chưa được kiểm chứng ở đây.

## 2. Nhịp dựng [đo]
- 47 cảnh, trung bình **2,2s**, trung vị 2,0s, ngắn nhất 0,8s, dài nhất 4,1s. Toàn cắt thẳng ở các chỗ đã xem.
- Khoảng 430 từ / 104s ≈ **4,1 từ/giây**. Mỗi cảnh ứng với một ý.
- Máy quay hầu như luôn chuyển động: đẩy vào chậm (cảm xúc), kéo lùi + nâng cao (tiết lộ quy mô, 15–17s, 77–80s), hạ xuyên các lớp (48–50s), đi lùi trước nhân vật.
- Cỡ cảnh đảo liên tục: toàn → cận mặt → vật → toàn.

## 3. Đồ hoạ [quan sát]
- **Nhân vật**: đầu tròn to (~40% chiều cao), thân quả trứng, tay chân ống mềm, bàn tay là quả cầu. Khối 3D tô bóng mềm, không chia mảng cel-shading; **viền đen dày** quanh bóng dáng.
- **Mặt 2D** dán trên đầu 3D: mắt trắng viền đen, lông mày, miệng thay hình (thẳng/cười/lượn sóng/nói/hét/nghiến), má hồng, giọt mồ hôi. Một bộ khung + đổi tóc, nón, râu, màu áo = cả làng.
- **Tương phản phong cách**: nhân vật hoạt hình đơn giản trên bối cảnh chân thực (bùn ướt, nước phản chiếu, sương).
- **Màu [đo k-means]**: đêm `#06214a #0a2647` + bóng tối `#1c0b12` + ánh đèn `#bb6528 #e89863 #f0c2a9`. Bình minh `#edae91 #c599a0 #4b6fb7` **chỉ dùng cho nguy cơ trời sáng và đoạn kết** nên có sức nặng.
- Ánh sáng: nền lạnh, đèn dầu ấm chiếu từ dưới, bloom, sương theo chiều sâu, tàn lửa, tối góc.
- **Công cụ [suy đoán]**: đồ hoạ thời gian thực (Three.js hoặc game engine), vì mắt tròn lộ cạnh đa giác, bóng đổ có răng cưa, phản chiếu phẳng. File không ghi tên phần mềm.

## 4. Hoạt ảnh [đo từng khung]
- Chu kỳ đi ~14 khung (0,47s), người nhún, tay đánh ngược chân, đầu lắc trễ. Chớp mắt ~5 khung; miệng vẫn đổi hình khi chớp.
- Nhân vật phụ gần như đứng yên: tiết kiệm công và tạo cảm giác rợn.

## 5. Chữ
- Phụ đề tối đa ~4 từ, IN HOA, sans hẹp đậm nghiêng, trắng viền đen, tâm ở **66% chiều cao**; hiện trong ~3 khung (xám, to hơn → trắng, đúng cỡ).
- Thẻ dữ kiện ở ~18–23% chiều cao: dòng chính kem, dòng phụ cam. Chỉ 3 thẻ: ngày/địa danh, 130 ngôi nhà, tên nhân vật.
- **Nên tránh**: phụ đề gốc ngắt sai và sai chữ ("XÍU ĐI THEO", "CHỐNG KHÔNG", "CẢ MÔI LÀM"), có vẻ do nhận dạng tự động không được soát. File lời thoại ở đây đã sửa các chỗ đó theo ngữ cảnh.

## 6. Âm thanh
- [đo] **-14,2 LUFS**, đỉnh -1,1 dBTP, dải động 1,4 LU: rất đều, hầu như không có khoảng lặng.
- [đo] Từ ~45s phổ dày hơn hẳn, trùng lúc manh mối lộ ra; có thể là đổi nhạc [suy đoán].
- Tôi phân tích bằng số đo, không nghe được, nên không nhận xét về chất giọng hay tên bản nhạc.
