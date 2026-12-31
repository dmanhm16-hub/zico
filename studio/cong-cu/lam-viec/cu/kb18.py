import re
P=[]  # (phần) hoặc (hình, máy, tiếng, [(vai, lời)], giây im thêm)
def p(t,m): P.append(('#',t,m))
def c(hinh,may,tieng,loi=(),im=.6): P.append((hinh,may,tieng,loi,im))
K,T,S,B,I,V,D='Người kể','Tèo','Ông Sáu','Bà Tư','Bi','Con vịt','Ông Xóm Dưới'
p('A. Mồi: thứ không ai được đụng vô','Ba giây đầu: đáy sông xanh thẫm, đúng một vệt nắng rọi xuống. Từ lúc nút bật: sáng bừng, nước xanh ngọc')
c('Nước xanh thẫm. Một sợi xích cũ đung đưa trong vệt nắng, đầu kia chìm vô bóng tối. Không thấy người.','Trượt chậm theo sợi xích đi XUỐNG, càng xuống càng tối','Ù nước. Một tiếng "keng" vọng dài',[(K,'(thầm) Thứ này…')],.55)
c('Bàn tay nhỏ gạt lớp rêu trên một vật tròn khổng lồ. Chữ hiện ra từng chữ: ĐỪNG RÚ… phần còn lại vẫn bị rêu che.','Cực cận bàn tay và chữ, tay gạt tới đâu nắng rọi tới đó','Rêu sột soạt, nhịp tim',[(K,'(thầm) không ai được đụng vô.')],-.55)
c('Cả trăm con cá đang bơi bỗng ĐỨNG LẠI, cùng quay đầu nhìn thẳng vô người xem. Từ BÊN DƯỚI vật tròn: Cốc. Cốc. Cốc. Cả đàn cá bỏ chạy.','Đứng yên hoàn toàn, chỉ có trăm con mắt xoay lại','Im phắc, rồi ba tiếng gõ từ dưới lên',(),1.2)
c('Bật ra: Tèo đeo kính lặn, mắt sáng rỡ. Nó phồng má, đạp chân lên tảng đá, níu sợi xích kéo hết sức. Vịt con đeo kính lặn ngậm phụ một đầu.','Giật lùi từ mắt Tèo ra toàn thân, xích căng ngang khung hình','Xích nghiến, nhạc tinh nghịch bật lên',[(T,'Kho báu!')],1.1)
c('BỤP! Một cái nút cao su đỏ to bằng cái bánh xe bật khỏi đáy sông. Bọt khí, tóc Tèo, đuôi vịt đều bị hút ngược về cái lỗ đen.','Giật lùi một nhịp rồi đứng khựng, khung hình nghiêng dần về phía cái lỗ','Tiếng nút bật thật sâu, nhạc tắt nửa giây',[(K,'ai dè…')],.9)
c('Từ trên trời nhìn xuống: cả khúc sông xoay thành một xoáy nước khổng lồ, chiếc đò của ông Sáu quay vòng vòng ở mép xoáy. Hiện tên phim.','Thẳng từ trên xuống, xoay ngược chiều xoáy, rơi nhanh về phía chiếc đò','Nước gầm, trống dồn',[(K,'rút nhầm cái nút… của cả dòng sông!')],.7)
c('Trên đò: ông Sáu ôm mái chèo, râu bay ngang, hai bờ quay tít phía sau.','Máy gắn vào mũi đò, người đứng yên còn cả thế giới quay','Gió, gỗ kêu cọt kẹt',[(S,'Ớ ớ ớ! Đò tui!')],.4)
c('Sát mép bờ: mực nước tụt ào ào, lộ ra rễ dừa, vách bùn, bậc đá. Giọt cuối bị hút vô lỗ: RỘT!','Máy đặt ngang mặt nước rồi tụt xuống theo mực nước','Tiếng hút cạn y như bồn rửa chén',[(K,'Rột một cái…')],1.0)
c('Toàn cảnh lòng sông trống trơn, bùn loáng nước. Đò nằm nghiêng. Vài con cá giãy đành đạch. Im phăng phắc.','Rộng, đứng yên hẳn; chỉ có một giọt nước rơi','Im gần một giây, một tiếng "tỏng"',[(K,'cạn queo.')],1.3)
c('Tèo đứng giữa lòng sông ôm cái nút to gần bằng người. Từ từ ngó lên: cả xóm đứng kín hai bờ nhìn xuống.','Từ sau lưng Tèo, máy ngẩng dần lên hai bờ đầy người','Dế gáy một tiếng',[(S,'Ai… uống hết sông tui?')],.6)
c('Tèo giấu cái nút ra sau lưng, nút lòi ra hai bên. Vịt con giơ cánh chỉ thẳng vô Tèo.','Ngang tầm mắt, chen dần vô mặt Tèo đổ mồ hôi','Xích leng keng tố cáo',[(T,'Dạ… đâu có biết.'),(V,'Quạc!')],.7)
p('B. Luật chơi và hạn giờ','Trưa nắng, bùn loáng')
c('Cực cận: một con cá bống tí hon màu cam, trong vũng nước bằng bàn tay, miệng ngáp ngáp. Nó ngó thẳng vô người xem.','Sát mặt bùn, nét rất mỏng, vũng nước soi mây','Tiếng ngáp lách tách',[(K,'Sông cạn… cá hết chỗ thở.')],.4)
c('Bà Tư xắn tay áo, chỉ tay ra lệnh. Cả xóm tuột xuống bờ bùn như cầu trượt.','Lia vút từ mặt bà Tư qua đám đông đang tuột xuống','Trống vui bật lên',[(B,'Cứu cá! Có gì đựng nấy!')],.4)
c('Cá được hứng vô nồi, vô nón lá lật ngửa, vô chiếc ủng. Bi đội nguyên cái thau, trong thau có cá nhảy.','Nhìn thẳng từ trên xuống, ba cú nhảy hình theo nhịp trống','Tủm, tủm, tủm',[(K,'Nồi, nón, ủng… đầy cá!')],.5)
c('Ông Sáu châm trà. Vòi ấm phun ra… cái đuôi cá đang quẫy. Ông nhìn ấm, ấm nhìn ông.','Cận cái ấm, kéo nét lên mặt ông Sáu tỉnh bơ','Lò xo hụt',[(S,'Trà bữa nay… biết quẫy.')],.9)
c('Bi vẽ lên bùn: cái lỗ, cái nút, ông mặt trời. Trên hình hiện thanh mặt trời tụt dần (dùng tới cuối phim).','Chúc từ trên vai Bi xuống hình vẽ, rồi ngẩng lên mặt trời thật','Nét vẽ sột soạt, tích tắc',[(I,'Đậy nút lại… là nước về. Mà phải trước khi trời tối!')],.5)
c('Tèo hăng hái quay ra sau lấy cái nút. Chỉ còn vết tròn in dưới bùn và một vệt kéo dài.','Máy quay theo cú xoay người, dừng khựng ở vết tròn trống không','Nhạc hụt',[(T,'Ủa? Cái nút đâu?')],.5)
c('Vịt con ngồi trên cái nút như ngồi ván trượt, lao vun vút xuống dốc bùn, hai cánh dang, kính lặn bay phần phật.','Bám ngang hông vịt sát mặt bùn, bùn văng vô ống kính','Vút, bùn xẹt',[(V,'Quạc!'),(K,'Con vịt… lấy làm ván trượt!')],.4)
p('C. Rượt đuổi dưới đáy sông','Nắng xiên, bùn vàng óng')
c('Tèo nhào tới trượt bằng bụng, bùn rẽ hai bên như ca-nô.','Lùi trước mặt Tèo sát đất, rung nhẹ','Đàn chạy nhanh',[(T,'Đứng lại!')],1.0)
c('Hai đứa phóng xuyên qua bộ sườn của chiếc ghe chìm mục nát, nắng rọi từng khe.','Máy bay xuyên trong lòng ghe theo sát sau lưng Tèo','Vút vút qua từng thanh gỗ',(),2.4)
c('Dốc bùn hất lên: cái nút, con vịt và Tèo cùng bay. Thời gian chậm lại, giọt bùn treo giữa trời. Tèo với tay… hụt, vịt vẫy chào.','Chậm lại, máy vòng một góc quanh ba đứa','Nhạc nín, tiếng gió dài',[(V,'Quạc?')],1.9)
c('Rớt bẹp xuống. Tèo ngóc đầu lên, mắt mở to. Máy cất cao: cả lòng sông lấp lánh hàng trăm món đồ thất lạc.','Từ mặt Tèo lấm bùn, cần cẩu cất vọt lên cao','Lấp lánh, hợp âm mở rộng',[(K,'Đáy sông… là kho đồ mất của cả xóm!')],.9)
p('D. Kho đồ mất','Chiều vàng, ấm dần')
c('Bà Tư moi từ bùn lên cái nồi, lau một vệt sáng bóng, ôm hôn chùn chụt.','Nồi lao lên sát ống kính, mặt bà Tư phản chiếu méo xẹo trong nồi','Gõ "boong"',[(B,'Cái nồi của tui! Mất mười năm!')],.5)
c('Bi xếp dép thành hàng dài, gãi đầu.','Trượt ngang theo hàng dép, dừng ở mặt Bi','Lách cách',[(I,'Mười bảy chiếc dép… toàn chân trái.')],.7)
c('Bà Tư mở một cái chai, rút ra tờ giấy: bài kiểm tra 2 điểm, tên Tèo. Tèo đứng kế bên đông cứng.','Nét kéo từ tờ giấy sang mặt Tèo phía sau','Đàn trầm từng nốt',[(B,'Tèo… cái gì đây?'),(T,'Dạ… cá nó viết.')],.9)
c('Xa đám đông, ông Sáu đứng một mình. Có gì đó loé sáng dưới chân ông.','Rộng, ông nhỏ xíu giữa lòng sông, máy tiến rất chậm','Tiếng cười xa dần, chỉ còn gió',(),2.6)
c('Bàn tay già gạt bùn: hiện ra một cây kèn harmonica, khắc hình chiếc đò.','Cực cận bàn tay, từng ngón gạt bùn, ánh kim loé lên','Một nốt kèn rất xa',[(S,'Cái kèn… của ba ông.')],1.2)
c('Hồi xưa: cậu bé Sáu ngồi mũi đò thổi kèn, ba cậu chèo phía sau. Đò chòng chành, cây kèn tuột tay.','Như nhìn qua mặt nước lay động, màu ngà ấm','Giai điệu kèn bị đứt ngang',[(K,'Nó rớt xuống đây, hồi ông còn nhỏ như Tèo.')],.8)
c('Từ dưới đáy nhìn lên, theo mắt cây kèn: bóng chiếc đò lướt qua, lướt qua, hết nắng tới mưa, hết ngày tới đêm. Người chèo từ trẻ thành già.','Máy nằm im dưới đáy; chỉ ánh sáng và bóng đò thay đổi','Mái chèo khua đều, chậm',[(K,'Năm mươi năm, ngày nào ông cũng chèo… ngang qua nó.')],1.6)
c('Ông đưa kèn lên miệng thổi: bùn phụt ra, kèn kêu y tiếng vịt. Vịt con giật mình trả lời.','Cận mặt ông, bật sang vịt con','Kèn kêu "quạc" lạc giọng',[(V,'Quạc?')],1.4)
c('Ông lau kèn, thổi lại. Lần này ra điệu nhạc. Cả xóm ngồi trên chiếc đò nghiêng, im lặng nghe. Cá trong nồi cũng ngó lên.','Vòng chậm quanh chiếc đò trong nắng chiều','Điệu kèn chủ đề, không lời',(),4.6)
p('E. Giờ nguy','Hoàng hôn đỏ cam chuyển tím, trời sụp nhanh')
c('Con cá bống cam nằm nghiêng trong nồi, bọt khí thưa dần. Tèo cúi sát xuống.','Từ trong nồi nhìn lên qua mặt nước: mặt Tèo che nắng cuối','Tiếng kèn tắt, tim đập',[(T,'Cá… cá ơi, ráng nghen!')],.6)
c('Vịt con ngó con cá, cụp cánh. Nó đẩy cái nút lại đặt trước chân Tèo.','Thấp ngang tầm vịt, cái nút lăn vô khung hình','Nốt đàn nhỏ',[(V,'Quạc…')],1.0)
c('Cả xóm ấn cái nút vô lỗ. Hơi dưới lỗ phụt lên, nút bật ra, mọi người ngã ngửa. Ba lần, lần sau cao hơn lần trước.','Ba cú cắt cùng một góc, mỗi lần gần hơn','Bụp, bụp, BỤP',[(S,'Một! Hai! Ba!')],1.6)
c('Bi áp tai xuống bùn. Mấy hòn sỏi bắt đầu nhảy.','Sát đất, nét kéo từ hòn sỏi tới mặt Bi','Tiếng rền từ rất xa',[(I,'Suỵt… nghe gì hông?')],.9)
c('Khúc quanh thượng nguồn: một bức tường nước cao bằng ngọn dừa ập tới, cuốn theo bọt trắng và cành cây.','Ống kính dài nén khoảng cách, rung mạnh dần','Gầm, trống dồn hết cỡ',[(K,'Nước về!')],.9)
c('Cả xóm ôm nồi cá chạy ngược lên chiếc đò. Ông Sáu kéo từng người.','Chạy lùi trước đám đông, tường nước lớn dần sau lưng','Chân chạy rầm rập',[(S,'Lên đò! Lẹ lên!')],.6)
c('Tèo ngó đò, ngó cái lỗ còn hở. Hở là nước lại chảy mất hết. Nó giật cái nồi của bà Tư, quay ngược lại.','Đẩy vô mặt Tèo trong khi hậu cảnh giãn ra','Im bặt nửa giây',[(K,'Mà cái lỗ… còn hở.')],.9)
c('Tèo đạp lên mũi đò, nhảy vút lên, cái nút dưới chân, cái nồi trên đầu. Bóng đen in lên tường nước đỏ rực.','Chậm lại, ngược sáng, máy từ dưới đất nhìn lên','Tiếng tim, rồi hét',[(T,'Vô… đi!')],1.6)
c('BỤP! Nút lọt khít xuống lỗ. Cùng lúc tường nước sập xuống. Tối đen.','Nhìn thẳng xuống, rơi theo Tèo','Va cực trầm, rồi im hẳn',(),1.6)
c('Chiếc đò cưỡi trên đầu ngọn sóng, cả xóm ôm nhau, tóc dựng đứng.','Bay song song với mũi đò trên đầu sóng','Nước bung lên',[(B,'Tèo đâu rồi?!')],.6)
c('Sóng êm. Mặt sông tím lặng như gương. Không thấy Tèo. Ông Sáu bỏ mái chèo.','Sát mặt nước, trôi rất chậm','Chỉ có tiếng nước vỗ gỗ',[(S,'Tèo… ơi…')],1.8)
c('Một bọt khí. Hai bọt khí. Cái nồi úp từ từ nổi lên, lật ra: mặt Tèo tươi rói bên trong.','Cận mặt nước, cái nồi trồi lên đầy khung','Boong! Nhạc bật sáng',[(T,'Nồi mười năm… còn kín ghê!')],.8)
p('F. Về với chủ','Hoàng hôn vàng cuối ngày, trăng lên')
c('Cả xóm nghiêng nồi, nón, ủng: cá phóng thành vòng cung qua mặt nước vàng. Cá bống cam quay lại hôn mũi Tèo.','Lướt sát nước dưới vòng cung cá, nghiêng khung','Tủm tủm theo giai điệu',[(K,'Cá về với sông,')],1.2)
c('Đò trôi giữa sông soi trăng, ông Sáu thổi kèn, vịt con gật gù theo.','Cần cẩu cất cao, đò và bóng đò đối xứng','Điệu kèn trọn vẹn',[(K,'kèn về với ông Sáu.')],1.8)
c('Bà Tư chìa tờ giấy 2 điểm. Tèo từ từ tụt người, kéo cái nồi xuống che đầu.','Đứng yên, để diễn xuất làm hết','Lò xo hụt',[(B,'Còn cái này… về với con.')],1.0)
p('G. Cú lật và vòng lặp','Sáng hôm sau, trời xanh rực')
c('Bờ sông buổi sáng, ông Sáu đóng tấm bảng CẤM RÚT. Vịt con đứng gác, đội mũ lá.','Bảng đập vô khung hình theo tiếng búa','Cộc, cộc, cộc',[(K,'Từ đó, sông có thêm cái bảng.')],.6)
c('Nắng lấp lánh mặt sông, vài món đồ cũ nằm yên dưới đáy.','Từ mặt nước chìm dần xuống đáy, dừng ở một món đồ chưa ai nhận','Kèn xa',[(K,'Còn bạn, sông cạn một ngày… bạn mong tìm lại món gì?')],.9)
c('Dưới đáy sông còn có XÓM DƯỚI: nước ngập tới nóc nhà. Một ông ngồi trong cái thau trôi lềnh bềnh, che dù, tay cầm cây chổi gõ lên trần: Cốc. Cốc. Cốc. Té ra tiếng gõ ở giây thứ 3 là ổng.','Bắt đầu cận đầu cây chổi đang gõ, kéo ra cho thấy cả xóm ngập','Ba tiếng gõ y hệt đầu phim, rồi nhạc hụt',[(D,'Đã ghi đừng rút rồi mà!')],1.1)
c('Tèo nằm trên cỏ ngó trời. Ngay trước mũi: một sợi xích có khoen, y như sợi đầu phim, thòng từ trên trời xuống. Từ trên mây vọng xuống: Cốc. Cốc. Cốc.','Từ mắt Tèo nhìn lên, theo sợi dây tới tận mây','Một tiếng "keng" vọng dài, ba tiếng gõ',[(T,'Ủa… trời cũng có nút hả?')],.6)
c('Cả xóm cùng nhào tới, tay với. Tèo đã nắm khoen.','Lao vút vô bàn tay, cả xóm bay ngang phía sau','Cả xóm la đồng thanh',[('Cả xóm','Đừng!!!')],.4)
c('BỤP. Bầu trời, mây, cả xóm và khung hình xoáy tròn vô một cái lỗ… rồi tối dần, chỉ còn một sợi xích đung đưa trong nước xanh: đúng khung hình của giây 0.','Cả khung hình bị vặn xoắn, nối thẳng vô cảnh 1','Tiếng hút cạn, nối vô tiếng ù nước và tiếng "keng" đầu phim',(),1.6)
am=lambda s: len(re.findall(r"[A-Za-zÀ-ỹ]+",s))
def ds(i):
    _,_,_,L,im=i; n=sum(am(l) for _,l in L); ng=sum(l.count('…') for _,l in L)
    return round(max(.9,n/3.9+.25*ng+.25*max(0,len(L)-1)+im*1.15),1)
