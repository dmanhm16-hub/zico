# 15 tập mới

Tập 1: kịch bản đã duyệt, đang dựng (`videos/noon-gravity/`). Tập 2: kịch bản đã duyệt, đang thu giọng (`videos/thought-rain/`). Các tập 3 đến 15: từng kịch bản sẽ gửi duyệt trước khi thu giọng.

Giữ nguyên: giọng Aiden, 262 từ/phút, cú nhấn và twist, nhạc của bạn, Nico và Waffles, góc máy mỗi cảnh một kiểu.

## Nâng cấp đồ hoạ

1. **Bối cảnh mới:** 5 bối cảnh, mỗi bối cảnh dùng cho khoảng 3 tập. Gạch, ngói, đá có hình khối thật thay vì chỉ vẽ lên bề mặt.
2. **Ánh sáng thật từng khung hình:** dựng bằng engine ISPC + C++ của mình (`engine/`), có bóng đổ, ánh sáng dội và phản chiếu cả trên nhân vật đang chuyển động.
3. **Vật liệu:** da ửng sáng ở rìa khi ngược nắng, tóc bóng theo sợi, vải có nếp, kim loại và kính phản chiếu bối cảnh.
4. **Hiệu ứng lớn:** nước, khói, mây, tia nắng xuyên bụi, tuyết và vụn vỡ có khối.
5. **Bàn tay:** khối tròn trơn, không có ngón tay (mọi nhân vật, kể cả tay cầm điện thoại).
6. **Diễn xuất:** thêm chớp mắt, liếc mắt, lông mày, và quần áo đung đưa theo chuyển động.
7. **Máy quay:** nhoè chuyển động ở cảnh nhanh, xoá phông theo nhân vật.

Đã đo: Blender Cycles mất 22 đến 72 giây một khung khi thị trấn còn trống. Engine mới mất khoảng 1 đến 8 giây một khung với cảnh có đủ nhân vật, nên mỗi tập cần khoảng 2,5 đến 3 giờ dựng hình. Các tập đã xong giữ nguyên, chỉ áp dụng từ tập 1 của danh sách này.

## Danh sách 15 tập

