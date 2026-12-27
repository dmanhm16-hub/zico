# Phân tích nhân vật (đo trên video tham khảo)

Bổ sung cho `phan-tich-video.md`. Ký hiệu: **[đo]** đo trên khung hình · **[quan sát]** nhìn bằng mắt từng khung · **[suy đoán]** chưa chứng minh được.
Đơn vị: **bề ngang đầu kể cả viền = 1**. Mô hình dựng lại: `studio/src/nhan-vat.js`; bảng mẫu: `studio/scenes/bang-nhan-vat.js`.

## 1. Dáng và tỉ lệ [đo, 22 mẫu]
Mỗi mẫu là một nhân vật trong một cảnh; Bình, ông lão, bà cụ được đo ở nhiều cảnh. n = số mẫu đo được bộ phận đó.

| Bộ phận | Trung bình | Thấp–cao | n | Bản v2 cũ |
|---|---|---|---|---|
| Cao đầu (không tính chỏm tóc) | 1,09 | 0,96–1,19 | 18 | 0,98 |
| Ngang thân | 0,73 | 0,61–0,80 | 22 | 0,71 |
| Cao thân (cằm → đáy áo) | 0,93 | 0,82–1,04 | 22 | 0,88 |
| Dày tay | 0,125 (17% ngang thân) | 0,09–0,15 | 19 | 0,172, dày hơn 38% |
| Bàn tay | 0,146 (1,2 lần tay) | 0,12–0,17 | 20 | 0,189, to hơn 29% |
| Dày chân | 0,139 (19% ngang thân) | 0,11–0,18 | 17 | 0,167, dày hơn 20% |
| Chân nhìn thấy khi đứng | 0,52 | 0,45–0,64 | 10 | 0,39, ngắn hơn 25% |
| Mắt thường | 0,185 | 0,16–0,22 | 17 | 0,217 |
| Khoảng cách tâm hai mắt | 0,25 | 0,23–0,27 | 21 | 0,25 |
| Con ngươi / mắt | 0,43 | 0,36–0,49 | 17 | 0,35 |
| Lúc sốc: mắt; con ngươi / mắt | 0,237; 0,25 | – | 2 | – |

| Nhân vật | Ngang thân | Cao thân | Tay | Chân | Bàn tay | Cao đầu |
|---|---|---|---|---|---|---|
| Bình | 0,74 | 0,93 | 0,124 | 0,127 | 0,150 | 1,08 |
| Ông lão | 0,75 | 0,96 | 0,121 | 0,139 | 0,142 | 1,12 |
| Bà cụ* | 0,66 | 0,87 | 0,109 | 0,128 | 0,134 | 1,06 |
| Trai làng | 0,78 | 0,98 | 0,135 | 0,155 | 0,152 | 1,16 |

\* Khăn làm đầu rộng hơn nên các số của bà cụ nhỏ đi một phần.

- **Không có nhân vật mập hay gầy thật sự.** Ngang thân chỉ dao động khoảng ±7% (độ lệch chuẩn). Mọi người dùng chung một khung; khác nhau nhờ tóc, mũ, râu, màu.
- Thân hình quả lê: vai hẹp, rộng nhất ở khoảng 40% từ đáy, đáy tròn. Không có cổ, đầu đè lên thân.
- Tay là ống đều từ vai đến cổ tay, vai là đầu tròn **nằm trước thân** và thấy rõ viền. Khuỷu bo tròn nhưng rõ góc. Bàn tay là quả cầu, không ngón. Giày là miếng dẹt.
- Trẻ em: cùng khung, thu nhỏ [quan sát].
- Muốn có người mập/gầy: `build:{w}` trong `nhanVat()`. Gợi ý 1,25 / 0,85, giữ nguyên đầu, tay, chân. Đây là đề xuất, video gốc không có.

