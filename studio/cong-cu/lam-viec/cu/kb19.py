import re
P=[]
def p(t,m): P.append(('#',t,m))
def c(hinh,may,tieng,loi=(),im=.6): P.append((hinh,may,tieng,loi,im))
K,T,S,B,I,V,C='Người kể','Tèo','Ông Sáu','Bà Tư','Bi','Con vịt','Cuội'
p('A. Mồi: đừng chớp mắt','Đêm xanh thẫm trong veo, trăng vàng óng chiếm gần hết khung hình')
c('Mặt trăng tròn khổng lồ, vàng ruộm như cái bánh mới ra lò, đứng yên phăng phắc.','Đứng yên tuyệt đối, chỉ nhích vô một chút','Im. Một tiếng dế ngưng ngang',[(K,'(thầm) Đừng chớp mắt…')],.15)
c('RỘP! Một miếng trăng to tướng biến mất ngay trước mắt, còn nguyên dấu răng. Vụn trăng bắn thẳng vô ống kính.','Giật nảy đúng nhịp cắn, vụn bay sượt hai bên máy','RỘP giòn tan, to nhất ba giây đầu',(),.35)
c('Trong chỗ bị cắn tối om… hai con mắt mở ra. Nó ngó quanh. Rồi ngó THẲNG vô người xem.','Đẩy chậm vô vùng tối, khựng lại khi mắt nhìn máy','Nhịp tim, một tiếng "ực" nuốt',[(K,'(thầm) nó thấy mình rồi.')],.45)
c('Hai con mắt trốn vụt. Một mẩu vụn rơi xuống trần gian: cộp, trúng đầu con vịt đang ngủ. Vịt nếm thử… mắt sáng rỡ.','Rơi theo mẩu vụn từ trời xuống tận mỏ vịt','Vù… cộp! Nhạc tinh nghịch bật lên',[(V,'Quạc!')],1.3)
c('Cả xóm mặc đồ ngủ túa ra sân, ngửa cổ một lượt. Trăng mẻ một góc treo trên nóc nhà. Hiện tên phim.','Từ trên trăng nhìn xuống hàng chục khuôn mặt ngửa lên, rồi lật ngược lên trăng','Cửa bật lạch cạch, trống dồn',[(K,'Đêm đó… có ai cắn mặt trăng!')],.7)
p('B. Kẻ tình nghi','Sáng sớm trong trẻo, trăng mẻ còn mờ mờ giữa trời xanh')
c('Ông Sáu ngó trăng qua cái ống tre. Trong ống: vết cắn, hàng dấu răng, thiếu đúng một chiếc.','Nhìn qua lòng ống tre, kéo ra gặp con mắt ông Sáu phóng to','Đàn dò xét từng nốt',[(S,'Dấu răng này… sún một cái.')],.5)
c('Cả xóm từ từ quay đầu về cùng một hướng. Tèo đang cười toe: sún đúng một cái răng.','Lia theo hàng đầu quay, dừng ngay hàm răng Tèo','Mỗi cái đầu quay là một tiếng "tách"',[(T,'Gì… gì ngó con?')],.7)
c('Bà Tư chìa cái bánh tráng to hơn mặt Tèo. Tèo cắn: rộp.','Bánh tráng che kín khung, thủng một lỗ, thấy mặt Tèo trong lỗ','Rộp nhỏ',[(B,'Cắn thử coi!')],.8)
c('Bi giơ miếng bánh lên trời. Hai vết cắn chồng khít lên nhau.','Từ sau vai Bi, kéo nét từ bánh lên trăng, hai hình trùng khít','Ting!',[(I,'Giống… y chang.')],.8)
c('Trên mép Tèo dính vụn vàng lấp lánh. Tèo chỉ con vịt. Vịt giấu cái bịch bánh trăng ra sau lưng, huýt sáo.','Ngang tầm mắt, nét chạy từ mép Tèo sang con vịt','Nhạc hụt',[(T,'Dạ… con vịt cho con mà!'),(V,'Quạc?')],.6)
c('Đêm hai. Tèo ngồi giữa sân, cả xóm ngồi vòng tròn chong mắt canh nó. Không ai canh trăng.','Vòng chậm quanh Tèo, đèn lồng lướt qua trước ống kính','Dế, muỗi vo ve',[(K,'Đêm hai, cả xóm thức… canh Tèo.')],.6)
c('RỘP! Sau lưng họ, trăng mất thêm một miếng. Vụn rơi lộp độp lên từng cái đầu. Mọi người từ từ ngước lên.','Khung rộng đứng yên: người ở dưới, trăng ở trên','RỘP, rồi lộp độp như mưa',[(T,'Thấy chưa! Đâu phải con!')],1.0)
c('Bi vẽ bảy ông trăng lên đất, xoá dần. Trên hình hiện biểu tượng trăng mẻ dần, dùng tới lúc lên trăng.','Từ trên thẳng xuống hình vẽ, ngẩng lên trăng thật','Phấn sột soạt, tích tắc',[(I,'Mỗi đêm một miếng… năm đêm nữa là hết trăng!')],.5)
p('C. Xóm mất trăng','Đêm tối dần nhưng nhiều màu: đom đóm xanh, đèn lồng cam')
c('Đom đóm xếp hàng nhận việc: con chiếu cầu, con chiếu sách, con ngủ gục vẫn chớp chớp. Mồ hôi nhễ nhại.','Bay len qua từng con đom đóm','Vo ve, còi ca làm việc "tu"',[(K,'Đom đóm… phải tăng ca.')],.6)
c('Ông Sáu chèo đò giữa tối, tỉnh bơ, chèo luôn lên bờ, qua sân, vô tới bếp bà Tư.','Trượt ngang theo đò, cảnh sau lưng đổi từ sông thành sân thành bếp','Gỗ kéo lê rột rột',[(S,'Ủa? Ai dời bờ sông vậy?')],.8)
c('Đêm sáu. Trăng chỉ còn một lát mỏng cong veo. Tèo với vịt ngồi trên nóc nhà lá ngó lên.','Sau lưng Tèo, lát trăng nhỏ xíu giữa trời mênh mông','Gió nhẹ, đàn thưa',[(K,'Đêm sáu, trăng còn… một lát.')],.7)
c('Từ trên trăng vọng xuống tiếng bụng sôi: "Ọt… ọt…". Tèo rờ bụng mình: không phải. Nó ngó lại lên trăng.','Cận mặt Tèo, tai vểnh, mắt đổi từ sợ sang thương','Tiếng bụng sôi vang như sấm xa',[(T,'Ủa… nó đói bụng hả?')],.9)
c('Lát trăng hạ xuống, mũi nhọn chạm mặt sông, gợn sáng lan ra tận chân ông Sáu.','Ngang mặt nước, vệt trăng chạy thẳng tới máy như con đường vàng','Tiếng chạm nước trong vắt',[(S,'Trăng chạm sông rồi… chèo lẹ là kịp!')],.5)
p('D. Chèo lên trăng','Xanh tím và vàng, nước soi sao; trên trăng ấm như trong lò bánh')
c('Tèo, ông Sáu, bà Tư, Bi, con vịt cùng chèo. Đò xé đôi vệt sáng vàng.','Bám sát mũi đò, thấp ngang nước, sao dưới nước vụt qua','Hò dô, trống nhanh',[('Cả đò','Hò dô! Hò dô!')],.7)
c('Vệt trăng cong lên khỏi mặt sông thành con dốc ánh sáng. Đò chèo thẳng lên trời, nước nhỏ thành sao.','Toàn cảnh cực rộng: bóng đò nhỏ xíu trước lát trăng khổng lồ','Nhạc bung hết cỡ, không lời',(),3.6)
c('Cộp. Đò cập vô mép trăng như cập bến. Bà Tư nhảy lên trước, tay cầm vá, tay xách cà mèn.','Từ dưới ngước lên bà Tư oai phong, trái đất xanh sau lưng','Cộp, một nốt trầm',[(B,'Đứa nào ăn vụng… ra đây!')],.6)
c('Tèo bước một bước, bay lên ba thước. Vịt quay vòng vòng. Nón ông Sáu trôi đi, ông bơi theo.','Máy cũng trôi, lật nghiêng từ từ như không trọng lượng','Tưng… tưng…',[(T,'Nhẹ… hều!')],1.4)
c('Tèo bẻ một miếng đất trăng, cắn thử. Rộp. Mắt nó sáng lên.','Cực cận miếng trăng, thấy từng lớp vỏ giòn','Rộp',[(T,'Giòn… béo… là bánh!')],.6)
c('Dấu chân nhỏ xíu, đi chân trần, dẫn tới mép vết cắn: cả một hẻm núi răng cưa.','Từ dấu chân cất cao lên, lộ hẻm núi vụn bánh','Gió hun hút, đàn rộng',(),2.4)
c('Gốc đa già. Trong hốc tối: đúng hai con mắt ở giây thứ 3. Tèo cúi xuống nhìn, hai bên cùng giật mình.','Lặp y cú đẩy máy đầu phim, lần này thấy cả Tèo','Nhịp tim, giống đầu phim',(),2.0)
c('Bước ra là một thằng nhỏ, áo vá, chân trần, ốm nhom. Nó há miệng: cũng sún đúng cái răng đó.','Hai đứa đứng đối diện như soi gương, máy đúng chính giữa','Nốt đàn mềm lại',[(T,'Ủa… sún giống tui!')],.7)
c('Cuội cúi đầu, hai tay chìa trả miếng trăng gặm dở.','Từ trên vai bà Tư nhìn xuống đứa nhỏ bé xíu','Chỉ còn gió',[(C,'Con xin lỗi… con đói quá.')],.9)
c('Bà Tư đang giơ cái vá. Tay bà từ từ hạ xuống.','Cận cái vá, kéo nét lên mắt bà','Im',(),1.7)
c('Cuội ngồi trên rễ đa, nhìn xuống trái đất xanh. Chân đung đưa giữa trời.','Sau lưng Cuội, trái đất to tròn trước mặt nó, máy tiến rất chậm','Điệu nhạc chủ đề, một cây đàn',[(C,'Ai cũng khen trăng đẹp… hổng ai hỏi con ăn cơm chưa.')],1.8)
c('Bà Tư ngồi xuống kế bên, mở nắp cà mèn. Khói bay lên, ánh vàng ấm hắt lên hai khuôn mặt.','Ngang tầm mắt, vòng nhẹ quanh hai người','Nắp cà mèn "cách"',[(B,'(nhẹ) Ăn cơm chưa con?')],1.3)
c('Cuội xúc miếng đầu tiên. Nhai. Nước mắt nó rời má, trôi lên trời thành giọt tròn. Tèo gắp cho nó cái trứng của mình.','Cận mặt Cuội, theo giọt nước mắt trôi lên gặp các vì sao','Nhạc nở ra, không lời',(),4.2)
p('E. Trăng gãy','Trăng nứt, bóng tối tràn vô; dưới đất từng bếp lửa cam bừng lên')
c('RẮC. Một đường nứt chạy ngang lát trăng, luồn dưới chân từng người.','Đuổi theo đường nứt sát mặt đất','RẮC, nhạc tắt ngang',[(I,'Trăng mỏng quá… sắp gãy!')],.5)
c('Lát trăng nghiêng. Mọi người tuột dài, ôm nhau quanh gốc đa. Chiếc đò tuột khỏi bến, rơi mất hút.','Khung hình nghiêng theo trăng, đò rơi xa dần','Kéttt, vù…',[(S,'Đò tui! Nữa hả trời?!')],.7)
c('Tèo treo lủng lẳng ở đầu mũi trăng, dưới chân là xóm nhỏ như hạt cườm.','Nhìn thẳng xuống qua chân Tèo, độ cao hun hút','Gió, tim đập',[(K,'Đò mất… trăng sắp gãy.')],.7)
c('Tèo hít một hơi phồng cả người, chụm hai tay gọi xuống.','Lùi vút khỏi mặt Tèo xuống tận mặt đất theo tiếng gọi','Tiếng gọi vang dài, vui và trong',[(T,'Xóm ơi! Nấu cơm!')],1.0)
c('Dưới xóm: một cửa sổ sáng. Rồi hai. Rồi cả xóm. Lửa bếp, nồi hơi, bánh xèo đổ xèo xèo.','Từ trên cao thấy đèn lan ra như hoa nở, rồi ba cú cắt nhanh vô bếp','Xèo, lách cách, trống vui vô dần',[(K,'Một nhà nổi lửa… rồi cả xóm nổi lửa.')],.9)
c('Hàng trăm lồng đèn giấy bay lên, mỗi cái xách một món bánh.','Bay lên giữa rừng lồng đèn, xoay nửa vòng','Nhạc bung, dàn dây',[(K,'Bánh xèo, bánh ú, bánh ít… bay lên trời!')],1.5)
c('Vết nứt gần đứt. Cái bánh xèo đầu tiên sà vô: cách, khít rịt chỗ hở.','Cực cận khe nứt, bánh trượt vô như mảnh ghép','Cách!',(),1.6)
c('Bánh rào rào ghép vô, trăng đầy dần, đầy dần, tròn vành vạnh. Ánh sáng quét qua ruộng, sông, từng mái nhà.','Lùi thật xa trong khi trăng tròn lại, ánh sáng lướt trên đất','Cao trào, chuông ngân',(),4.0)
c('Cuội nằm ngửa trên trăng tròn, bụng tròn không kém, ợ một cái.','Nhìn từ trên xuống, bụng Cuội đồng tâm với trăng','Ợ… nhạc hụt một nhịp',[(C,'No… quá trời!')],.8)
c('Bà Tư chùi mép cho Cuội, vừa rầy vừa cười.','Cận hai người, trái đất làm nền','Đàn ấm',[(B,'Đói thì kêu. Ai đời… ăn luôn cái nhà!')],.8)
c('Cả bọn ngồi lên vệt trăng, tuột về sông như cầu trượt. Vịt tuột sau cùng, còn ngậm miếng trăng.','Lao xuống trước mặt họ, sao vụt thành vạch','Vút, tiếng cười, tủm!',(),2.8)
p('F. Từ đó','Đêm trăng bạc vàng, êm')
c('Trăng mòn dần từng đêm trên nóc nhà lá. Trong lát trăng thấy bóng Cuội ngồi xoa bụng. Góc khung hình: chiếc đò mắc trên ngọn dừa, ông Sáu tỉnh bơ ngồi trong đó thả cần câu.','Đứng yên, trăng đổi hình theo nhịp nhạc','Bộp, bộp theo từng đêm',[(K,'Từ đó, trăng khuyết… là có người đang đói.')],.6)
c('Cả xóm thả lồng đèn bánh. Trăng tròn lại, Cuội vẫy tay.','Ngước theo lồng đèn','Chuông nhỏ',[(K,'Trăng tròn… là có người vừa ăn no.')],.7)
c('Kéo sát mặt trăng: mấy vết sậm chính là mấy cái bánh cháy đen. Dưới đất Tèo giấu cái chảo.','Từ vết sậm trên trăng rơi thẳng xuống mặt Tèo','Lò xo hụt',[(K,'Còn mấy vết đen đen… là bánh Tèo nướng.')],.9)
c('Tèo chìa chén cơm nóng thẳng vô người xem, cười sún răng.','Chén cơm vô sát ống kính, khói mờ mặt kính','Nhạc lắng',[(K,'Còn bạn… ăn cơm chưa?')],1.2)
p('G. Cú lật và vòng lặp','Bình minh rực, rồi khói và đêm xanh trở lại')
c('Mặt trời vừa nhô lên. RỘP! Mẻ một miếng, còn bốc khói. Cả xóm từ từ quay đầu.','Lặp y khuôn hình cảnh 1 và 2, đổi trăng thành mặt trời','RỘP! rồi "xèo"',[('Cả xóm','Ai nữa?!')],.7)
c('Con vịt: mỏ đen thui, lông dựng, khói bay ra hai lỗ mũi, trong mỏ còn miếng nắng đỏ rực.','Đẩy nhanh vô mỏ vịt','Xèo xèo',[(V,'Quạc… nóng.')],1.0)
c('Vịt nhào xuống sông: XÈO! Khói bốc trắng khung hình. Khói tan: đêm xanh, trăng tròn vàng ruộm, đúng khung hình giây 0.','Khói phủ kín, tan ra là cảnh 1','XÈO, im, tiếng dế ngưng ngang',(),2.0)
am=lambda s: len(re.findall(r"[A-Za-zÀ-ỹ]+",s.replace('(thầm)','').replace('(nhẹ)','')))
def ds(i):
    _,_,_,L,im=i; n=sum(am(l) for _,l in L); ng=sum(l.count('…') for _,l in L)
    return round(max(.9,n/3.9+.25*ng+.25*max(0,len(L)-1)+im*1.1),1)