| # | Tên tập | Luật của thị trấn | Twist | Cảnh lớn | Bối cảnh |
|---|---|---|---|---|---|
| 1 ✅ đã xong | Gravity Turns Off at Noon | Đúng trưa, trọng lực tắt một phút | Cả thị trấn nằm trong quả cầu tuyết, có người đang lắc | Hồ nước bay lên trời, bầu trời là kính | Quảng trường |
| 2 ✅ đã xong | It Rains What You Think | Bạn nghĩ gì, trời mưa thứ đó | Cơn mưa Nico sợ nhất là điều Waffles đang nghĩ: sợ mất Nico | Mưa bánh kếp, mưa đàn piano | Quảng trường |
| 3 ✅ đã xong | Somebody Is Stealing the Colors | Mỗi sáng mất một màu | Kẻ trộm là bà: bà vẽ lại khu vườn cho người bạn sắp mù | Cả thị trấn trắng đen, chỉ còn áo Nico có màu | Quảng trường |
| 4 ✅ đã xong | You Can Sell Your Memories | Bán ký ức lấy tiền, đựng trong lọ | Nico tìm thấy lọ mang tên mình: cậu đã bán ký ức về anh trai | Hầm chứa triệu lọ phát sáng | Phố chợ đêm |
| 5 🎬 đang kết xuất | You Pay With Time | Mua gì cũng trả bằng phút của đời mình | Waffles đã lặng lẽ trả tiền cho Nico suốt nhiều năm | Đồng hồ khổng lồ đổ cát xuống phố | Phố chợ đêm |
| 6 🎬 chờ kết xuất | Lost Toys Come Home | Đồ chơi bị bỏ quên tự đi bộ về nhà | Waffles từng là đồ chơi của Nico | Đoàn quân đồ chơi diễu hành trong mưa | Phố chợ đêm |
| 7 🎬 chờ kết xuất | Winter Is a Person | Mùa đông là một người, phải mời mới tới | Ông ấy lạnh vì chưa từng được ai ôm | Người khổng lồ tuyết ngồi vừa cái ghế trẻ con | Núi tuyết và nhà ga |
| 8 🎬 chờ kết xuất | The Midnight Train Brings Your Future Self | Nửa đêm, bạn của tương lai xuống tàu | Tàu của Nico luôn trống, vì cậu tương lai đang lái tàu | Tàu lửa chạy trên biển mây | Núi tuyết và nhà ga |
| 9 🎬 chờ kết xuất | Never Waste Your Food | Đồ ăn bỏ thừa sẽ lớn lên và quay lại | Bông cải khổng lồ chỉ muốn được ai đó thích | Trận chiến với vua Bông Cải | Núi tuyết và nhà ga |
| 10 🎬 chờ kết xuất | Your Dreams Escape at Night | Quên đóng cửa sổ là giấc mơ bay ra ngoài | Nico chính là giấc mơ của một cậu bé khác | Cá voi giấc mơ bơi trên mái nhà | Cảng biển và hải đăng |
| 11 🎬 chờ kết xuất | The Statues Move When You Blink | Chớp mắt là tượng nhích lại gần | Chúng xếp thành tường để chắn thứ ở sau lưng bạn | Nghìn bức tượng trên bờ biển lúc sóng thần tới | Cảng biển và hải đăng |
| 12 🎬 chờ kết xuất | Every Door Goes Somewhere Else | Không cửa nào dẫn về đúng chỗ | Cánh cửa Nico luôn sợ mở dẫn thẳng về nhà | Hành lang vô tận nghìn cánh cửa | Cảng biển và hải đăng |
| 13 🎬 chờ kết xuất | Everyone Has One Button | Ai cũng có một cái nút, chỉ bấm một lần | Nút của Nico không làm gì, nên cậu là người duy nhất tự do | Cả thành phố đồng loạt bấm nút | Thành phố neon |
| 14 🎬 chờ kết xuất | Everyone Has a Robot Copy | Ai cũng có một người máy y hệt để đi làm thay | Nico mới là bản sao | Nhà máy với hàng nghìn Nico | Thành phố neon |
| 15 🎬 chờ kết xuất | Nobody Asks Why | Đừng bao giờ hỏi vì sao | Mọi luật cùng xảy ra một lúc: 14 tập trước là một câu chuyện mà bạn đang kể | Mọi quái vật và nhân vật gặp nhau | Tất cả |

---

# Tập 1: In This Town, Gravity Turns Off at Noon

**Manh mối cài sẵn, lời đọc không nói rõ:** bầu trời có một vệt phản chiếu cong rất mờ ngay từ giây đầu. Waffles luôn buộc một sợi dây nhỏ và hay nhìn lên trời.