## 2. Nét viền [đo, 13 điểm rìa ngoài dùng được]
- Rìa ngoài: **1,4–2,6%, trung bình khoảng 2,1%** bề ngang đầu (đầu rộng 350 px thì viền 7–9 px). Viền mắt khoảng **1,1%**, tức một nửa.
- Đều nét, không có kiểu nét thanh nét đậm. Gần như cùng tỉ lệ ở cận cảnh và trung cảnh; ở xa còn 1,4% và nhạt vì sương.
- Màu không đen tuyền, ngả theo ánh sáng: đêm `#010015` `#07000b`, bình minh `#170000` `#22140f`, sát đèn `#501900`, xa trong bình minh `#633722`.
- Túi áo và cổ áo dùng nét mảnh, màu là màu áo làm tối. Mũi và nếp nhăn là màu da làm tối.

## 3. Màu da, mặt, mắt [đo trên ảnh đã có ánh sáng]
| Chỗ | Màu |
|---|---|
| Da đêm không đèn (hai bên mặt) | `#926f5d` → `#5c3a20` |
| Da gần đèn dầu | `#f5966a` → `#ffc7b9` |
| Ông lão cầm đèn, từ bên xa sang bên gần đèn | `#5a371e` → `#fea986` |
| Da bình minh | `#a67450` → `#9e714e` |
| Tròng trắng: đêm lạnh / bình minh / sát đèn | `#ccceed` / `#d2bdb9` / `#f49b6a` |
| Con ngươi | `#160101` |
| Má hồng (ban đêm) | `#b46f52` |
| Trong miệng / lưỡi | `#40000a` / `#a6303f` |
| Tóc | `#110009` – `#190511` |

Màu da gốc trước khi chiếu sáng không đo trực tiếp được; mô hình dùng `#e6a67c` [suy đoán]. Tròng trắng **không bao giờ trắng tinh**, luôn ăn màu đèn.
Ánh mắt: con ngươi có một đốm sáng nhỏ lệch trên-trái. Đổi hướng nhìn bằng cách dời con ngươi. Lúc nghiêm mắt to hơn lúc cười (cảnh 96,8–97,2s) [quan sát].

## 4. Biểu cảm và chuyển động nhỏ [quan sát từng khung]
- **Chớp mắt:** nhắm 4–5 khung (0,13–0,17 s), đóng và mở tức thì, không có mí nửa chừng; mắt thành gạch ngang dày, lông mày đứng yên, miệng vẫn nói. Thường 0,13–0,42 s sau khi vào cảnh, tối đa 1 lần mỗi cảnh ngắn; tính chung khoảng 4 s/lần. Đứng sốc thì không chớp, vừa chạy vừa sốc thì có.
- **Đổi biểu cảm trong đúng 1 khung,** không chuyển dần, hay giấu ngay sau cái chớp mắt (nhắm lúc bình thản, mở ra đã cười).
- **Sốc:** mắt to thêm 28%, con ngươi co lại; miệng tròn nhỏ 3 khung rồi bật thành hình bầu dục cao.
- **Nói:** răng trên đứng yên, chỉ hàm dưới và lưỡi lên xuống, đổi 6–18 lần/giây; ngắt câu thì về miệng nghỉ 1–2 khung. Tương quan với âm lượng giọng đọc chỉ một phần (r từ 0,06 đến 0,47), nên việc miệng chạy theo giọng là [suy đoán].
- **Miệng:** gạch ngang, cười, mếu, lượn sóng (lo), nói, hét, nghiến răng. **Mắt:** tròn, sốc, gạch (chớp), `> <`, `^ ^`, bị vành nón che nửa.
- Giọt mồ hôi và má hồng bật/tắt theo cảm xúc, cũng trong 1 khung.

## 5. Ánh sáng [đo + quan sát]
Đúng là phải đi cùng bối cảnh: cùng một màu da ra 6 kết quả khác nhau.
1. **Đêm không đèn:** nền xanh lạnh phủ đều, da nâu xám, chênh sáng tối nhẹ.
2. **Có đèn dầu:** đèn là nguồn sáng thật đặt ở tay nhân vật; phía đèn sáng cam, phía kia tối. Ông lão: hai bên mặt chênh khoảng 3 lần (giá trị độ sáng điểm ảnh).
3. **Đèn sát mặt:** sáng từ dưới lên, cả tròng trắng cũng cam.
4. **Bình minh:** mặt trời ở sau lưng, mặt gần như phẳng, nâu.
- Chuyển sáng tối mềm, không cắt mảng kiểu anime.
- Vành nón/mũ đổ một dải tối cứng ngang mắt; cánh tay đổ bóng mềm lên áo.
- Cách làm: để đèn và nền trời của cảnh chiếu lên nhân vật, **không** tô sẵn màu sáng tối.