t=0;n=0;buf=[]
for i in P:
    if i[0]=='#': buf.append(f"\n### {i[1]}\n*Ánh sáng: {i[2]}*\n\n| Cảnh | Giây | Hình và diễn xuất | Máy quay | Tiếng động | Lời |\n|---|---|---|---|---|---|"); continue
    n+=1; h,m,g,L,im=i; d=ds(i); q=int(t); l=' / '.join(f'**{v}:** "{s}"' for v,s in L) or '(không lời)'
    buf.append(f"| {n} | {q//60}:{q%60:02d} | {h} | {m} | {g} | {l} |"); t+=d
print(n,round(t,1),sum(am(l) for i in P if i[0]!='#' for _,l in i[3]),[ds(i) for i in P if i[0]!='#'][:5])
dau=f'''# Tập 19: Ai cắn mặt trăng?

**Một câu:** Mỗi đêm mặt trăng bị cắn mất một miếng, dấu răng sún giống y răng Tèo. Muốn minh oan, Tèo cùng cả nhà chèo đò lên trăng và gặp một thằng nhỏ đang đói bụng.

**Độ dài dự kiến:** {n} cảnh, tính theo lời là {int(t)//60} phút {int(t)%60:02d} giây; thu giọng xong thường dài thêm, khoảng 2 phút rưỡi. Mốc giây sẽ chỉnh lại sau khi thu.

## Phim nói gì
Ai cũng khen trăng đẹp mà không ai hỏi trăng có đói không. Câu thương nhau nhất của người mình chỉ có ba chữ: "Ăn cơm chưa?"

## Ba giây đầu, từng nhịp
| Giây | Người xem thấy | Người xem nghe | Câu hỏi trong đầu |
|---|---|---|---|
| 0,0 – 1,0 | Trăng tròn khổng lồ, không nhúc nhích | Thầm sát tai: "Đừng chớp mắt…" | Sắp có gì? |
| 1,0 – 1,9 | RỘP! Trăng mất một miếng, còn dấu răng, vụn bắn vô mặt mình | Tiếng cắn giòn, to nhất đoạn đầu | Ai cắn?! |
| 1,9 – 3,5 | Trong chỗ tối, hai con mắt mở ra, ngó thẳng vô mình | Thầm: "…nó thấy mình rồi." | NÓ LÀ AI? |

- Câu đầu tiên là lời dặn người xem, nên ai lướt tới cũng phải đứng lại coi thử.
- Chưa hiện tên phim, chưa hiện nhân vật nào trong 3 giây này.
- Bí ẩn chứ không ghê: đêm xanh trong, trăng ấm, hai con mắt tròn dễ thương. Giây thứ 4 đã có con vịt cho vui.
- Trả lời ở cảnh 25 và 26, dùng lại đúng cú máy đầu phim.

## Giữ chân người xem
| Khoảng | Chiêu |
|---|---|
| Đầu phim | Hai con mắt trong vết cắn |
| 0:13 | Bằng chứng chỉ vô Tèo: hai vết cắn khớp y chang |
| 0:20 | Tèo trắng án, câu hỏi lớn hơn: vậy thì ai? |
| Từ 0:23 | Biểu tượng trăng mòn dần: hết trăng là hết giờ |
| 0:40 | Chèo đò lên trời, cảnh đẹp nhất phim |
| 0:55 | Cú lật: kẻ cắn trăng là đứa nhỏ đói bụng |
| 1:15 | Trăng gãy, cả xóm nấu cơm cứu trăng |
| Cuối | Mặt trời bị cắn, khói tan ra là đúng khung hình đầu |

## Nhân vật
| Ai | Muốn gì | Diễn |
|---|---|---|
| Tèo | Minh oan | Oan ức, tò mò, là đứa đầu tiên nghe ra tiếng bụng đói |
| Cuội (mới) | Được ai đó hỏi han | Ốm nhom, áo vá, chân trần, tóc bù xù, sún răng giống Tèo; rụt rè, nói nhỏ |
| Bà Tư | Bắt kẻ ăn vụng | Hung hăng cầm vá, rồi mềm lòng: trung tâm cảm xúc của phim |
| Ông Sáu | Giữ chiếc đò | Tỉnh bơ, chọc cười |
| Bi | Tính toán | Nghiêm túc |
| Con vịt | Ăn | Kẻ tòng phạm, chốt cú lật cuối |

## Gài và trả
- **Hai con mắt:** cảnh 3, tới cảnh 25 mới biết là ai.
- **Răng sún:** làm Tèo bị oan (6 tới 9), rồi thành thứ nối hai đứa nhỏ (26).
- **Tiếng bụng sôi:** cảnh 17, trả lời ở cảnh 27.
- **Cà mèn của bà Tư:** xách theo từ cảnh 21, mở ra ở cảnh 30.
- **"Ăn cơm chưa?":** Cuội nói (29), bà Tư hỏi (30), người kể hỏi người xem (46).
- **Vết đen trên trăng:** bánh Tèo nướng cháy (45).
- **Con vịt mê bánh trăng:** cảnh 4, tới cảnh 48 mới lộ là nó cắn luôn mặt trời.
- **Chiếc đò:** rớt khỏi trăng (33), tới cảnh 43 thấy mắc trên ngọn dừa.

## Đồ hoạ phải đạt
- Mặt trăng là khối 3D thật: vỏ bánh giòn, ruột xốp nhiều lớp, vết cắn có dấu từng cái răng, cắn thêm bao nhiêu cũng được.
- Cảnh chèo lên trời là cảnh đẹp nhất: vệt sáng cong khỏi mặt sông, nước soi sao, bóng đò trước lát trăng.
- Trên trăng đi đứng nhẹ bổng: nhảy chậm, tóc và khăn trôi, giọt nước mắt tròn bay lên.
- Hàng trăm lồng đèn bánh, mỗi cái có ánh sáng riêng, mỗi món nhìn ra được là bánh gì.
- Đêm nhưng luôn rõ mặt nhân vật và nhiều màu, không u ám.
- Không cảnh nào giống cảnh liền trước về cỡ khung hay độ cao máy. Không cắt mép nhãn chữ, không dính vật vô nhau, tay phải chạm đúng thứ đang cầm.

## Kịch bản từng cảnh
'''
open('docs/kich-ban-can-trang.md','w').write(dau+'\n'.join(buf)+'''

## Giọng
Giữ nguyên giọng người kể gốc và các giọng Tèo, ông Sáu, bà Tư, Bi. Cuội cần một giọng mới: nhỏ, trong, rụt rè. Tiếng gọi "Xóm ơi! Nấu cơm!" là tiếng gọi vui, thoải mái, không gồng. Vịt kêu "Quạc!".
''')
