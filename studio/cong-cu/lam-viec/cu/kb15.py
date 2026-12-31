import json
C=[]; HINH=[]
def c(h,tr,sau,*L,dur=None):
    d={'truoc':tr,'sau':sau,'loi':[list(x) for x in L]}
    if dur: d['dur']=dur
    C.append(d); HINH.append(h)
K1,K2,K3,T1,T2,B,S,I='CK1 CK2 CK3 CT1 CT2 CB1 GS1 CI1'.split()
QU=lambda ng:('X','*Quạc!','BS1',0.13,0.2,'t',ng)
HAI=lambda ng,g='h':('W','*HAI!',S,18.72,19.19,g,ng,1.3)
# 1-6 MỒI
c('Máy nằm dưới đáy giếng nhìn lên: Tèo thả viên kẹo, kẹo rơi thẳng vô ống kính',.08,.12,('K','Bỏ xuống giếng một viên kẹo…',K1,.10,1.83,'n',0))
c('Hai viên kẹo bắn vọt lên khỏi miệng giếng, máy bay theo',.10,.45,('K','giếng trả HAI!',K1,2.41,3.30,'H',0))
c('Con vịt trượt xuống, hai con vịt bắn lên',.12,.85,('K','Bỏ một con vịt…',K1,4.49,5.18,'n',0),('K','trả HAI con vịt!',K1,5.77,6.41,'h',.35),QU(.20))
c('Bà Tư đi ngang, đạp trúng chỗ trơn, chới với trên miệng giếng',.12,.55,('K','Rồi… bà Tư…',K1,7.62,8.33,'n',0),('B','Ớ ớ! Trơn quá!',B,.11,1.47,'h',.10),('K','trượt chân!',K1,9.06,9.84,'h',.05))
c('Im. Nước sôi ùng ục. HAI bà Tư bật lên cùng lúc',1.15,.55,('B','*TÈO ƠI!',B,2.75,3.45,'H',0),('E','*TÈO ƠI!',B,2.75,3.45,'H','cung'))
c('Tèo đứng giữa, hai bà Tư hai bên chống nạnh; bảng đếm BÀ TƯ ×2',.15,.45,('K','Giờ Tèo có tới hai bà Tư.',K1,11.01,12.41,'n',0),('K','Mà hai bà… cùng giận!',K1,13.16,15.17,'h',.20))
# 7-12 ba bà
c('Tèo nhìn trái, nhìn phải',.20,.35,('T','Bà nào… là bà thiệt?',T1,.13,1.48,'n',0))
c('Hai bà chỉ tay vô nhau, máy lia qua lia lại',.15,.30,('B','Tui là bà Tư thiệt!',B,4.62,5.63,'h',0),('E','Tui mới thiệt!',B,6.87,7.63,'h',.08))
c('Bà số hai xắn tay áo, tự nhảy tùm xuống',.15,.95,('E','Để tui xuống, cho gọn!',B,8.84,10.34,'n',0))
c('Máy bay một vòng quanh giếng, nước sáng lên; giếng ợ: HAI!',.15,.60,('K','Bớt một bà…',K1,16.40,17.29,'k',0),('K','giếng trả lại hai.',K1,17.99,18.93,'k',.15),HAI(.45,'H'))
c('Bài toán hiện trên đầu ba bà: 2 − 1 + 2 = 3',.20,.50,('K','Hai trừ một,',K1,20.20,20.84,'n',0),('K','cộng hai…',K1,21.55,22.30,'n',.18),('K','là BA bà!',K1,22.95,23.71,'H',.25))
c('Ba bà cùng la, tóc Tèo bay ngược ra sau',.30,.60,('B','*TÈO ƠI!',B,2.75,3.45,'H',0),('E','*TÈO ƠI!',B,2.75,3.45,'H','cung'))
# 13-20 cả xóm nhân đôi
c('Ông Sáu cúi xuống coi, bộ râu dài kéo ông tuột luôn',.25,1.25,('S','Để ông coi cái giếng.',S,.11,1.20,'n',0))
c('Hai ông Sáu cúi chào nhau rất lịch sự',.35,.55,('S','Chào ông.',S,2.57,2.99,'n',0),('Q','Dạ, chào ông!',S,4.35,5.29,'n',.25))
c('Bi rớt một chiếc dép, giếng trả hai chiếc cùng bên trái',.35,.60,('I','Ủa? Hai chiếc dép…',I,.13,1.51,'n',0),('I','cùng bên trái!',I,2.19,2.96,'n',.18))
c('Máy cất cao: ngã ba xóm đông nghẹt người giống nhau',.20,.70,('K','Trưa đó, Xóm Lá đông gấp đôi.',K2,.16,2.22,'n',0))
c('Một nồi cơm nhỏ xíu, vòng người đói nhìn vô',.20,.60,('K','Mà nồi cơm…',K2,3.43,4.54,'k',0),('K','vẫn có một.',K2,5.05,5.61,'n',.22))
c('Tèo ôm nồi cơm chạy ra giếng, máy chạy lùi',.20,.55,('T','Dễ ợt! Con có cách!',T1,2.80,4.01,'h',0))
c('Một nồi rơi xuống, hai nồi bay lên, cơm nóng nghi ngút',.35,.90,('K','Một nồi…',K2,6.95,7.48,'n',0),('K','thành HAI!',K2,8.12,8.57,'H',.45))
c('Tèo khoanh tay, nắng chiếu sau đầu như tượng',.25,.45,('K','Tèo thấy mình thông minh dữ lắm.',K2,9.81,11.21,'n',0))
# 21-25 dại
c('Tèo cầm cuốn bài tập hai ngón tay, buông ra',.25,.55,('T','Thả bài tập xuống, cho mất luôn!',T1,5.28,6.86,'n',0))
c('Hai cuốn bài tập rớt trúng đầu Tèo',.25,.50,HAI(0),('T','Trời ơi, hai cuốn!',T1,8.17,9.37,'h',.55))
c('Tèo soi mặt nước, thấy bóng mình cười lại',.25,.50,('K','Rồi Tèo nghĩ ra…',K2,12.38,13.53,'k',0),('K','một chuyện dại nhứt đời.',K2,14.13,15.38,'n',.15))
c('Bong bóng nghĩ: một Tèo học, một Tèo thả diều',.25,.50,('T','Có hai Tèo,',T1,10.62,11.33,'n',0),('T','một đứa học, một đứa chơi!',T1,12.04,13.59,'n',.18))
c('Tèo đạp trúng chiếc dép của Bi, chới với… TÙM!',.20,.85,('K','Vừa nói xong…',K2,16.62,17.91,'n',0),('K','trượt chân!',K2,18.51,19.02,'h',.22))
# 26-32 tám Tèo
c('Hai Tèo ướt nhẹp chỉ vô mặt nhau',.55,.35,('T','Mày đi học đi!',T1,14.94,15.66,'h',0),('H','Mày đi đi!',T1,16.97,17.48,'h',.10))
c('Hai Tèo cùng lăn ra ngủ, cùng một kiểu',.20,.60,('K','Hai Tèo,',K2,20.22,20.82,'k',0),('K','lười y như nhau.',K2,21.07,22.07,'n',.10))
c('Bốn, rồi tám Tèo bật ra khỏi giếng, số nhảy theo',.20,.70,('K','Giành qua, giành lại…',K2,23.36,24.90,'n',0),('K','thành BỐN!',K2,25.59,26.05,'h',.25),('K','Thành TÁM!',K2,27.02,27.47,'H',.35))
c('Tám Tèo vây nồi cơm, máy cắm từ trên xuống: nồi sạch trơn',.20,.60,('K','Tám Tèo, tám cái miệng.',K2,28.64,30.03,'n',0),('K','Nồi cơm sạch trơn!',K2,30.71,31.74,'h',.20))
c('Cận viên kẹo cuối cùng giữa vòng mặt Tèo',.25,.55,('K','Cả xóm chỉ còn…',K2,33.00,34.51,'k',0),('K','đúng một viên kẹo.',K2,34.92,35.76,'k',.12))
c('Tám Tèo cùng chồm vô ống kính',.45,.50,('T','*CỦA TUI!',T1,18.84,19.33,'H',0),('H','*CỦA TUI!',T1,18.84,19.33,'H','cung'))
c('Hai bà kéo co cây chổi, hai ông giành cái ghế',.15,1.05,('K','Cả xóm giành nhau!',K3,.11,1.08,'h',0),('B','Của tui!',B,11.65,12.30,'h',.10),('E','Của tui!',B,11.65,12.30,'h',.05))
# 33-36 chữ dưới rêu
c('Giếng rung, nước dâng tới miệng, sắp trào',1.0,1.0,HAI(0,'H'))
c('Ông Sáu chùi lớp rêu trên thành giếng',.25,.40,('S','Khoan! Có chữ nè!',S,6.65,7.94,'h',0))
c('Hai dòng chữ khắc đá sáng lên theo lời đọc',.30,.80,('S','Giành… thì thành hai.',S,9.12,10.52,'n',0),('S','Nhường… thì còn một.',S,11.53,13.12,'n',.45))
c('Vertigo vô mặt Tèo',.20,.55,('T','Nhường hả?',T1,20.64,21.22,'n',0),('K','Mà nhường…',K3,2.34,3.43,'k',.35),('K','là chuyện Tèo dở nhứt.',K3,3.86,4.87,'n',.12))
# 37-40 người lớn nhường trước
c('Hai ông Sáu, một cái ghế, mời qua mời lại',.25,.30,('S','Ông ngồi trước đi.',S,14.25,15.10,'k',0),('Q','Thôi, ông ngồi đi.',S,16.39,17.39,'k',.20))
c('BỤP! hai ông nhập lại, ngồi xuống',.75,.45,('K','Còn MỘT ông!',K3,6.12,6.78,'h',0))
c('Ba bà chuyền nhau chén chè',.25,.30,('B','Bà ăn trước đi.',B,13.46,14.46,'k',0),('E','Thôi, bà ăn đi.',B,15.61,16.85,'k',.18))
c('BỤP BỤP! ba bà còn một, bà cười hiền',.25,.60,('K','Ba bà…',K3,8.06,8.94,'k',0),('K','còn MỘT bà!',K3,9.66,10.44,'h',.30))
# 41-47 vòng kẹo
c('Từ trên cao: tám Tèo ngồi vòng tròn, viên kẹo ở giữa',.30,.55,('K','Còn tám Tèo,',K3,11.68,12.53,'k',0),('K','với một viên kẹo.',K3,13.12,14.06,'k',.15))
c('Tèo cầm kẹo, bụng réo, nuốt nước miếng (không lời)',.10,.10,dur=2.4)
c('Tèo chìa viên kẹo ra, tay còn run',.30,.50,('T','Thôi… nè.',T2,.16,.99,'k',0),('T','Mày ăn đi.',T2,1.77,2.33,'k',.30))
c('Tèo kia đẩy lại: BỤP, hai đứa thành một',.25,.70,('H','Hông, mày ăn đi.',T2,3.81,4.77,'k',0))
c('Máy đi theo viên kẹo chuyền tay, mỗi lần nhường là BỤP',.20,.45,('K','Viên kẹo đi một vòng.',K3,15.35,16.30,'k',0),('T','Mày ăn đi.',T2,6.08,6.53,'n',.25),('H','Ăn đi nè.',T2,7.71,8.28,'n',.25))
c('Số đếm to: 8, 4, 2, 1; các Tèo nhập lại theo từng số',.25,.85,('K','*Tám…',K3,17.53,17.85,'n',0),('K','*bốn…',K3,18.55,18.96,'n',.55),('K','*hai…',K3,19.69,20.36,'n',.50),('K','*một.',K3,21.32,21.56,'k',.55))
c('Một mình Tèo với viên kẹo, gió thổi; Bi đứng xa ngó (không lời)',.10,.10,dur=2.6)
# 48-51 cho đi
c('Tèo ngồi xuống ngang tầm Bi, đưa kẹo',.25,.65,('T','Bi ơi, cho em nè.',T2,9.61,10.92,'k',0))
c('RẮC! Bi bẻ đôi viên kẹo',.95,.60,('I','Anh một nửa,',I,4.15,4.87,'k',0),('I','em một nửa.',I,5.41,6.18,'k',.20))
c('Hai anh em ngậm kẹo nhìn hoàng hôn, máy vòng ra sau lưng',.40,1.05,('K','Cho đi một…',K3,22.77,23.31,'k',0),('K','mà được hai.',K3,24.04,24.65,'k',.40))
c('Cả xóm ăn chung một nồi, ai cũng gắp cho người kế bên',.55,.45,('K','Vậy là hết chuyện.',K3,25.82,26.57,'k',0))
# 52-55 chốt
c('Khựng: hai con vịt giành một con ốc',.12,.55,('K','*Khoan!',K3,27.75,28.20,'H',0),('K','Còn HAI con vịt!',K3,28.84,29.53,'h',.15),QU(.15))
c('Tèo ngồi khuyên hai con vịt; tụi nó quay lưng: Hứ!',.20,.95,('T','Hai đứa nhường nhau đi, nghen!',T2,12.05,13.51,'n',0),QU(.35))
c('Bà Tư đậy nắp giếng, nhìn thẳng máy',.35,.45,('B','Giếng thiệt nguy hiểm lắm,',B,18.26,19.50,'n',0),('B','mấy con đừng lại gần nghen!',B,20.23,21.43,'n',.15))
c('Nắp giếng hé ra, máy lao xuống nước, nối về cảnh 1',.25,.70,('K','Còn bạn, có cái giếng này,',K3,30.77,32.19,'k',0),('K','bạn bỏ cái gì xuống?',K3,32.94,33.90,'n',.22),HAI(.45))
json.dump(C,open('scenes/gieng.loi.json','w'),ensure_ascii=False,indent=0); json.dump(HINH,open('/home/user/zico/studio/cong-cu/lam-viec/cu/hinh15.json','w'),ensure_ascii=False); print(len(C))
