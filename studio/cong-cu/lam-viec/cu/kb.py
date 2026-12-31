import json,re
J=json.load(open('studio/scenes/con-do.giong.json')); s=open('studio/scenes/con-do.js').read()
C=[re.findall(r"'((?:[^'\\]|\\.)*)'",re.search(r"cap:\[((?:'[^']*',?)+)\]",l).group(1)) for l in s.split('\n') if l.startswith(' { dur:')]
assert len(C)==len(J)==40
G='''Con đò trống trôi ra từ sau bụi lau|Toàn, sát mặt nước, lách qua lau rồi tiến
Đèn trên cọc tự bật sáng|Cận ngọn đèn, giật lùi lộ cả con đò
Ba người làng thì thầm, một người hoảng|Trung, từ thấp nâng dần lên, tiến
Mận xách đèn chạy|Thấp sát cỏ, khung nghiêng, rung tay, lùi theo bước chạy
Mẹ sốt nằm giường, Mận đứng cạnh|Lia từ trăng ngoài cửa sổ xuống giường
Mận nhìn ra sông, rưng rưng|Từ dưới mép nước nhìn lên, tiến
Mận giơ đèn gọi, rồi hạ xuống|Sau lưng, cần cẩu lùi và lên cao: em nhỏ dần
Đốm đèn hiện ra trong sương|Sát mặt nước, tiến rất chậm
Lòng đò trống không|Thẳng từ trên xuống, vừa hạ vừa xoay
Mận nuốt nước mắt rồi bước|Cận mặt, hất nhanh xuống bàn chân
Đò tự quay mũi giữa sông|Vòng cung từ ngang hông ra trước, lùi xa
Ba tiếng gõ, Mận liếc xuống|Ba nhát cắt theo tiếng gõ: toàn, trung, cận mắt
Mận hoảng, giơ đèn|Từ mặt nước nhìn lên, khung nghiêng dần
Vệt đen bám mạn đò|Từ trên cao sà xuống ngang vai
Đò chồm, nước bắn|Máy đứng yên, đò lao thẳng vào ống kính, rung mạnh
Bóng đen đội nón giữa sương|Góc nhìn của Mận qua mũi đò, siết ống kính
Bóng đen vươn tay|Dưới đất nhìn lên, mở rộng ống kính, nghiêng mạnh
Mận hét|Máy lao vào trong khi ống kính mở rộng: nền giãn, mặt giữ cỡ
Dây thừng dẫn tới tay ông lão|Trượt dọc sợi dây, chuyển nét từ dây sang mặt ông
Ông lão ướt sũng gồng kéo|Thấp, đi vòng nửa cung quanh người
Ông Sáu mỉm cười, tên hiện lên|Từ đèn và chòm râu lùi ra cả người
Nút thừng chạm mạn đò|Cận sát mặt nước, trượt theo nút thừng
Ngọn đèn trên cọc|Vòng quanh ngọn đèn, siết gần
Thầy thuốc và hai người đã khỏi|Trung cận lùi ra toàn cảnh
Hồi tưởng: ông Sáu trẻ cõng con gái sốt|Ngang ngực, tiến chậm, màu phai
Hai cha con trước sông vắng|Sau lưng, cần cẩu lùi lên cao, lặp lại cảnh 7
Ông khom lưng cõng con, một tay đỡ chân con, một tay giơ đèn gọi|Thấp, nghiêng bên hông để thấy trọn dáng cõng, tiến dần
Chiếc nón nhỏ nằm lại, ông đứng xa mờ|Nón rõ nét ở gần, người cha nhoè phía sau
Ông Sáu già kéo con đò trống|Từ cận mặt cất cao, lộ dây rồi lộ đò
Mận ngước hỏi|Qua vai ông Sáu
Ông Sáu cười, đáp|Qua vai Mận, đối lại cảnh 30
Hai ông cháu nắm tay đi, thầy thuốc vẫy|Đi theo sau lưng, từ thấp nâng lên cao
Mận bưng bát thuốc, mẹ mở mắt|Cận bát thuốc lùi ra cả phòng
Hai mẹ con cười, vẫy tay|Lia từ mặt trời xuống
Mận kể, cả làng nghe|Từ cao, qua đầu Mận
Từng gương mặt lặng đi|Cận, trượt ngang qua từng người
Cả làng cùng kéo dây|Từ mặt ông Sáu cất cao, lộ dần hàng người
Chiếc nón nhỏ trên cọc đèn|Vòng quanh, siết gần, bờ sông lấp lánh đèn
Con đò đội nón lúc bình minh|Vòng cung sát mặt nước, nâng dần
Ông Sáu ở đầu dây bên kia|Từ cận mặt lùi thật xa, dừng ở toàn cảnh'''.split('\n'); assert len(G)==40
P={1:'Móc câu',4:'Nhập vai',11:'Sợ tăng dần',19:'Cú lật',22:'Giải đáp',25:'Hồi tưởng',30:'Ông Sáu và Mận',34:'Cả làng',39:'Kết'}
o=['# Kịch bản phân cảnh: Con đò không người lái','','Bản v9 · 40 cảnh · %.1f giây · khung dọc 720×1280. Mốc giây lấy từ `studio/scenes/con-do.giong.json`.'%sum(j['dur'] for j in J),'',
'**Ý chính:** thứ cả làng sợ hoá ra là một người lặng lẽ giúp họ. Mọi chi tiết đáng sợ ở nửa đầu (đèn tự sáng, đò tự đi, tiếng gõ, vệt đen, bóng đen, "không thấy về") đều được giải thích ở nửa sau.','',
'**Sợi dây cảm xúc:** chiếc nón nhỏ của con gái ông Sáu. Nó ở trên lưng em (cảnh 25–27), nằm lại trên bãi (28), rồi được ai đó treo lên cọc đèn (38) và theo con đò tới hết phim (39–40).','',
'**Quy ước góc máy:** nửa đầu máy đặt thấp, khung nghiêng, rung tay để gây bất an. Từ cú lật, khung thẳng lại và máy êm hơn. Cảnh 26 lặp lại góc của cảnh 7, để người xem nhận ra ông Sáu từng đứng đúng chỗ của Mận.']
t=0
for i,(j,c,g) in enumerate(zip(J,C,G),1):
    if i in P: o+=['','## '+P[i],'','| Cảnh | Giây | Lời đọc | Hình ảnh | Góc máy và chuyển động |','|---|---|---|---|---|']
    a,b=g.split('|'); o.append(f"| {i} | {t:.1f}–{t+j['dur']:.1f} | {' '.join(c)} | {a} | {b} |"); t+=j['dur']
o+=['','## Âm thanh','','| Cảnh | Nhạc | Tiếng nền |','|---|---|---|','| 1–10 | Đàn dây gảy thưa, bí ẩn | Sóng vỗ, gió; gần như tắt khi ở trong nhà (5) |','| 11–18 | Hợp âm căng dần, trống như nhịp tim | Té nước ở cảnh 15, gió mạnh nhất ở 16–17 |','| 19 | Lặng khoảng nửa giây trước "Khoan đã" | Sóng nhẹ |','| 20–24 | Ấm lên | Sóng, gió nhẹ |','| 25–29 | Trầm, thêm sáo | Gió mạnh ở 26–27 |','| 30–36 | Đàn gảy nhẹ, sáo ở cảnh lặng 36 | Rất nhỏ |','| 37–40 | Đầy dần tới hết | Sóng êm |','']
open('docs/kich-ban-con-do.md','w').write('\n'.join(o))