## 6. Chuyển động [đo]
| Hành động | Tần suất | Biên độ (theo bề ngang đầu) |
|---|---|---|
| Đi | 2,1 chu kỳ/giây (~14 khung) | bàn tay lên xuống 64%, hai tay ngược nhau; nhún ~5% |
| Đầu khi đi | ~1,45 lần/giây, chậm hơn tay | nghiêng ±3,5° |
| Chạy | 2,4 chu kỳ/giây (~13 khung) | tay giơ cao, lên xuống ~40%, nhún ~4%, người ngả một góc cố định |
| Đứng sốc, run | 6,4 lần/giây | ngang ~10%, nghiêng ±1,7° |
| Trên xe xóc | 3,5 lần/giây | ngang 12%, nghiêng ±1,4° |
| Ghé tai nói nhỏ | 4,5 lần/giây | ngang 3,4% |
| Phu khiêng | 2,1 bước/giây; quan tài nhấp nhô 1,3 lần/giây | ~6% |
| Bà cụ vừa nói vừa đưa tay | 0,6 lần/giây | tay 19%; đầu trôi chậm từ −0,5° đến 4° |
| Đứng yên | – | gần như 0, máy quay tạo cảm giác động |

- Khi đi, tay vung lên có **khuỷu cao hơn vai**, bàn tay buông ra ngoài.
- Hành động khác [quan sát]: bị giật ngã (3–6 khung), sa bùn quơ tay, bò lên ván, đẩy xe, vẫy tay, vác cột. **Không thấy cú nhảy rõ ràng nào.**

## 7. Trang phục và phụ kiện [quan sát]
Một khuôn áo cho mọi người: cổ chữ V, 3 cúc tròn nhỏ, vải trơn không hoạ tiết. Khác nhau ở màu và phụ kiện.

| Nhân vật | Áo / quần | Tóc, mũ | Phụ kiện |
|---|---|---|---|
| Bình | xanh xám nhạt, 2 túi / chàm | tóc dựng 4 chỏm | giọt mồ hôi, má hồng, đèn |
| Ông lão | nâu / nâu sẫm | tóc úp, tóc mai bạc | ria, râu dê, mày bạc, nếp nhăn, đèn dầu |
| Bà cụ | nâu cam / sẫm | khăn mỏ quạ, dải tóc bạc | mày bạc, nếp nhăn, đèn chai |
| Trai làng | nâu vàng / sẫm | tóc úp | đòn tre |
| Phu nón lá | xanh cổ vịt hoặc chàm / sẫm | nón lá | đòn khiêng, đồ đội đầu |
| Cô nón lá | hồng tím / sẫm | nón lá | đèn |
| Cô tóc tết | vàng đất / sẫm | tóc dài, bím vắt trước ngực | đèn |
| Bộ đội | xanh lá cả bộ | mũ cối có đai | cột gỗ trên vai |
| Thanh niên xung phong | xanh lá | mũ tai bèo vành lượn sóng | đèn |
| Chị áo xanh | xanh lá | tóc rẽ lệch | – |
| Lính lái xe | xanh quân phục | đầu trần | giọt mồ hôi |
| Bé trai | cam nâu | tóc úp | – |

Nón lá rộng 1,53–1,68 lần mặt; vành mũ cối khoảng 1,27 lần mặt [đo].
Màu sặc sỡ (hồng tím, xanh cổ vịt, chàm) chỉ rõ khi có đèn; trong tối, chúng chìm gần thành đen (`#491129`, `#0b1c26`).
Tên gọi "thanh niên xung phong" và "lính lái xe" là tôi đặt theo trang phục, video không ghi.
