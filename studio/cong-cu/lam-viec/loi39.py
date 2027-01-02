import json,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import moc39 as Z
A=json.load(open('out/giong/KD39.moc.json'))
# giọng cô Mây, thằng Sín: python3 loi39.py [my] [si]   (1 hoặc 2)
MK,SK=[(sys.argv[i] if len(sys.argv)>i else '1') for i in(1,2)]
def K(i,s,g='k',ng=0): r=A[i-1]; return ['K',s,'KD39',r[1],r[2],g,ng]
def T(v,s,f,a,b,g='k',ng=0,*o): return [v,s,f,a,b,g,ng,*o]
# 0 Mây ở dưới chân mình luôn 1 Người 2 đâu 3 Nó bị ma nhập 4 Hai mươi con 5 Bài này sai trật lất 6 Mà tụi nó 7 đâu 8 Cô biết hết 9 mà cô làm thinh hả 10 Thứ Sáu 11 là hết trường hả cô
T1=[(.13,1.31),(2.51,2.97),(3.28,3.57),(4.76,5.47),(5.60,6.32),(7.49,8.4),(9.60,10.30),(10.57,11.0),(12.36,13.0),(13.30,14.38),(15.65,16.22),(16.28,17.42)]
# 0 Vậy cô còn kêu tên tụi nó chi 1 Vịt 2 tụi mình có việc rồi 3 Lẹ lên anh Hai 4 Thứ Sáu đó 5 Coi chừng 6 trễ học 7 Ủa 8 sao vịt mười mà con bốn
T2=[(.12,1.74),(2.94,3.15),(3.38,4.35),(5.65,6.55),(6.70,7.27),(8.48,9.19),(9.41,9.86),(11.09,11.44),(11.73,12.98)]
TE=lambda s,i,g='k',ng=0:T('T',s,'N39T',*T1[i],g,ng)
TF=lambda s,i,g='k',ng=0:T('T',s,'N39T2',*T2[i],g,ng)
AH=lambda s,i,g='k',ng=0:T('S',s,'N39AH',*[(.14,1.02),(1.75,2.98)][i],g,ng)
CN=lambda s,i,g='k',ng=0:T('CN2',s,'N39CN',*[(.2,1.18),(1.61,1.96),(2.61,3.42),(3.46,4.16)][i],g,ng)
MY=lambda s,i,g='k',ng=0:T('MY' if MK=='1' else 'MY2',s,'N39M'+MK,*getattr(Z,'M'+MK)[i],g,ng)
SI=lambda s,i,g='k',ng=0,*o:T('SI' if SK=='1' else 'SI2',s,'N39S'+SK,*getattr(Z,'S'+SK)[i],g,ng,*o)
# giọng giả: ồm (Páo) hạ 5 nửa cung, éo (Mẩy) nâng 3,5
OM=lambda s,i,g='n',ng=0:SI(s,i,g,ng,1.0,-5); EO=lambda s,i,g='k',ng=0:SI(s,i,g,ng,1.05,3.5)
PA=lambda s,i,g='k',ng=0,*o:T('PA',s,'N39P',*[(.14,1.28),(2.4,2.97),(3.20,4.02),(8.12,8.41),(8.62,9.44)][i],g,ng,*o)
Q=lambda s='*QUẠC!',g='n',ng=0,c=0: ['F',s,'N26T',24.92,25.19,g,ng,1.3,c]
C=[
 (1.55,.35,[K(1,'Trường này…','nhe'),K(2,'có đúng MỘT học trò!','n',.16)]),                                # 1
 (.45,.55,[MY('Páo!',0,'n'),OM('Dạ CÓ!',0,'n',.55),MY('Mẩy!',1,'n',.45),EO('Dạ có…',1,'k',.60)]),          # 2
 (1.10,1.70,[K(3,'Mà cô điểm danh…','nhe'),K(4,'đủ HAI MƯƠI đứa.','k',.45)]),                              # 3
 (1.60,.90,[K(5,'Anh Hai chở áo ấm lên NÚI.'),K(6,'Tèo với con vịt…','k',.20),K(7,'áp tải.','n',.25)]),    # 4
 (2.00,1.30,[TE('Mây ở dưới CHÂN mình luôn!',0,'n')]),                                                      # 5
 (1.20,1.50,[K(8,'Hết đường xe, tới NGỰA.'),K(9,'Hết đường ngựa…','k',.45),K(10,'tới CHÂN.','n',.30)]),    # 6
 (1.80,1.10,[AH('Hai mươi áo…',0,'k'),AH('mà có MỘT đứa hả cô?',1,'k',.25),MY('HAI MƯƠI đứa chứ anh.',2,'k',.55)]), # 7
 (1.60,1.50,[K(11,'Mười chín cái ghế trống…','nhe'),K(12,'mà không có hột BỤI.','nhe',.35)]),              # 8
 (1.10,1.60,[SI('Chỗ đó có NGƯỜI rồi!',2,'n'),TE('Người…',1,'k',.70),TE('ĐÂU?!',2,'n',.30)]),              # 9
 (.90,1.90,[MY('Hai nhân BẢY?',3,'k'),OM('Mười LĂM!',3,'n',.50),EO('Mười…',4,'k',.55),EO('bốn.',5,'k',.20)]), # 10
 (2.20,2.20,[K(13,'Ra chơi, nó kéo co với cây ĐÀO.'),K(14,'Nó…','k',.50),K(15,'THUA.','k',.55)]),          # 11
 (1.60,1.20,[K(16,'Một mình nó…','nhe'),K(17,'ôm về HAI MƯƠI cuốn vở.','k',.25)]),                         # 12
 (3.30,.90,[TE('Nó bị MA nhập!',3,'n'),TE('Hai mươi CON!',4,'n',.20)]),                                     # 13
 (1.50,2.30,[Q()]),                                                                                          # 14
 (1.40,1.20,[TE('Bài này sai TRẬT lất!',5,'n'),SI('Thằng Páo dốt toán.',6,'k',.50),SI('Phải sai…',7,'k',.35),SI('mới ĐÚNG nó.',8,'k',.25)]), # 15
 (.90,1.20,[SI('Mẩy hay KHÓC.',9,'k'),SI('Tủa viết TO.',10,'n',.75),SI('Lềnh thì…',11,'k',.65),SI('ngủ gục.',12,'nhe',.35)]), # 16
 (1.90,1.90,[TE('Mà tụi nó…',6,'nhe'),TE('ĐÂU?',7,'k',.25),SI('Dưới PHỐ.',13,'nhe',1.30)]),                # 17
 (4.60,1.90,[K(18,'Cả bản xuống phố LÀM.','nhe'),K(19,'Mỗi sáng…','nhe',.60),K(20,'bớt một đứa.','nhe',.40)]), # 18
 (2.20,2.80,[PA('Giữ chỗ cho tao NHA!',0,'n')]),                                                            # 19
 (2.00,1.90,[SI('Nó về mà theo không kịp bài…',14,'nhe'),SI('nó mắc cỡ, nó NGHỈ luôn.',15,'nhe',.35),SI('Nên tao chép giùm.',16,'nhe',.70)]), # 20
 (2.80,1.80,[K(21,'Còn cô…','nhe'),K(22,'thức khuya chấm ĐỦ hai mươi cuốn.','nhe',.35)]),                  # 21
 (1.80,1.50,[TE('Cô biết hết…',8,'nhe'),TE('mà cô làm THINH hả?',9,'nhe',.25),MY('Còn cái này…',4,'nhe',1.20),MY('cô chưa dám nói với NÓ.',5,'nhe',.25)]), # 22
 (3.00,1.80,[TE('Thứ Sáu…',10,'nhe'),TE('là hết TRƯỜNG hả cô?',11,'nhe',.30)]),                            # 23
 (1.80,2.60,[TF('Vậy cô còn kêu tên tụi nó CHI?',0,'nhe'),MY('Vì hồi đó…',6,'nhe',2.40),MY('có người kêu tên CÔ.',7,'nhe',.35)]), # 24
 (2.20,2.00,[K(23,'Hồi nhỏ, cô cũng bỏ học.','nhe'),K(24,'MỘT năm.','nhe',.50),K(25,'Sáng nào thầy cũng kêu tên cô.','nhe',1.0)]), # 25
 (5.20,2.60,[T('NM','Dạ…','N39L',.01,.93,'nhe'),T('NM','CÓ.','N39L',1.29,1.87,'nhe',.35),K(26,'Y như…','nhe',1.90),K(27,'chưa đi bữa NÀO.','nhe',.40)]), # 26
 (2.80,1.20,[TF('Vịt…',1,'k'),TF('tụi mình có VIỆC rồi.',2,'k',.35)]),                                     # 27
 (2.60,1.90,[K(28,'Mất mười chín cuốn vở.'),K(29,'Được…','k',.45),K(30,'MỘT con vịt.','n',.35)]),          # 28
 (1.60,1.30,[TF('Lẹ lên anh Hai!',3,'n'),TF('Thứ SÁU đó!',4,'n',.15)]),                                     # 29
 (1.20,1.90,[MY('Hai cộng HAI?',8,'k'),Q('Quạc…','k',.60),Q('quạc…','k',.22),Q('quạc…','k',.22),Q('QUẠC!','n',.45,1),MY('Mười ĐIỂM!',9,'n',.50)]), # 30
 (2.60,1.50,[PA('Sao nó biết…',1,'n'),PA('tao sai chỗ NÀY?!',2,'n',.20)]),                                  # 31
 (3.60,3.00,[SI('Chỗ mày…',17,'nhe'),SI('tao còn GIỮ.',18,'nhe',.40)]),                                     # 32
 (3.60,2.60,[K(31,'Mười chín cuốn vở…','nhe'),K(32,'mười chín đứa ngồi IM.','nhe',.50)]),                  # 33
 (2.20,1.50,[CN('Lên NÚI hả?',0,'k'),CN('Lên!',1,'n',.45),CN('Chuyến này…',2,'k',.55),CN('khỏi trả tiền.',3,'k',.15)]), # 34
 (3.00,2.20,[TF('Coi chừng…',5,'nhe'),TF('TRỄ học!',6,'k',.25)]),                                           # 35
 (3.20,2.00,[K(33,'Sáng thứ Sáu.','nhe'),K(34,'Buổi học…','nhe',.70),K(35,'CUỐI.','nhe',.50)]),            # 36
 (1.40,2.40,[MY('Páo…',10,'nhe'),SI('Cô ơi…',19,'nhe',4.60),SI('con đọc lá thư đó lâu RỒI.',20,'nhe',.40)]), # 37
 (3.60,5.60,[MY('PÁO!',11,'h')]),                                                                            # 38
 (2.60,3.60,[T('PA','Dạ…','N39P2',4.17,4.60,'n'),T('PA','CÓ!','N39P2',2.44,2.95,'n',.40)]),                # 39
 (.70,1.20,[MY('Mẩy!',12,'n'),T('NM','Dạ có…','N39L',2.49,3.34,'k',.45),MY('Tủa!',13,'n',.50),T('TU','DẠ CÓ!','N39P',10.57,11.04,'h',.35),MY('LỀNH!',14,'n',.55),T('LE','Dạ…','N39L',3.99,4.55,'k',.50),T('LE','oáp… có.','N39L',4.96,6.60,'k',.10)]), # 40
 (3.40,3.20,[K(36,'Mười chín đứa…','k'),K(37,'chạy băng qua MÂY!','n',.35)]),                              # 41
 (3.00,1.90,[PA('Ê!',3,'n'),PA('Còn chỗ MÀY kìa!',4,'n',.15)]),                                             # 42
 (3.40,2.40,[SI('Thưa cô…',21,'nhe'),SI('lớp hai mươi.',22,'k',.45),SI('Vắng… KHÔNG!',23,'n',.50)]),      # 43
 (2.60,3.00,[K(38,'Bảy đứa ở LẠI, trường khỏi đóng.','nhe'),K(39,'Mấy đứa khác lại đi…','nhe',.90),K(40,'Đường về xa mấy cũng về được,','nhe',1.10),K(41,'miễn còn người kêu TÊN mình.','nhe',.50)]), # 44
 (3.40,.70,[TF('Ủa…',7,'k'),TF('sao vịt MƯỜI mà con BỐN?!',8,'n',.25),MY('TÈO!',15,'n',2.60)]),            # 45
]
assert len(C)==45
GIU={17,18,19,20,21,22,23,24,25,26,32,33,35,36,37,38,39,41,43,44}   # cảnh cần thở
def co(l): return [[*r[:6],(round(r[6]*.66,2) if not isinstance(r[6],str) else r[6]),*r[7:]] for r in l]
C=[(round(a*.66,2),round(b*.54,2),co(l)) if i+1 in GIU else (round(a*.64,2) if a>1 else a,round(max(.45,b*.46),2),co(l)) for i,(a,b,l) in enumerate(C)]
L=[dict(truoc=a,sau=b,loi=l,**({'dur':a} if not l else {})) for a,b,l in C]
json.dump(L,open('scenes/lop-hoc-mot-hoc-tro.loi.json','w'),ensure_ascii=False)