O=[];t=0;n=0; buf=[]
for i in P:
    if i[0]=='#': buf.append(f"\n### {i[1]}\n*Ánh sáng: {i[2]}*\n\n| Cảnh | Giây | Hình và diễn xuất | Máy quay | Tiếng động | Lời |\n|---|---|---|---|---|---|"); continue
    n+=1; h,m,g,L,im=i; d=ds(i); q=int(t); l=' / '.join(f'**{v}:** "{s}"' for v,s in L) or '(không lời)'
    buf.append(f"| {n} | {q//60}:{q%60:02d} | {h} | {m} | {g} | {l} |"); t+=d
print(n,round(t,1),sum(am(l) for i in P if i[0]!='#' for _,l in i[3]))
dau=f'''# Tập 18: Cái nút của dòng sông

**Một câu:** Tèo rút nhầm cái nút dưới đáy sông, cả dòng sông chảy mất tiêu; xóm phải đậy nút lại trước khi trời tối để cứu cá, và dưới lòng sông cạn họ tìm thấy những món đồ tưởng đã mất.

**Độ dài dự kiến:** khoảng {int(t)//60} phút {int(t)%60:02d} giây, {n} cảnh. Mốc giây sẽ chỉnh lại sau khi thu giọng.

## Phim nói gì
Có những thứ mình tưởng đã mất, thật ra vẫn nằm yên ngay dưới chỗ mình đi qua mỗi ngày.

## Giữ chân người xem
| Giây | Chiêu |
|---|---|
| 0:00 | Ba câu hỏi dồn trong 3 giây: vật gì? ai cấm? cái gì gõ ở dưới? (xem bảng riêng bên dưới) |
| 0:05 | Nút bật, cả dòng sông xoáy như bồn rửa chén: trả lời câu thứ nhất, mở ra chuyện lớn hơn |
| 0:15 | Im hơn một giây: sông cạn queo |
| Khoảng 0:35 | Thanh mặt trời: phải xong trước khi trời tối, không thì cá ngộp |
| Giữa phim | Mỗi món đồ tìm được là một câu cười, rồi tới cây kèn thì lặng lại |
| Cao trào | Tường nước ập tới, Tèo quay ngược vô |
| Cuối | Cảnh cuối xoáy thẳng vô cảnh đầu, TikTok lặp không thấy vết nối |

## Ba giây đầu, từng nhịp
| Giây | Người xem thấy | Người xem nghe | Câu hỏi trong đầu |
|---|---|---|---|
| 0,0 – 0,9 | Sợi xích cũ đung đưa trong một vệt nắng, máy trượt xuống chỗ tối | "Keng…" vọng dài, giọng thầm: "Thứ này…" | Xích nối với cái gì? |
| 0,9 – 1,9 | Bàn tay gạt rêu, hiện chữ ĐỪNG RÚ… | "…không ai được đụng vô." | Đừng rút cái gì? Ai viết? |
| 1,9 – 3,1 | Trăm con cá đứng lại, cùng nhìn thẳng vô mình, rồi bỏ chạy | Im phắc. Từ bên dưới: Cốc. Cốc. Cốc. | CÁI GÌ Ở DƯỚI ĐÓ? |

- **Không** hiện tên phim, không lời chào, không cho thấy mặt Tèo trong 3 giây này. Tên phim chờ tới lúc sông xoáy.
- **Bí ẩn chứ không u ám:** nước xanh có tia nắng, cá nhiều màu; giây thứ 4 bật ngay sang mặt Tèo hớn hở cho vui.
- **Có trả lời đàng hoàng:** gần cuối phim mới biết tiếng gõ là ông Xóm Dưới cầm chổi gõ trần, chữ ĐỪNG RÚT cũng là ổng viết.

## Nhân vật
| Ai | Muốn gì | Diễn |
|---|---|---|
| Tèo | Tìm kho báu, rồi sửa lỗi của mình | Chối quanh ở đầu phim, tự quay lại ở cao trào |
| Ông Sáu | Giữ sông, giữ đò | Tỉnh bơ, chọc cười; lặng đi khi gặp cây kèn |
| Bà Tư | Cứu cá, đòi lại cái nồi | Ra lệnh, nóng tính, thương người |
| Bi | Giải thích | Nghiêm túc giữa cảnh náo loạn |
| Vịt con | Có đồ chơi mới | Quậy, rồi biết lỗi khi thấy con cá |
| Cá bống cam | Thở | Không lời; là chiếc đồng hồ của phim |

## Gài và trả
- **Cái nồi:** mất mười năm (cảnh 23), Tèo giật lấy (38), thành cái chuông lặn cứu Tèo (43).
- **Cây kèn:** loé dưới bùn (26), kêu như vịt (30), thành nhạc chủ đề (31), trọn điệu ở cảnh đò trôi (45).
- **Bài kiểm tra 2 điểm:** bị moi lên (25), "về với chủ" (46).
- **Ba tiếng gõ và chữ ĐỪNG RÚT:** giây thứ 2–3, tới cảnh 49 mới biết là ông Xóm Dưới; cảnh 50 lại nghe gõ từ trên trời.
- **Nước đi đâu:** cả phim không ai hỏi, cũng tới cảnh 49 mới biết.
- **Cái nút:** đầu phim dưới đáy sông, cuối phim ở trên trời.

## Đồ hoạ phải đạt
- Xoáy nước có lòng phễu thật, đò nghiêng theo dốc nước, soi trời và bờ.
- Bùn ướt loáng, vũng nước soi mây, vết trượt in lại sau lưng.
- Tường nước dày, trong ở đầu ngọn, bọt cuộn, hắt nắng đỏ.
- Mỗi phần một thứ ánh sáng; không cảnh nào giống cảnh liền trước về cỡ khung hay độ cao máy.
- Luật cử động từ bản demo: tay phải chạm thứ nó cầm, nhảy có lấy đà và đáp bẹp, không đổi dáng giật cục, không ai dính vào nhau.

## Kịch bản từng cảnh
'''
open('docs/kich-ban-cai-nut.md','w').write(dau+'\n'.join(buf)+'''

## Giọng
Giữ nguyên giọng người kể gốc. Tiếng la là tiếng gọi vui, trong, không gồng. Vịt kêu "Quạc!". Câu thầm đầu phim đọc sát tai, nhỏ mà rõ, để 'Cốc. Cốc. Cốc.' ngay sau nghe nổi bật. Ông Xóm Dưới dùng giọng ông Sáu đổi tông. Điệu kèn do máy tổng hợp, không vướng bản quyền.
''')
