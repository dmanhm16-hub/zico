import json,sys
A=json.load(open('out/giong/KD36.moc.json'))
# giọng ông Vít, cô Nhi: python3 loi36.py [ov] [nh]   (1 hoặc 2)
OK,NK=[(sys.argv[i] if len(sys.argv)>i else "12"[i-1]) for i in(1,2)]
def seg(i): q=[r for r in A if r[0]==i] if not isinstance(A[0][0],str) else [A[i-1]]; return q[0]
def K(i,s,g='k',ng=0): r=A[i-1]; return ['K',s,'KD36',r[1],r[2],g,ng]
def T(v,s,f,a,b,g='k',ng=0,*o): return [v,s,f,a,b,g,ng,*o]
T1=[(.12,.61),(.87,1.57),(2.76,2.97),(3.23,4.56),(5.82,6.38),(6.65,7.53),(8.8,9.14),(9.36,10.05),(11.33,12.17),(13.33,14.57)]
T2=[(.11,.43),(.67,1.4),(2.76,3.63),(3.87,4.78),(5.97,7.54),(8.71,9.66),(9.92,10.86),(12.05,12.38),(12.7,13.93),(15.09,15.67)]
TE=lambda s,i,g='k',ng=0:T('T',s,'N36T',*T1[i],g,ng)
TF=lambda s,i,g='k',ng=0:T('T',s,'N36T2',*T2[i],g,ng)
H=[(.06,.79),(1.85,2.19),(2.37,3.22),(4.29,5.1),(5.33,6.2),(7.4,7.86)]
AH=lambda s,i,g='k',ng=0:T('AH',s,'N36H',*H[i],g,ng)
B_=[(.11,1.0),(1.31,2.23),(3.41,3.97)]
B=lambda s,i,g='k',ng=0:T('B',s,'N36B',*B_[i],g,ng)
D=[(.12,.79),(1.87,2.43),(2.67,3.55),(4.66,5.2),(5.56,6.11),(6.34,7.21)]
BN=lambda s,i,g='k',ng=0,f='N36Dm':T('BN',s,f,*D[i],g,ng)
# 0 Đưa đây 1 một phút 2 Để mai 3 Chuột 4 Tiệm này 5 Coi tiệm 6 Đừng đụng 7 Nó 8 xong rồi hả 9 Tại hồi xưa ông chậm quá 10 sửa xong lâu rồi 11 hết ai để chơi 12 Tiếng trống 13 của con Nhi 14 Ba 15 hổng để mai nữa 16 Bữa nay 17 hư cái gì 18 Để mai nghen con
V1=[(0,.39),(.98,2.22),(2.96,3.5),(4.43,4.75),(5.5,6.85),(7.5,8.34),(9.05,9.93),(10.87,10.99),(11.81,12.63),(13.6,15.84),(16.62,17.86),(18.17,19.77),(21.28,22.04),(22.7,23.42),(24.59,24.78),(25.5,26.45),(27.1,27.84),(28.87,30.08),(30.88,31.68)]
V2=[(.01,.44),(.94,2.23),(3.05,3.58),(4.29,4.52),(5.29,6.58),(7.28,8.29),(8.68,9.7),(10.59,11.43),(11.8,12.57),(13.45,15.65),(16.71,18.22),(18.69,20.42),(21.46,22.15),(22.16,22.88),(23.86,24.25),(24.4,25.51),(26.23,26.66),(27.49,28.12),(28.57,29.45)]
OV=lambda s,i,g='k',ng=0,v='OV',*o:T(v if OK=='1' else v+'2',s,'N36V'+OK,*(V1 if OK=='1' else V2)[i],g,ng,*o)
# 0 Nó lại 1 hư nữa rồi 2 Ờ 3 vậy là cô 4 khỏi quay lại 5 Con ba mươi 6 Con làm con thỏ 7 Dạ 8 hổng hư
W1=[(0,.75),(1.3,2.41),(3.54,3.81),(4.29,5.11),(5.29,6.22),(7.19,8.79),(9.83,11.39),(12.17,12.52),(13.1,14.12)]
W2=[(.66,1.33),(1.5,2.49),(3.57,4.0),(4.68,5.5),(5.52,6.7),(8.0,9.22),(9.89,10.9),(11.95,12.32),(12.56,13.34)]
NH=lambda s,i,g='k',ng=0:T('NH' if NK=='1' else 'NH2',s,'N36Nh'+NK,*(W1 if NK=='1' else W2)[i],g,ng)
Q=lambda s='*QUẠC!',g='n',ng=0,c=0: ['F',s,'N26T',24.92,25.19,g,ng,1.3,c]
C=[
 (.45,.55,[K(1,'Ông thợ này…','k'),K(2,'món gì cũng xong trong MỘT phút!','n',.14)]),                     # 1
 (.45,.55,[K(3,'Riêng cô khách này…','nhe'),K(4,'đêm nào cũng ĐỂ MAI!','n',.22)]),                         # 2
 (1.35,1.55,[BN('Ba ơi…',0,'k'),K(5,'Dưới gầm bàn…','nhe',.55),K(6,'AI vừa kêu?','k',.26)]),               # 3
 (2.10,.75,[TE('Anh Hai…',0),TE('chơi với EM đi!',1,'n',.14),AH('Để MAI nghen.',0,'k',.40)]),               # 4
 (1.20,.95,[K(7,'Con vịt hun mạnh QUÁ…','k'),K(8,'nên nó hư.','nhe',.45)]),                                # 5
 (1.60,.95,[OV('Đưa đây…',0),OV('một phút là CHẠY!',1,'n',.22)]),                                          # 6
 (1.55,1.15,[Q()]),                                                                                          # 7
 (1.60,.80,[NH('Nó lại…',0,'nhe'),NH('hư NỮA rồi.',1,'nhe',.16),OV('Để MAI.',2,'k',.50)]),                  # 8
 (2.30,.80,[K(9,'Hai người này…','nhe'),K(10,'lạ GHÊ.','k',.34)]),                                          # 9
 (1.50,.80,[TE('Ủa…',2,'nhe'),TE('con ốc này có người VẶN ra!',3,'n',.20)]),                                # 10
 (.95,1.15,[BN('Ba ơi…',0,'k'),OV('Chuột!',3,'n',.55),OV('Tiệm này nhiều CHUỘT lắm!',4,'k',.24)]),         # 11
 (1.10,.95,[OV('Coi tiệm giùm ông.',5),OV('Đừng ĐỤNG gì nghen!',6,'n',.24)]),                              # 12
 (2.50,.75,[TE('Có MỘT con ốc…',4,'nhe'),TE('mà để mai hoài!',5,'k',.20)]),                                 # 13
 (1.90,1.10,[TE('Xong!',6,'n'),TE('Hổng tới nửa PHÚT!',7,'n',.18)]),                                        # 14
 (.95,.85,[TE('Xong RỒI nè cô!',8,'n')]),                                                                    # 15
 (2.70,1.30,[NH('Ờ…',2,'nhe'),NH('vậy là cô…',3,'nhe',.34),NH('KHỎI quay lại ha.',4,'nhe',.26)]),           # 16
 (2.10,1.60,[OV('Nó…',7,'nhe'),OV('xong rồi HẢ?',8,'nhe',.45)]),                                            # 17
 (1.90,1.40,[K(11,'Sửa xong MỘT món…','nhe'),K(12,'mà HAI người buồn.','nhe',.40)]),                       # 18
 (1.00,1.70,[K(13,'Một đêm… hai đêm…','nhe'),K(14,'cô hổng TỚI nữa.','nhe',.90)]),                         # 19
 (1.20,1.50,[TE('Tại con sửa NHANH quá hả ông?',9,'nhe'),OV('Tại hồi xưa… ông CHẬM quá.',9,'nhe',.60)]),    # 20
 (1.35,3.40,[BN('Ba ơi…',0,'nhe')]),                                                                         # 21
 (1.70,1.20,[BN('Ba ơi…',1,'k',0,'N36D'),BN('sửa cho CON nữa!',2,'n',.16,'N36D'),OV('Để MAI nghen con.',18,'k',.45,'OT')]), # 22
 (1.00,2.40,[K(15,'Để mai…','nhe'),K(16,'để mai…','nhe',.70),K(17,'tới bữa nó LỚN mất tiêu.','nhe',.80)]),  # 23
 (1.50,1.50,[TF('Ủa…',0,'nhe'),TF('nó đâu có HƯ.',1,'k',.20),OV('Ông sửa xong lâu rồi.',10,'nhe',.50),OV('Mà hết ai để CHƠI.',11,'nhe',.34)]), # 24
 (1.50,1.00,[TF('Cô khách đó…',2,'nhe'),TF('là CON ông hả?!',3,'n',.26)]),                                 # 25
 (1.00,1.30,[K(18,'Cô vặn ốc ra…','nhe'),K(19,'để có CỚ tới.','k',.26),K(20,'Ông hẹn để mai…','nhe',.50),K(21,'để mai cô còn GHÉ.','k',.26)]), # 26
 (.75,1.05,[TF('Con làm con thỏ HƯ lại cho ông!',4,'n')]),                                                  # 27
 (2.50,1.20,[OV('Tiếng trống…',12,'nhe'),OV('của con NHI.',13,'nhe',.34)]),                                 # 28
 (.90,2.10,[TF('Ông hổng dám đi…',5,'k'),TF('thì để tụi nó ĐI trước!',6,'n',.18)]),                         # 29
 (2.60,2.40,[K(22,'Cả tiệm đồ chơi…','k'),K(23,'đi tìm MỘT người!','n',.26)]),                              # 30
 (2.20,.85,[AH('Ủa…',1,'nhe'),AH('cái GÌ vậy Tèo?',2,'n',.16)]),                                           # 31
 (1.80,1.45,[Q()]),                                                                                          # 32
 (1.90,1.50,[B('Ba đêm rồi…',0,'nhe'),B('sao con hổng VÔ?',1,'k',.26)]),                                   # 33
 (5.80,0,[]),                                                                                                 # 34
 (2.20,2.00,[BN('Ba ơi!',3,'k'),BN('Sửa xong…',4,'k',.30),BN('ba CHƠI với con nghen!',5,'k',.24)]),          # 35
 (2.20,2.10,[OV('Ba…',14,'nhe'),OV('hổng để mai NỮA.',15,'nhe',.55)]),                                      # 36
 (1.50,1.80,[NH('Con ba mươi tuổi RỒI ba.',5,'nhe')]),                                                       # 37
 (2.60,2.00,[NH('Con làm con THỎ nghen?',6,'k')]),                                                            # 38
 (1.70,1.70,[K(24,'Chơi bù…','k'),K(25,'hai mươi bốn NĂM!','n',.24)]),                                      # 39
 (1.50,1.05,[TF('Để MAI!',9,'n'),B('Để MAI!',2,'k','cung'),AH('Để MAI!',5,'k','cung')]),                                  # 40
 (1.90,1.40,[AH('Tèo…',3,'nhe'),AH('giờ mình chơi CÁI gì?',4,'k',.30)]),                                    # 41
 (1.70,2.80,[K(26,'Đồ chơi…','nhe'),K(27,'để mai sửa cũng ĐƯỢC.','nhe',.30),K(28,'Con nít…','nhe',.70),K(29,'hổng CHỜ tới mai.','nhe',.36)]), # 42
 (1.40,1.30,[OV('Bữa nay…',16,'k'),OV('hư cái GÌ?',17,'k',.20),NH('Dạ…',7,'nhe',.45),NH('hổng hư gì HẾT.',8,'k',.24)]), # 43
 (1.10,1.60,[K(30,'Từ bữa đó…','nhe'),K(31,'tiệm đóng cửa SỚM.','k',.26)]),                                  # 44
 (1.75,.95,[TF('Ủa…',7,'nhe'),TF('sao vịt con cũng ĐỂ MAI?',8,'n',.20)]),                                   # 45
]
assert len(C)==45
GIU={17,23,34,35,37,42}   # cảnh cần thở
def co(l): return [[*r[:6],(round(r[6]*.84,2) if not isinstance(r[6],str) else r[6]),*(r[7:] if len(r)>7 else ([1.07] if r[0][:2] in('OV','OT') else [1.04] if r[0][:2]=='NH' else []))] for r in l]
C=[(a,round(b*.86,2),co(l)) if i+1 in GIU else (round(a*.84,2) if a>1 else a,round(b*.64,2),co(l)) for i,(a,b,l) in enumerate(C)]
L=[dict(truoc=a,sau=b,loi=l,**({'dur':a} if not l else {})) for a,b,l in C]
if NK=='2':   # giữ nguyên độ dài cảnh như kiểu 1: chỉ phải xuất lại 5 cảnh cô Nhi nói
    for c,d in {8:5.0333,16:5.8667,37:4.7667,38:5.1333,43:6.4667}.items(): L[c-1]['dur']=d
    L[15]['truoc']=round(L[15]['truoc']-.15,2); L[15]['loi'][1][6]=.20; L[15]['loi'][2][6]=.16; L[36]['truoc']+=.15; L[37]['truoc']+=.25
json.dump(L,open('scenes/tiem-sua-do-choi.loi.json','w'),ensure_ascii=False)
