import json
C=[]; HINH=[]
def c(h,tr,sau,*L,dur=None):
    d={'truoc':tr,'sau':sau,'loi':[list(x) for x in L]}
    if dur: d['dur']=dur
    C.append(d); HINH.append(h)
K1,K2,K3,T,T2,S,B,I=['N18'+x for x in 'K1 K2 K3 T T2 S B I'.split()]
QU=lambda ng,g='t':('X','*Quạc!','BS1',0.13,0.2,g,ng)
k=lambda s,f,a,b,g='k',ng=0,*o:('K',s,f,a,b,g,ng,*o)
# A 1-11
c('sợi xích đung đưa trong vệt nắng, máy trượt xuống chỗ tối',.10,.06,k('Thứ này…',K1,.14,1.06,'nhe'))
c('bàn tay gạt rêu: ĐỪNG RÚ…',.02,.12,k('không ai được đụng vô.',K1,1.88,2.83,'nhe'))
c('trăm con cá đứng lại nhìn thẳng vô mình; từ dưới: Cốc. Cốc. Cốc.',.1,.1,dur=1.8)
c('Tèo đeo kính lặn, níu xích kéo; vịt con ngậm phụ',.10,1.25,('T','Kho báu!',T,.13,.63,'h',0))
c('BỤP: nút bật khỏi đáy sông',.42,.55,k('Ai ngờ…',K3,.13,.98,'n'))
c('từ trên trời: cả khúc sông thành xoáy nước, đò quay ở mép; tên phim',.08,.95,k('rút nhầm cái nút…',K3,1.81,2.64,'n'),k('của cả dòng sông!',K3,2.97,3.88,'h',.12))
c('trên đò: ông Sáu ôm chèo, thế giới quay tít',.12,.55,('S','Ớ ớ ớ! Đò tui!',S,.13,1.72,'h',0))
c('mực nước tụt ào ào, lỗ hút cạn: RỘT',.22,1.05,k('Rột một cái…',K1,8.75,9.50,'n'))
c('lòng sông trống trơn, im phăng phắc',.55,1.15,k('cạn queo.',K1,10.35,10.96,'k'))
c('Tèo ôm cái nút, cả xóm kín hai bờ nhìn xuống',.75,.70,('S','Ai…',S,2.95,3.53,'n',0),('S','uống hết sông tui?',S,3.71,4.62,'h',.10))
c('Tèo giấu nút sau lưng, vịt chỉ thẳng',.30,.85,('T','Dạ…',T,1.87,2.38,'k',0),('T','đâu có biết.',T,2.62,3.14,'k',.10),QU(.35,'t'))
# B 12-18
c('cận con cá bống cam trong vũng nước, ngáp',.30,.60,k('Sông cạn…',K1,12.13,12.96,'k'),k('cá hết chỗ thở.',K1,13.17,14.20,'k',.16))
c('bà Tư ra lệnh, cả xóm tuột xuống bờ bùn',.12,.95,('B','Cứu cá!',B,.14,.86,'h',0),('B','Có gì đựng nấy!',B,.98,1.74,'h',.08))
c('hứng cá: nồi, nón, ủng, thau, nhìn từ trên',.12,.60,k('Nồi, nón, ủng…',K1,15.43,17.23,'n'),k('đầy cá!',K1,17.47,18.12,'h',.08))
c('ấm trà của ông Sáu có đuôi cá quẫy',.45,1.15,('S','Trà bữa nay…',S,5.88,6.90,'k',0),('S','biết quẫy.',S,7.10,7.82,'k',.18))
c('Bi vẽ lên bùn; thanh mặt trời',.20,.75,('I','Đậy nút lại…',I,.12,1.06,'n',0),('I','là nước về.',I,1.10,1.88,'n',.05),('I','Mà phải trước khi trời tối!',I,2.66,4.0,'n',.18))
c('quay ra lấy nút: chỉ còn vết tròn',.35,.75,('T','Ủa?',T,4.37,4.66,'n',0),('T','Cái nút đâu?',T,4.88,5.42,'h',.12))
c('vịt trượt bùn trên cái nút',.55,.50,k('Con vịt…',K1,19.40,19.90,'n'),k('lấy làm ván trượt!',K1,19.97,20.68,'h',.05))
# C 19-22
c('Tèo nhào tới trượt bằng bụng',.15,1.35,('T','Đứng lại!',T,6.53,7.05,'h',0))
c('phóng xuyên bộ sườn ghe chìm (không lời)',.1,.1,dur=2.7)
c('bay lên giữa trời, chậm lại, tay hụt',1.25,1.15,QU(0,'t'))
c('rớt bẹp, ngóc đầu; cần cẩu cất lên: kho đồ mất',.95,1.05,k('Đáy sông…',K1,21.85,22.60,'k'),k('là kho đồ mất của cả xóm!',K1,22.70,24.45,'n',.10))
# D 23-31
c('bà Tư moi được cái nồi',.45,.60,('B','Cái nồi của tui!',B,3.03,3.93,'h',0),('B','Mất mười năm!',B,4.66,5.52,'n',.12))
c('Bi và hàng dép toàn chân trái',.35,.90,('I','Mười bảy chiếc dép…',I,5.08,6.20,'k',0),('I','toàn chân trái.',I,6.28,7.24,'k',.16))
c('bài kiểm tra 2 điểm',.35,1.0,('B','Tèo…',B,6.62,7.40,'k',0),('B','cái gì đây?',B,7.50,8.08,'k',.06),('T','Dạ…',T2,.13,.40,'nhe',.45),('T','con cá nó viết đó.',T2,.81,1.85,'k',.15))
c('ông Sáu một mình, có gì loé dưới chân (không lời)',.1,.1,dur=3.0)
c('bàn tay gạt bùn: cây kèn',.95,1.35,('S','Cái kèn…',S,9.02,9.78,'nhe',0),('S','của ba ông.',S,9.90,10.64,'nhe',.22))
c('hồi xưa: cậu bé Sáu thổi kèn, kèn tuột tay',.45,1.05,k('Nó rớt xuống đây,',K2,.14,.99,'k'),k('hồi ông còn nhỏ như Tèo.',K2,1.25,2.78,'k',.14))
c('từ đáy nhìn lên: bóng đò lướt qua, hết ngày tới đêm',.50,1.65,k('Năm mươi năm,',K2,4.13,4.95,'k'),k('ngày nào ông cũng chèo…',K2,5.61,6.86,'k',.18),k('ngang qua nó.',K2,7.51,8.30,'nhe',.22))
c('thổi: bùn phụt, kêu như vịt; vịt trả lời',1.75,.85,QU(0,'t'))
c('lau kèn, thổi lại; cả xóm im lặng nghe (không lời)',.1,.1,dur=6.4)
# E 32-43
c('cá cam nằm nghiêng trong nồi, Tèo cúi xuống',.75,.70,('T','Cá… cá ơi,',T,10.52,11.74,'k',0),('T','ráng nghen!',T,11.78,12.40,'k',.05))
c('vịt con đẩy cái nút lại trước chân Tèo',1.55,.85,QU(0,'t'))
c('ấn nút: bụp, bụp, BỤP',.25,1.50,('S','Một!',S,11.68,12.02,'n',0),('S','Hai!',S,12.84,13.26,'n',.68),('S','Ba!',S,13.98,14.62,'h',.60))
c('Bi áp tai xuống bùn, sỏi nhảy',.55,1.05,('I','Suỵt…',I,8.33,8.78,'nhe',0),('I','nghe gì hông?',I,9.15,9.74,'nhe',.25))
c('tường nước ập tới ở khúc quanh',.75,1.10,k('Nước về!',K2,9.48,9.98,'H'))
c('cả xóm chạy lên đò',.20,.70,('S','Lên đò!',S,15.72,16.40,'h',0),('S','Lẹ lên!',S,16.60,17.30,'h',.05))
c('Tèo ngó đò, ngó cái lỗ còn hở, giật cái nồi',.45,.95,k('Mà cái lỗ…',K2,11.17,12.24,'k'),k('còn hở.',K2,12.38,13.05,'k',.12))
c('Tèo nhảy, nút dưới chân, nồi trên đầu, ngược sáng, chậm lại',.35,1.35,('T','Vô…',T,13.59,13.86,'h',0,1.9),('T','đi!',T,14.12,14.55,'h',.12,1.5))
c('BỤP: nút lọt lỗ, nước sập, tối đen (không lời)',.1,.1,dur=2.0)
c('đò cưỡi đầu sóng',.40,.95,('B','Tèo đâu rồi?!',B,9.18,9.98,'h',0))
c('sóng êm, không thấy Tèo',1.05,1.35,('S','Tèo… ơi…',S,18.47,20.08,'k',0))
c('bọt khí; cái nồi nổi lên, lật ra: Tèo',1.75,1.0,('T','Nồi mười năm…',T,15.63,16.75,'n',0),('T','còn kín ghê!',T,16.98,17.96,'h',.08))
# F 44-46
c('thả cá: vòng cung vàng; cá cam hôn mũi Tèo',.55,1.75,k('Cá về với sông,',K2,14.30,15.28,'k'))
c('đò trôi giữa sông trăng, kèn trọn điệu',.85,2.6,k('kèn về với ông Sáu.',K2,16.16,17.30,'k'))
c('bà Tư trả tờ 2 điểm; Tèo kéo nồi che đầu',.35,1.35,('B','Còn cái này…',B,11.18,12.06,'k',0),('B','về với con.',B,12.36,12.97,'k',.15))
# G 47-52
c('bảng CẤM RÚT, vịt đứng gác',1.0,.75,k('Từ đó,',K2,18.50,19.02,'k'),k('sông có thêm cái bảng.',K2,19.14,20.24,'k',.05))
c('mặt nước chìm xuống đáy, món đồ chưa ai nhận',.40,1.15,k('Còn bạn,',K2,21.45,22.02,'k'),k('sông cạn một ngày…',K2,22.58,24.02,'k',.15),k('bạn mong tìm lại món gì?',K2,24.63,25.74,'n',.18))
c('Xóm Dưới ngập tới nóc; ông cầm chổi gõ trần',1.25,1.20,('G2','Đã ghi đừng rút rồi mà!',S,21.18,22.54,'h',0))
c('Tèo nằm ngó trời, sợi xích từ trên trời',1.30,.55,('T','Ủa…',T,19.22,19.64,'k',0),('T','trời cũng có nút hả?',T,19.84,20.99,'k',.15))
c('cả xóm nhào tới',.30,.40,('S','Đừng!',S,23.81,24.24,'H',0),('B','*Đừng!',B,14.26,14.64,'h','cung'),('I','*Đừng!',I,10.93,11.32,'h','cung'))
c('BỤP: cả khung hình xoáy vô lỗ, về lại sợi xích đầu phim (không lời)',.1,.1,dur=2.0)
json.dump(C,open('scenes/cai-nut.loi.json','w'),ensure_ascii=False,indent=0); json.dump(HINH,open('/home/user/zico/studio/cong-cu/lam-viec/cu/hinh18.json','w'),ensure_ascii=False); print(len(C))
