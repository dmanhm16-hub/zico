import json,sys
A=json.load(open('out/giong/KD38.moc.json'))
# giọng ông Thức, ông Sáng, thằng Chớp: python3 loi38.py [ut] [sg] [ch]   (1 hoặc 2)
UK,SK,HK=[(sys.argv[i] if len(sys.argv)>i else '1') for i in(1,2,3)]
def K(i,s,g='k',ng=0): r=A[i-1]; return ['K',s,'KD38',r[1],r[2],g,ng]
def T(v,s,f,a,b,g='k',ng=0,*o): return [v,s,f,a,b,g,ng,*o]
# 0 Vịt gì mà say sóng 1 Ông ở một mình hổng buồn hả 2 Nó nháy lại kìa 3 Tối mai mình lên coi 4 Kẹt nút 5 kẹt nút 6 ba mươi năm kẹt nút 7 Ổng nuôi ma biển 8 Nó biết nhái
T1=[(.11,1.19),(2.43,3.68),(4.86,5.66),(6.82,7.72),(8.9,9.27),(9.76,10.12),(10.63,11.53),(12.71,13.58),(14.71,15.3)]
# 0 Con xin lỗi 1 Bạn ông tên gì(không dùng) 2 Hổng biết tên 3 sao là bạn 4 Sao ông hổng qua chơi 5 Ủa 6 Bà con ơi 7 Dậy 8 Bên kia 9 ở đây nè 10 Ủa 11 cái thứ tư là của ai
T2=[(.21,1.01),(2.1,2.87),(4.08,5.2),(5.58,6.27),(7.48,8.44),(9.65,9.99),(11.1,11.75),(12.06,12.41),(13.56,14.1),(14.37,14.87),(16.1,16.4),(16.67,17.63)]
T3=[(.13,.95),(1.23,1.64)]
TE=lambda s,i,g='k',ng=0:T('T',s,'N38T',*T1[i],g,ng)
TF=lambda s,i,g='k',ng=0:T('T',s,'N38T2',*T2[i],g,ng)
TG=lambda s,i,g='k',ng=0:T('T',s,'N38T3',*T3[i],g,ng)
SA=lambda s,i,g='k',ng=0:T('S',s,'N38SA',*[(.11,2.44),(3.56,5.45)][i],g,ng)
# 0 Tại 1 kẹt nút 2 Hổng 3 Tránh ra 4 Đèn này nháy bậy 5 là có người hổng về được 6 Bạn ông đó 7 Hổng biết 8 Giống như hỏi 9 còn đó hông 10 Tại đêm nào cũng có 11 Người giữ đèn 12 đâu có bỏ đèn 13 Đèn còn sáng 14 mà hổng chào 15 Ông hổng đi được 16 Ủa 17 đèn mình đẹp dữ
U1=[(.01,.73),(.97,1.49),(3.05,3.31),(4.29,4.57),(5.9,6.68),(7.3,8.83),(10.16,10.66),(11.78,12.26),(13.41,14.21),(14.42,15.14),(16.17,18.03),(18.87,19.86),(20.07,20.83),(21.74,22.7),(22.87,23.62),(24.76,25.88),(26.96,27.21),(27.94,28.74)]
U2=[(0,.75),(.89,1.25),(2.27,2.49),(2.95,3.36),(4.47,5.38),(5.63,6.87),(8.01,8.59),(9.5,9.95),(10.81,11.64),(12.09,12.93),(13.65,14.96),(16.05,16.85),(17.23,18.02),(18.7,19.58),(19.76,20.51),(20.79,21.45),(22.63,22.9),(23.61,24.51)]
UT=lambda s,i,g='k',ng=0,*o:T('UT' if UK=='1' else 'UT2',s,'N38U'+UK,*(U1 if UK=='1' else U2)[i],g,ng,*o)
# 0 Chớp ơi 1 bên đó chào chưa con 2 Sao bữa nay… chào trễ vậy
G1=[(.01,1.04),(1.3,2.92),(3.41,5.7)]; G2=[(.02,1.03),(1.49,3.13),(3.83,5.86)]
SG=lambda s,i,g='k',ng=0:T('SG' if SK=='1' else 'SG2',s,'N38G'+SK,*(G1 if SK=='1' else G2)[i],g,ng)
# 0 Chết 1 Con chưa chào bên kia 2 Nội con hổng thấy đèn 3 mười năm rồi
H1=[(0,.39),(.74,1.88),(2.35,3.58),(3.88,4.99)]; H2=[(.13,.41),(.81,1.92),(2.95,4.33),(4.5,5.29)]
CH=lambda s,i,g='k',ng=0:T('CH' if HK=='1' else 'CH2',s,'N38H'+HK,*(H1 if HK=='1' else H2)[i],g,ng)
Q=lambda s='*QUẠC!',g='n',ng=0,c=0: ['F',s,'N26T',24.92,25.19,g,ng,1.3,c]
# (im đầu, im cuối, lời)   -- "gu" trong nen38.py = ba cái cạch, lấy mốc từ hình
C=[
 (1.30,.35,[K(1,'Ngọn đèn này…','nhe'),K(2,'đêm nào cũng nháy mắt BA cái!','n',.12)]),                  # 1
 (.70,.90,[UT('Tại…',0,'nhe'),UT('kẹt NÚT.',1,'k',.14)]),                                                # 2
 (.50,1.70,[K(3,'Mà ngoài biển đen thui…','nhe'),K(4,'có ai nháy LẠI.','k',.90)]),                      # 3
 (1.70,.90,[K(5,'Ông Sáu chở gạo ra đảo.'),K(6,'Tèo đi KÉ!','n',.20)]),                                  # 4
 (1.70,1.10,[TE('Vịt gì mà say SÓNG?!',0,'n')]),                                                         # 5
 (2.60,1.10,[K(7,'Trên đó có đúng MỘT người.')]),                                                        # 6
 (1.50,1.30,[TE('Ông ở một mình hổng BUỒN hả?',1),UT('Hổng.',2,'k',.70)]),                              # 7
 (1.70,1.30,[K(8,'Tụi nhỏ trên đảo nói…','nhe'),K(9,'ngoài đó có CON MẮT.','nhe',.30)]),                # 8
 (4.20,1.20,[TE('Nó nháy LẠI kìa!',2,'n')]),                                                             # 9
 (1.60,.80,[TE('Tối mai mình lên COI.',3,'nhe'),Q(ng=.30)]),                                             # 10
 (1.90,1.50,[K(10,'Một trăm hai mươi bảy bậc.'),K(11,'Con vịt leo được…','k',.60),K(12,'BẢY.','n',.35)]), # 11
 (2.00,1.00,[TE('Kẹt nút…',4,'nhe'),TE('kẹt nút…',5,'nhe',.45),TE('ba mươi NĂM kẹt nút?!',6,'n',.35)]), # 12
 (2.20,2.90,[K(13,'Đúng chín giờ…','nhe'),K(14,'ổng bấm.','nhe',.40)]),                                  # 13
 (3.20,1.60,[K(15,'Ủa…','nhe'),K(16,'ổng biết CƯỜI hả?','k',.25)]),                                      # 14
 (2.30,1.10,[TE('Ổng nuôi MA biển!',7,'n')]),                                                            # 15
 (2.40,2.30,[K(17,'Tèo bấm thử…','nhe'),K(18,'BỐN cái.','k',1.60)]),                                     # 16
 (3.60,1.10,[TE('Nó biết NHÁI!',8,'n')]),                                                                 # 17
 (2.60,2.60,[K(19,'Ngọn hải đăng…'),K(20,'mở TIỆC!','n',.20)]),                                          # 18
 (2.60,3.60,[UT('TRÁNH ra!',3,'n')]),                                                                      # 19
 (2.60,1.60,[UT('Đèn này nháy bậy…',4,'nhe'),UT('là có người hổng VỀ được.',5,'nhe',.35),TF('Con xin lỗi…',0,'nhe',1.0)]), # 20
 (2.80,2.00,[K(21,'Hổng phải ma…','nhe'),K(22,'là một ngọn đèn KHÁC.','nhe',.50)]),                     # 21
 (1.70,1.50,[UT('Bạn ông đó.',6,'nhe'),TG('Bạn của ông…',0,'nhe',.60),TG('tên GÌ?',1,'k',.10),UT('Hổng biết.',7,'nhe',.90)]), # 22
 (2.80,2.40,[K(23,'Ba mươi năm trước…','nhe'),K(24,'đèn ông TẮT.','nhe',.35),K(25,'Bên kia nháy ba cái.','nhe',1.10)]), # 23
 (3.20,1.70,[UT('Giống như hỏi…',8,'nhe'),UT('còn đó HÔNG?',9,'nhe',.35)]),                              # 24
 (3.20,2.60,[K(26,'Từ bữa đó…','nhe'),K(27,'hổng đêm nào THIẾU.','nhe',.60)]),                          # 25
 (1.50,1.80,[TF('Hổng biết tên…',2,'nhe'),TF('sao là BẠN?',3,'nhe',.25),UT('Tại đêm nào cũng CÓ.',10,'nhe',1.30)]), # 26
 (2.60,2.60,[TF('Sao ông hổng qua CHƠI?',4,'nhe'),UT('Người giữ đèn…',11,'nhe',1.0),UT('đâu có bỏ đèn.',12,'nhe',.35)]), # 27
 (6.40,1.90,[TF('Ủa…',5,'nhe')]),                                                                         # 28
 (4.20,1.60,[UT('Đèn còn sáng…',13,'nhe'),UT('mà hổng CHÀO.',14,'nhe',.45)]),                            # 29
 (4.00,1.90,[UT('Ông hổng ĐI được.',15,'nhe')]),                                                          # 30
 (2.90,1.30,[TF('Bà con ơi!',6,'n'),TF('DẬY!',7,'n',.20)]),                                               # 31
 (3.20,2.60,[K(28,'Cả đảo…','nhe'),K(29,'leo LÊN.','k',.55)]),                                            # 32
 (2.40,2.00,[SA('Ba mươi năm ông giữ đèn cho tụi tui VỀ.',0,'nhe'),SA('Bữa nay tụi tui giữ cho ông ĐI.',1,'nhe',.70)]), # 33
 (1.90,2.00,[K(30,'Một ngọn đèn…','nhe'),K(31,'bốn mươi người CANH!','k',.25)]),                         # 34
 (3.60,2.40,[UT('Ủa…',16,'nhe'),UT('đèn mình đẹp DỮ.',17,'nhe',.55)]),                                    # 35
 (2.80,3.00,[K(32,'Ghe câu mực…','k'),K(33,'nối thành một con ĐƯỜNG.','k',.45)]),                        # 36
 (4.60,0,[]),                                                                                              # 37
 (3.30,1.40,[K(34,'Hổng có chuyện gì hết.','k'),K(35,'Nó…','k',.40),K(36,'ngủ QUÊN!','n',.25)]),         # 38
 (1.70,1.60,[CH('Chết!',0,'n'),CH('Con chưa CHÀO bên kia!',1,'n',.15),TF('Bên kia…',8,'nhe',.80),TF('ở ĐÂY nè.',9,'nhe',.30)]), # 39
 (3.20,1.90,[SG('Chớp ơi…',0,'nhe'),SG('bên đó chào CHƯA con?',1,'nhe',.25),CH('Nội con hổng thấy đèn…',2,'nhe',1.20),CH('mười năm RỒI.',3,'nhe',.35)]), # 40
 (3.00,2.20,[K(37,'Vậy mà đêm nào…','nhe'),K(38,'ổng cũng HỎI.','nhe',.60)]),                            # 41
 (10.50,0,[]),                                                                                             # 42
 (2.20,3.20,[SG('Sao bữa nay… chào TRỄ vậy?',2,'nhe')]),                                                  # 43
 (2.40,2.80,[K(39,'Đèn đâu chỉ để soi ĐƯỜNG.','nhe'),K(40,'Nó nói…','nhe',.80),K(41,'tui còn ĐÂY nè.','nhe',.50)]), # 44
 (5.80,2.20,[TF('Ủa…',10,'nhe'),TF('cái thứ TƯ là của ai?!',11,'n',.30)]),                                # 45
]
assert len(C)==45
GIU={19,20,21,22,23,24,25,26,27,28,29,30,32,33,35,36,37,40,41,42,43,44}   # cảnh cần thở
def co(l): return [[*r[:6],(round(r[6]*.72,2) if not isinstance(r[6],str) else r[6]),*r[7:]] for r in l]
C=[(round(a*(.80 if not l else .70),2),round(b*.56,2),co(l)) if i+1 in GIU else (round(a*.70,2) if a>1 else a,round(b*.58,2),co(l)) for i,(a,b,l) in enumerate(C)]
L=[dict(truoc=a,sau=b,loi=l,**({'dur':a} if not l else {})) for a,b,l in C]
json.dump(L,open('scenes/ngon-den-nhay-ba-cai.loi.json','w'),ensure_ascii=False)
