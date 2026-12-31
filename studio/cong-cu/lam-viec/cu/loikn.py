import json
A=json.load(open('out/mau-nhan/nhan1.moc.json')); B=json.load(open('out/mau-nhan/nhan2.moc.json'))
def q(f,i,s,g='k',ng=0): L=(A if f==1 else B)[i-1]; return ['K',s,f'KN{f}',L[1],L[2],g,ng]
C=[
 (.45,.40,[q(1,1,'Ở Xóm Lá, nuôi con gì cũng lạ.')]),
 (.25,.75,[q(1,2,'Bà Tư nuôi gà.'),q(1,3,'Gà đẻ một trứng,','k',.18),q(1,4,'bà khoe… ba ngày!','n',.30)]),
 (.22,.85,[q(1,5,'Ông Sáu nuôi vịt.'),q(1,6,'Vịt không đẻ,','k',.18),q(1,7,'ông… đẻ thơ!','n',.42)]),
 (.25,.25,[q(1,8,'Còn thằng Tèo, nuôi con mèo.')]),
 (.12,.80,[q(1,9,'Mèo mở miệng, nói đúng một chữ:'),q(1,10,'*đẹp!','n',.50)]),
 (.25,.30,[q(1,11,'Tèo khoái quá, khen lại:'),q(1,12,'mày cũng đẹp!','n',.14)]),
 (.42,.75,[q(1,13,'Cái đuôi dài ra cái rột!','n')]),
 (.25,.25,[q(1,14,'Bà Tư hỏi:'),q(1,15,'ai biểu khen?','n',.12)]),
 (.18,1.0,[q(1,16,'Tèo nói tỉnh bơ:'),q(1,17,'tại nó khen con trước.','k',.45)]),
 (.22,.30,[q(2,1,'Ông Sáu nghe vậy,'),q(2,2,'chạy ra khen con vịt:','k',.10),q(2,3,'mày cũng đẹp!','n',.20)]),
 (.35,.75,[q(2,4,'Con vịt ngó ông.'),q(2,5,'Ngó hoài.','nhe',.65)]),
 (.45,1.05,[q(2,6,'Cái mỏ dài ra cái vèo!','n')]),
 (.25,.35,[q(2,7,'Bà Tư mắc cười quá,'),q(2,8,'khen luôn ông Sáu:','k',.10),q(2,9,'ông cũng đẹp!','n',.20)]),
 (.55,.85,[q(2,10,'Cả xóm nín thinh.','nhe')]),
 (.35,.95,[q(2,11,'Chòm râu ông Sáu,'),q(2,12,'dài tới đầu ngõ!','n',.22)]),
 (.25,.25,[q(2,13,'Bà Tư hỏi:'),q(2,14,'ai biểu ông dài?','n',.12)]),
 (.18,1.1,[q(2,15,'Ông nói tỉnh bơ:'),q(2,16,'tại bà khen tui trước.','k',.45)]),
 (.95,1.15,[['MU','*Đẹp…','N26B',21.63,21.88,'n',0,1.7,0]]),
]
json.dump([dict(truoc=a,sau=b,loi=l) for a,b,l in C],open('scenes/khen-nhau.loi.json','w'),ensure_ascii=False)
