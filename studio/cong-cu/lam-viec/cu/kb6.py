import re,json
s=open('scenes/vit-so-chuong.js').read(); s=s[s.index('export const film'):]; J=json.load(open('scenes/vit-so-chuong.giong.json'))
caps=[re.findall(r"'((?:[^'\\]|\\.)*)'",c) for c in re.findall(r"\{ dur:[^\n]*? cap:\[(.*?)\], build",s)]; assert len(caps)==len(J)==39,len(caps)
D="""Cận cái loa phóng thanh, máy hạ xuống cổng chợ đông vui
Bà Tư xách lồng vịt đi vào chợ, thẻ tên kiểu tường thuật bóng đá
Cận con vịt nheo mắt nhìn hai bên như cao bồi
Nắp lồng bật tung, vịt nhảy ra, lông bay, "CẠP!"
Đối đầu: cả chợ dàn hàng, vịt đứng trước ngoái lại cười, bảng tỉ số rơi xuống
Tèo chạy tới phóng người chụp, vịt nhảy né
"HỤT!" Tèo ôm rổ cà chua, cà chua dính mặt, vịt đứng cười
Tí quay lưới trên đầu rồi quăng thẳng vào ống kính
Lia nhanh từ Tí đang nhảy mừng sang thầy Tâm trong lưới, "HỤT!"
Ông Sáu quay nón như quay chong chóng rồi úp xuống con vịt trên thùng gỗ
Nhấc nón lên: trái dưa hấu. Vịt thò mặt vào khung cười, "HỤT!"
Vịt chạy trên trái dưa lăn, dưa tông sạp trứng, "RẦM!"
Nhìn từ dưới lên: trứng bay đầy trời, vịt bay ngang
Cô Ba đỡ trái một, trái hai, trái ba chồng lên nhau
Trái thứ tư vỡ trên đầu cô Ba, mặt không cảm xúc, "BỘP!"
Cả chợ nổi nóng rồi rượt thẳng vào ống kính
Từ trên cao: vịt quẹo trái, cả đám quẹo theo
Vịt trượt thắng gấp trước vũng bùn, "KÉTTT!"
Cả chợ lao vào vũng bùn, bùn văng kín ống kính; bùn trôi đi: cả đám ngồi trong bùn, chân Tí chổng lên trời, vịt đứng trên đầu thầy Tâm
Mận giơ thẻ vàng, vẽ khung màn hình bằng tay
Băng quay chậm, vòng đỏ khoanh cọng rơm trong mỏ vịt
Cả nhóm lấm bùn ngơ ngác rồi giật mình
Vịt chạy ra khỏi chợ, bóng nghĩ hiện ổ trứng
Rượt nhau qua cầu tre
Rượt nhau qua ruộng lúa, vịt vừa chạy vừa nhảy
Vịt chui vào bụi chuối, cả nhóm đứng sững
Cả nhóm cùng đưa ngón tay lên miệng
Vạch tàu lá: vịt mẹ bên ổ mười trứng
Cả nhóm cúi nhìn, trứng lắc và nứt
Ba bé vịt lần lượt bật ra khỏi trứng, đánh số một, hai, ba
Mười bé xếp hàng, cả xóm reo
Bà Tư ôm vịt, rơi một giọt nước mắt vui
Bà lật tấm bảng "BÁN VỊT" thành "KHỎI BÁN!"
Nhà của vịt: vịt mẹ ngồi ổ, mười bé vây quanh
Bảng chung cuộc nhảy từ 1 tới 11 theo từng bé vịt xuất hiện
Xóm Lá 0 điểm, cả nhóm xụ mặt rồi cười xoà
Sáng hôm sau: đàn vịt đi uốn lượn qua chợ
Vịt mẹ đếm con, chỉ có chín bé, dấu "?" ở chỗ trống
Ông Sáu giở nón: bé thứ mười ngồi trên đầu, phóng ra. "HIỆP HAI BẮT ĐẦU!", khung hình đứng lại""".split('\n'); assert len(D)==39,len(D)
o=["# Kịch bản tập 6: Vịt sổng chuồng","","Hài hành động ban ngày, người kể đóng vai **bình luận viên** tường thuật trực tiếp một trận đấu: Xóm Lá gặp Vịt. Khác các tập trước: không có bí ẩn ma quái, có bảng tỉ số, thẻ tên cầu thủ, băng quay chậm, trọng tài.","",f"Dài {sum(j['dur'] for j in J):.0f} giây, {len(J)} cảnh.","","| # | Giây | Hình | Lời |","|---|---|---|---|"]; t=0
for i,(j,c,d) in enumerate(zip(J,caps,D),1): o.append(f"| {i} | {t:.1f} | {d} | {' '.join(c)} |"); t+=j['dur']
open('../docs/kich-ban-vit-so-chuong.md','w').write('\n'.join(o)+'\n')
