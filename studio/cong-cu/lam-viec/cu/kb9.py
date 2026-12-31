import re,json
s=open('scenes/la-to.js').read(); s=s[s.index('export const film'):]; J=json.load(open('scenes/la-to.giong.json')); C=json.load(open('scenes/la-to.cat.json'))
caps=[re.findall(r"'((?:[^'\\]|\\.)*)'",c) for c in re.findall(r"\{ dur:[^\n]*? cap:\[(.*?)\], build",s)]; assert len(caps)==len(J)==len(C)==51,len(caps)
TO={'t':'thầm','nhe':'nhẹ','k':'kể','n':'nhấn','h':'la','H':'HÉT','g':'**HÉT HẾT CỠ**'}
D="""Bay qua cổng vào giữa hội, cờ, giấy màu, cả xóm nhảy múa|Bay xuyên cổng, nghiêng cánh
Băng rôn bung ra "HỘI THI LA TO"|Đứng ngắm rồi giật vào chữ LA TO
Hộp quà phủ khăn tím dấu "?", khăn khẽ động đậy|Xoáy trôn ốc quanh hộp
Ông Sáu ôm cái máy đo|Từ dưới nhô lên
Con muỗi bay ngang, kim nhích một tí|Cận con muỗi rồi kéo nét sang mặt đồng hồ
Vịt kêu "CẠP!" rồi liếc máy đo|Sát mặt vịt, lùi ra
Tí nhảy phóc lên sân khấu|Nằm thấp, rung khi đáp đất
Tí la, vòng sóng âm bay ra|Lao vào miệng, rung theo giọng
Kim chỉ 10, một trái dừa rơi trúng nón ông Sáu|Mặt đồng hồ, vút lên ngọn dừa, rơi theo trái dừa
Mận xoay một vòng chống nạnh|Từ trên cao xoáy xuống
Mận la ba tiếng, chữ lớn dần|Bán nguyệt sát mặt đất
Nguyên buồng dừa đội lên đầu ông Sáu|Vút lên trời rồi rơi theo buồng dừa
Thầy Tâm cúi chào, hắng giọng|Tiến rất chậm vào mặt
Thầy Tâm bùng nổ|DOLLY-ZOOM vào mặt đúng tiếng hét
Cả xóm khoanh tay, vịt cũng khoanh cánh|Hạ từ cao xuống, trượt dọc hàng, dừng ở con vịt
Cô Ba tung hứng con cá|Góc thấp nghiêng khung
Cô Ba dí con cá vào ống kính|Hai nhát: nghiêng một bên, rồi giật thẳng vào mặt
Con cá trợn mắt há mồm|Mặt đồng hồ, vút sang, giật sát mặt cá
Ông Sáu chống nạnh|Từ bàn chân lia lên mặt
Ông Sáu gáy, nón bay mất|Nằm sát đất ngước lên, vừa lượn vừa lùi
Gà trống xách va li, khóc|Mặt đồng hồ, vút xuống ngang tầm con gà
Tèo từ trên trời rơi xuống sân khấu|Nhìn trời rồi sập xuống theo Tèo
Tèo hít ba hơi, bụng phồng dần|Ba nhát giật, mỗi nhát sát hơn
Bụng Tèo tròn bằng trái dưa kế bên|Lượn thấp quanh cái bụng
Cả xóm bịt tai, vịt chúi đầu|Giật vào đám đông
Tèo há miệng thiệt to|Tiến chậm, hai dải đen khép lại, nhạc tắt
Chỉ ra được tiếng "a", Tèo xì hơi như bong bóng|Sát mặt rồi lùi xa cho thấy Tèo bé tí
Ông Sáu ăn mừng|Bán nguyệt ngước từ dưới lên
Cửa bếp kẽo kẹt mở, bà Tư đứng đó|Kiểu cao bồi: máy sát đất, tiến chậm
Bà Tư cười hiền|Lượn từ dưới đất lên sát mặt
Lá đứng giữa trời, vịt đứng giữa trời|ĐÓNG BĂNG THỜI GIAN, lượn quanh bà Tư
TÈO ƠI!!! Mấy đứa nhỏ, con vịt, nón bay qua ống kính|Máy bị tiếng hét THỔI BAY ngược 9 mét
Miệng bà Tư; cả xóm bám cột bay ngang như cờ; mặt Tèo|Ba nhát cắt theo ba tiếng VỀ, ĂN, CƠM
Dừa rụng như mưa, nón bay, vịt bay|Ba góc: sát đất, trên cao, giữa trời
Kim quay tít, máy đo nổ BÙM|Tiến sát rồi bị hất lùi
Vòng sóng lan khắp Xóm Lá|Nhìn từ trên cao, liệng theo vòng sóng
Mấy ngọn núi giật mình|Luồn qua khe núi
Sóng âm phóng từ trái đất tới mặt trăng|Bay theo vào vũ trụ
Chú Cuội giật mình, chạy về|Giật vào mặt rồi lùi theo
Sân hội tan hoang, cái nón rơi chậm|Gần như đứng yên, ù tai
Tèo lí nhí|Tiến chậm tới sát mặt
Cả xóm tung bà Tư lên trời, 1000 ĐIỂM|Bán nguyệt từ dưới lên giữa giấy màu
Bà Tư lãng tai, đưa tay lên tai|Ba nhát giật theo ba câu hỏi
Khăn tuột xuống, lộ cái loa|Xoáy ngược lại, dừng trước miệng loa
Cả xóm lao tới can|Người bay vào ống kính, chậm lại giữa trời
Bà Tư ôm loa cười|Tiến nhẹ
Bình minh, mấy cái nhà phập phồng thở, chữ Z bay|Từ nóc nhà hạ xuống con gà ngủ gật
DẬY! ĂN! SÁNG! Nóc nhà bay hết, cả xóm bật dậy|Miệng loa, rồi qua vai bà Tư nhìn cả xóm
Xóm Dép bên kia sông cũng dậy|Bay trên cao, khung giật theo tiếng "Dạ!"
Tèo ôm máy đo hỏi khán giả|Từ cao hạ xuống ngang mặt
Bà Tư chĩa loa vào khán giả|Loa chụp vào ống kính""".split('\n'); assert len(D)==51,len(D)
o=["# Kịch bản tập 9: Cuộc thi la to nhất xóm","","Hài: cả xóm thi la to, nhưng người la to nhất là bà Tư, người chỉ kêu Tèo về ăn cơm. Tập này **nâng cấp lớn phần giọng**: bảy mức to nhỏ, tiếng hét to hơn lời kể khoảng 10 dB và to hơn tiếng thầm khoảng 15 dB; miệng, chữ, máy đo và máy quay đều chạy theo độ to thật của giọng.","",f"Dài {sum(j['dur'] for j in J):.0f} giây, {len(J)} cảnh.","","| # | Giây | Hình | Máy quay | Lời (mức to) |","|---|---|---|---|---|"]; t=0
for i,(j,c,d,k) in enumerate(zip(J,caps,D,C),1):
    a,b=d.split('|'); g=[(x[4] if len(x)>4 else 'g') for x in k['roi']] if isinstance(k,dict) else k[3]; o.append(f"| {i} | {t:.1f} | {a} | {b} | "+' '.join(f"{x.lstrip('^~*')} ({TO[y]})" for x,y in zip(c,g))+" |"); t+=j['dur']
open('../docs/kich-ban-la-to.md','w').write('\n'.join(o)+'\n')