| Lời đọc | Nghĩa tiếng Việt | Nhấn | Hình |
|---|---|---|---|
| In this town, gravity turns off at noon! | Ở thị trấn này, đúng trưa là trọng lực tắt! | off | Chuông điểm. Bò, xe, bàn ghế và cả đài phun nước bay lên. |
| Only for one minute. But one minute is a lot! | Chỉ một phút thôi. Nhưng một phút là nhiều lắm! | - | Máy quay bay xuyên giữa những quả cầu nước. |
| See that guy? He forgot to hold on. | Thấy anh kia không? Anh ta quên bám. | - | Mọi người bám cột đèn, riêng anh ta đang ngáp. |
| That was Tuesday! | Đó là hôm thứ Ba! | tuesday (twist) | Anh ta lướt qua trên trời, râu mọc dài, vẫy tay. |
| My name is Nico, and this is my frog, Waffles. | Tôi là Nico, còn đây là con ếch của tôi, Waffles. | - | Quay từ dưới giày Nico lên vai. |
| Waffles always wears a tiny rope. I never asked why. | Waffles lúc nào cũng buộc một sợi dây nhỏ. Tôi chưa từng hỏi vì sao. | - | Ếch nhìn lên trời, rồi nhìn ống kính. |
| Grandma does not cook lunch. She just opens her mouth! | Bà tôi không nấu bữa trưa. Bà chỉ việc há miệng! | mouth | Bánh kếp, trứng, xúc xích bay thẳng vào miệng bà. |
| Our teacher bolted every desk to the floor. | Cô giáo bắt vít mọi cái bàn xuống sàn. | - | Cận cảnh con vít, cô mỉm cười hài lòng. |
| But she forgot to bolt the school! | Nhưng cô quên bắt vít cái trường! | school (twist) | Cả ngôi trường bay lên, học sinh vẫy tay qua cửa sổ. |
| The mayor glued himself to a statue. | Thị trưởng dán mình vào bức tượng. | - | Chim đậu trên mũ ông. |
| Now he is the statue! | Giờ ông là bức tượng luôn! | is | Bức tượng bay mất, ông đứng thế chỗ. |
| And after every noon, it snows. Even in July! | Và sau mỗi buổi trưa, trời đổ tuyết. Kể cả tháng Bảy! | july | Người mặc áo tắm đứng dưới tuyết. MANH MỐI. |
| Then one day, the clock said twelve. | Rồi một hôm, đồng hồ điểm mười hai giờ. | - | Nhìn từ sau mặt đồng hồ, bóng kim khép lại. |
| We went up. One minute. Two minutes. Three! | Chúng tôi bay lên. Một phút. Hai phút. Ba! | three | Mỗi nhịp máy quay lùi xa hơn, nhà cửa bắt đầu nứt móng. |
| Gravity did not come back! | Trọng lực không quay lại! | not (twist) | Cả cái hồ trồi khỏi mặt đất, cá bơi bên trong. |
| Everybody was flying away! | Mọi người bay đi mất! | - | Nhìn thẳng từ dưới lên, trăm người nhỏ dần. |
| But not Waffles. His rope was tied to the clock tower! | Trừ Waffles. Dây của nó buộc vào tháp đồng hồ! | rope | Máy quay chạy dọc sợi dây từ tháp tới con ếch. |
| So I grabbed the frog. Grandma grabbed me. | Tôi túm lấy ếch. Bà túm lấy tôi. | - | Hai cú tóm sát ống kính. |
| And the whole town grabbed Grandma! | Và cả thị trấn túm lấy bà! | whole | Chuỗi người dài lên tận mây, xoay vòng quanh. |
| Then the rope went, snap! | Rồi sợi dây đứt, phựt! | snap (twist) | Im lặng nửa giây. Sợi dây đứt chậm từng thớ. |
| I fell up. Past the birds. Past the clouds. | Tôi rơi lên trời. Qua đàn chim. Qua những đám mây. | - | Nhìn từ trên xuống, thị trấn bé dần. |
| And then, bonk! I hit the sky! | Rồi, cốp! Tôi đâm vào bầu trời! | bonk (twist) | Mặt Nico bẹp dí vào mặt kính vô hình. |
| The sky was glass! And behind it was a giant eye! | Bầu trời là kính! Sau nó là một con mắt khổng lồ! | eye (twist) | Màu xanh của trời hoá ra là màu mống mắt. |
| It was a little girl. She was shaking us! | Đó là một cô bé. Cô đang lắc chúng tôi! | shaking | Máy quay lùi ra khỏi quả cầu tuyết trong một phòng ngủ. |
| She was not mean. She just wanted to see it snow. | Cô bé không xấu. Cô chỉ muốn ngắm tuyết rơi. | - | Phòng tối, cô ngồi một mình, ngoài cửa sổ là sa mạc. |
| So I knocked on the sky. And I waved. | Nên tôi gõ lên bầu trời. Và vẫy tay. | - | Bàn tay bé xíu bên con mắt khổng lồ. |
| She waved back! | Cô bé vẫy lại! | back | Cả bầu trời rung theo bàn tay. |
| Then she put us down, very, very gently. | Rồi cô đặt chúng tôi xuống, thật nhẹ, thật nhẹ. | - | Mọi thứ hạ xuống cùng tuyết trong nắng chiều. |
| Now, at noon, she just says hello. | Giờ cứ đến trưa, cô chỉ chào chúng tôi. | - | Con mắt hiện trên trời, cả thị trấn vẫy tay. |
| And you? Do you have a snow globe at home? | Còn bạn? Nhà bạn có quả cầu tuyết không? | - | Quả cầu trên kệ của người xem. |
| Listen. Somebody is knocking! | Nghe kìa. Có người đang gõ! | knocking (twist) | Nico tí hon đập vào kính. |
| Because in this town... | Vì ở thị trấn này... | - | Máy quay chui qua kính, nối liền vào câu đầu tiên. |
