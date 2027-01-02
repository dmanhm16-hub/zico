import json,sys
A=json.load(open('out/giong/KD37.moc.json'))
# giọng ông Đợi, bà Sen: python3 loi37.py [od] [bs]   (1 hoặc 2)
OK,BK=[(sys.argv[i] if len(sys.argv)>i else '2') for i in(1,2)]   # chủ kênh chốt 2/1/2027: cả hai kiểu 2
def K(i,s,g='k',ng=0): r=A[i-1]; return ['K',s,'KD37',r[1],r[2],g,ng]
def T(v,s,f,a,b,g='k',ng=0,*o): return [v,s,f,a,b,g,ng,*o]
# 0 Ủa 1 vịt con đâu 2 Trắng 3 Mập 4 Hay quạu 5 Ông này tìm dở ẹc 6 Để con 7 Cao 8 Tóc đen 9 Huýt sáo 10 Huýt sáo… 11 chớ ai kêu thổi còi 12 Anh Hai 13 Ổng đi theo bà kìa 14 Ông là chồng bà hả
T1=[(.12,.41),(.7,1.38),(2.51,2.77),(3.18,3.4),(3.81,4.44),(5.51,6.42),(6.65,7.17),(8.29,8.59),(8.78,9.25),(9.4,9.89),(11.04,11.54),(11.87,12.91),(13.96,14.43),(14.6,15.53),(16.7,17.58)]
# 0 Quên đường dìa 1 quên… 2 mặt tui 3 Sao ông hổng nói 4 Vậy mình làm cho ông 5 trẻ lại 6 Tóc đen 7 xong 8 Áo trắng 9 xong 10 Ông kêu bà đi 11 Ủa 12 bà nhớ 13 hay bà quên vậy
T2=[(.14,.95),(1.43,1.96),(2.13,2.7),(3.96,5.13),(6.36,7.65),(7.84,8.4),(9.55,10.01),(10.34,10.62),(10.93,11.38),(11.59,11.91),(12.96,13.67),(14.74,15.16),(15.59,16.42),(16.62,17.43)]
TE=lambda s,i,g='k',ng=0:T('T',s,'N37T',*T1[i],g,ng)
TF=lambda s,i,g='k',ng=0:T('T',s,'N37T2',*T2[i],g,ng)
# 0 Muốn nhận lại 1 phải tả cho đúng 2 Bữa nay chưa thấy 3 Mai bà ghé nghen 4 Bà quên cái gì 5 ông lượm cái đó 6 Bà dìa đường này hả 7 Tui cũng dìa 8 Bà quên mặt ông 9 hai năm rồi 10 Bà cần chỗ để tìm 11 thì ông làm cái chỗ đó 12 Nói rồi 13 Mỗi lần nói 14 bà sợ 15 Bà Sen 16 Bà Sen đâu rồi 17 Bà 18 tả coi 19 Dạ 20 để tui coi sổ
D1=[(.01,1.15),(1.2,2.47),(3.17,4.45),(5.16,6.29),(7.15,8.19),(8.71,9.83),(10.69,11.86),(12.45,13.46),(14.41,15.48),(15.69,16.89),(17.84,19.32),(19.86,21.69),(22.91,23.61),(24.06,24.98),(25.54,26.27),(27.5,28.03),(28.39,29.45),(30.23,30.48),(30.97,31.5),(32.35,32.68),(33.04,33.99)]
D2=[(.01,1.15),(1.2,2.42),(2.97,4.26),(5.0,6.28),(7.16,8.29),(8.45,9.48),(10.33,11.37),(12.01,12.95),(13.8,15.02),(15.24,16.23),(16.99,18.5),(19.16,20.7),(21.63,22.17),(22.46,23.46),(23.7,24.38),(25.49,25.99),(26.58,27.39),(28.04,28.6),(28.97,29.53),(30.23,30.8),(30.88,31.82)]
OD=lambda s,i,g='k',ng=0,*o:T('OD' if OK=='1' else 'OD2',s,'N37D'+OK,*(D1 if OK=='1' else D2)[i],g,ng,*o)
# 0 Có ai lượm 1 Chú ơi 2 có ai lượm 3 Cao nè 4 Tóc đen thui 5 Hay huýt sáo 6 Chú này 7 bằng cháu tui 8 Ông này mỏng quá 9 Ông ơi 10 đầu ông đang chảy kìa 11 Ông ơi(lạc) 12 Tui… tới nhận đồ 13 Tóc bạc 14 Ốm nhom 15 Ngày nào cũng rót trà 16 Ổng ngồi đây nè 17 Ông này 18 mỏng quá
S1=[(0,2.41),(2.95,3.66),(4.15,6.07),(6.71,7.49),(7.89,8.88),(9.48,10.47),(11.47,12.14),(12.3,13.29),(14.19,15.52),(16.44,17.18),(17.63,19.1),(19.94,20.5),(21.16,22.63),(23.26,23.78),(24.24,24.92),(25.38,27.22),(27.78,28.83),(14.19,14.71),(14.71,15.52)]
S2=[(.18,2.2),(2.69,3.17),(3.61,5.37),(6.12,6.73),(7.19,7.99),(8.5,9.26),(10.1,10.72),(11.13,12.11),(12.78,14.26),(15.41,15.95),(16.29,17.66),(18.26,18.79),(19.27,20.71),(21.55,22.03),(22.61,23.22),(23.92,25.73),(26.73,27.83),(12.78,13.36),(13.53,14.26)]
BS=lambda s,i,g='k',ng=0:T('BS' if BK=='1' else 'BS2',s,'N37S'+BK,*(S1 if BK=='1' else S2)[i],g,ng)
Q=lambda s='*QUẠC!',g='n',ng=0,c=0: ['F',s,'N26T',24.92,25.19,g,ng,1.3,c]
C=[
 (.55,.40,[K(1,'Ngày nào bà này…'),K(2,'cũng ra quầy ĐỒ THẤT LẠC.','n',.10)]),                       # 1
 (.40,.55,[BS('Có ai LƯỢM được chồng tui hông?!',0,'n')]),                                                # 2
 (.75,1.35,[K(3,'Mà cả quyển sổ…','nhe'),K(4,'ghi tên có MỘT người!','n',.22)]),                         # 3
 (1.60,.85,[K(5,'Hè này anh Hai làm ở ga.'),K(6,'Tèo đi theo…','k',.22),K(7,'PHÁ!','n',.18)]),          # 4
 (1.90,.80,[TE('Ủa…',0),TE('vịt con ĐÂU?!',1,'n',.20)]),                                                 # 5
 (2.60,1.20,[K(8,'Nó bị người ta LƯỢM mất tiêu!','n')]),                                                  # 6
 (.90,.70,[OD('Muốn nhận lại…',0),OD('phải TẢ cho đúng.',1,'k',.10),TE('Trắng.',2,'k',.45),TE('Mập.',3,'k',.16),TE('Hay QUẠU!',4,'n',.16),Q(ng=.14)]), # 7
 (1.90,.95,[BS('Chú ơi…',1,'nhe'),BS('có ai lượm được CHỒNG tui hông?',2,'k',.24)]),                      # 8
 (1.60,2.30,[BS('Cao nè.',3,'nhe'),BS('Tóc ĐEN thui.',4,'nhe',.55),BS('Hay huýt sáo.',5,'nhe',.55)]),     # 9
 (1.70,1.40,[OD('Bữa nay chưa thấy.',2,'nhe'),OD('MAI bà ghé nghen.',3,'nhe',.35)]),                      # 10
 (1.50,.75,[TE('Ông này tìm DỞ ẹc!',5,'n'),TE('Để CON!',6,'n',.20)]),                                     # 11
 (1.50,.95,[TE('Cao!',7,'n'),TE('Tóc đen!',8,'n',.22),TE('Huýt SÁO!',9,'n',.22)]),                        # 12
 (2.20,.85,[BS('Chú này…',6),BS('bằng CHÁU tui!',7,'k',.24)]),                                            # 13
 (2.30,.85,[TE('Huýt sáo…',10),TE('chớ ai kêu thổi CÒI!',11,'n',.20)]),                                   # 14
 (2.60,1.20,[BS('Ông này…',17,'nhe'),BS('MỎNG quá.',18,'k',.28)]),                                        # 15
 (1.20,.95,[K(9,'Ba ngày…'),K(10,'hai mươi ba ông.','k',.20),K(11,'Hổng ông nào TRÚNG!','n',.24)]),     # 16
 (2.60,1.60,[OD('Bà quên cái gì…',4,'nhe'),OD('ông LƯỢM cái đó.',5,'nhe',.34)]),                          # 17
 (2.90,.70,[TE('Anh Hai!',12,'n'),TE('Ổng đi THEO bà kìa!',13,'n',.14)]),                                 # 18
 (1.90,1.20,[OD('Bà dìa đường này hả?',6,'nhe'),OD('Tui cũng DÌA.',7,'nhe',.40)]),                        # 19
 (2.60,1.30,[K(12,'Ủa…'),K(13,'sao vô CHUNG một nhà?','n',.24)]),                                         # 20
 (3.40,2.10,[K(14,'Người bà đi tìm…','nhe'),K(15,'đang rót TRÀ cho bà.','nhe',.55)]),                    # 21
 (1.90,1.70,[TE('Ông là CHỒNG bà hả?',14,'nhe'),OD('Bà quên mặt ông…',8,'nhe',.80),OD('hai năm RỒI.',9,'nhe',.35)]), # 22
 (3.00,2.50,[K(16,'Bà đi kiếm ông khắp NƠI…','nhe'),K(17,'mà ông đi ngay phía SAU.','nhe',.90)]),        # 23
 (2.20,1.90,[OD('Bà cần chỗ để tìm…',10,'nhe'),OD('thì ông làm cái CHỖ đó.',11,'nhe',.45)]),              # 24
 (2.80,1.90,[TF('Quên đường dìa…',0,'nhe'),TF('quên…',1,'nhe',.55),TF('MẶT tui.',2,'nhe',.45)]),          # 25
 (1.80,2.10,[K(18,'Bà rớt cái GÌ…','nhe'),K(19,'ông giữ giùm cái nấy.','nhe',.50)]),                     # 26
 (1.90,1.90,[TF('Sao ông hổng NÓI cho bà biết?',3,'nhe'),OD('Nói rồi.',12,'nhe',.80),OD('Mỗi lần nói…',13,'nhe',.45),OD('bà SỢ.',14,'nhe',.40)]), # 27
 (1.30,.90,[TF('Vậy mình làm cho ông…',4,'k'),TF('TRẺ lại!',5,'n',.16)]),                                 # 28
 (1.50,.90,[TF('Tóc đen…',6),TF('XONG!',7,'n',.12),TF('Áo trắng…',8,'k',.45),TF('XONG!',9,'n',.12)]),    # 29
 (2.20,1.90,[K(20,'Trẻ lại…'),K(21,'BỐN chục tuổi!','n',.20)]),                                          # 30
 (2.90,1.20,[BS('Ông ơi…',9,'nhe'),BS('đầu ông đang CHẢY kìa.',10,'k',.35)]),                             # 31
 (4.40,2.20,[K(22,'Bà cười…','nhe'),K(23,'mà vẫn chưa NHỚ.','nhe',.70)]),                                # 32
 (3.90,.80,[OD('Bà Sen…',15,'k'),OD('bà Sen ĐÂU rồi?!',16,'n',.30)]),                                     # 33
 (4.10,1.90,[BS('Ông ơi…',11,'nhe')]),                                                                     # 34
 (1.90,2.40,[TF('Ông KÊU bà đi!',10,'n')]),                                                                # 35
 (8.10,1.80,[K(24,'Cả nhà ga…','nhe'),K(25,'đứng LẠI.','nhe',.50)]),                                     # 36
 (7.40,0,[]),                                                                                              # 37
 (3.60,1.50,[BS('Tui… tới NHẬN đồ.',12,'nhe')]),                                                          # 38
 (2.10,1.70,[OD('Bà…',17,'nhe'),OD('TẢ coi.',18,'nhe',.70)]),                                             # 39
 (3.10,1.80,[BS('Tóc bạc.',13,'nhe'),BS('Ốm nhom.',14,'nhe',.80),BS('Ngày nào cũng rót TRÀ cho tui.',15,'nhe',.80)]), # 40
 (2.50,2.90,[BS('Ổng ngồi đây NÈ.',16,'nhe')]),                                                           # 41
 (2.20,2.10,[K(26,'Trang đầu tiên…','nhe'),K(27,'có chữ TÌM THẤY.','k',.45)]),                          # 42
 (1.90,2.90,[K(28,'Có thứ rớt rồi…','nhe'),K(29,'tìm hổng RA.','nhe',.35),K(30,'May mà…','nhe',.75),K(31,'còn người giữ GIÙM.','nhe',.40)]), # 43
 (1.40,1.00,[BS('Có ai LƯỢM được chồng tui hông?',0,'n'),OD('Dạ…',19,'nhe',.90),OD('để tui COI sổ.',20,'k',.25)]), # 44
 (3.00,1.00,[TF('Ủa…',11,'nhe'),TF('bà nhớ…',12,'k',.30),TF('hay bà QUÊN vậy?',13,'n',.28)]),             # 45
]
assert len(C)==45
GIU={9,17,21,22,23,24,25,26,27,32,34,35,36,37,38,39,40,41,42,43}   # cảnh cần thở
def co(l): return [[*r[:6],(round(r[6]*.72,2) if not isinstance(r[6],str) else r[6]),*r[7:]] for r in l]
C=[(round(a*.76,2),round(b*.62,2),co(l)) if i+1 in GIU else (round(a*.76,2) if a>1 else a,round(b*.66,2),co(l)) for i,(a,b,l) in enumerate(C)]
L=[dict(truoc=a,sau=b,loi=l,**({'dur':a} if not l else {})) for a,b,l in C]
json.dump(L,open('scenes/quay-do-that-lac.loi.json','w'),ensure_ascii=False)
