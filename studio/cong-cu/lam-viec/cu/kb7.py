import re,json
s=open('scenes/con-dieu.js').read(); s=s[s.index('export const film'):]; J=json.load(open('scenes/con-dieu.giong.json'))
caps=[re.findall(r"'((?:[^'\\]|\\.)*)'",c) for c in re.findall(r"\{ dur:[^\n]*? cap:\[(.*?)\], build",s)]; assert len(caps)==len(J)==41,len(caps)
D="""Chiều đầy gió, máy tiến vào cổng "XÓM LÁ", cả xóm vẫy tay, vịt đi trước
Cả nhóm nhìn nhau, dấu "?" nảy lên, rồi cùng nhún vai
Lá rụng xuống chôn ông Sáu tới râu
Cô Ba khoe cái bánh gói lá to tướng, Tèo há miệng thèm
Thầy Tâm lật sách, một cuốn rơi trúng đầu
Tèo ngước lên, máy ngước theo lên trời: đàn cò bay qua thành hình chữ V, hai con sượt sát ống kính, rồi máy hạ xuống Tèo chỉ tay
Con diều phồng to dần theo từng nhịp, máy lùi ra mới đủ khung
Diều đứng cạnh nhà, vạch đo cao bằng nhau, "BẰNG NHAU!"
Tèo chạy kéo dây, gió thổi, diều bốc lên
Chân Tèo rời mặt đất
Ông Sáu chạy vào nắm chân Tèo, khựng một nhịp, rồi bay luôn
Cô Ba nắm chân ông Sáu, cũng bay luôn
Thầy Tâm, Tí, Mận, bà Tư lần lượt bị kéo lên thành một chuỗi người
Vịt đập cánh theo bà Tư, "CẠP!"
Vượt qua ngọn dừa, thước đo độ cao chạy số
Bay ngang đàn cò, mấy con cò trố mắt nhìn
Từ dưới nhìn lên: chuỗi người chui vào mây, màn hình trắng xoá
Lia dọc chuỗi người, ai cũng nhắm tịt mắt
Cận Tèo hé mắt, ánh xanh hắt lên mặt
Tèo la to, cả xóm cùng nhìn xuống
Từ trên cao: cây cầu tre, nét sáng chạy dọc cầu
Bay dọc con đường làng, nét sáng chạy theo đường
Các con rạch sáng lên thành gân lá
Mây tách ra: cả xóm là một chiếc lá giữa dòng sông, đàn cò bay qua
Cận ông Sáu cười chảy nước mắt
Cảnh rộng, gió ngưng: diều xẹp, mặt diều đổi sang lo lắng
Tất cả đứng yên giữa trời, chớp mắt, dấu "?"
Cả chuỗi rớt vụt khỏi khung, chiếc nón ở lại một nhịp rồi rớt theo
Từ trên nhìn xuống: cả xóm xoè tay chân la hét, xóm lá to dần
Cận con vịt hét "CẠPPP!"
Tèo ra lệnh, ông Sáu bung nón lá thành dù, "BỤP!"
Bà Tư bung khăn rằn thành dù
Cô Ba dùng tàu lá, thầy Tâm dùng cuốn sách, Tí dùng cái mẹt, Mận dùng nón
Trời chiều vàng, cả xóm đung đưa bay xuống giữa lá rơi
Rớt trúng cây rơm, "PHỤP!", ba đôi chân chổng ngược
Từng cái đầu chui ra khỏi rơm, vịt đứng trên ngọn cọc
Máy ngước lên: một con cò đứng trên đầu thầy Tâm, "DƯ!"
Chiếc lá to rơi xuống gắn trên cổng xóm
Tèo thắc mắc, ông Sáu gãi đầu
Mây tách ra: xóm bên cạnh hình chiếc dép
Cả xóm nhìn thẳng vào ống kính hỏi, chữ "QUÊ BẠN TÊN GÌ?\"""".split('\n'); assert len(D)==41,len(D)
o=["# Kịch bản tập 7: Con diều to nhất xóm","","Phiêu lưu trên trời, kể vì sao xóm tên là **Xóm Lá**. Khác các tập trước: máy quay đi theo chiều dọc từ mặt đất lên mây, có thước đo độ cao, bản đồ xóm nhìn từ trên cao với nét sáng chạy theo cầu, đường, rạch.","",f"Dài {sum(j['dur'] for j in J):.0f} giây, {len(J)} cảnh.","","| # | Giây | Hình | Lời |","|---|---|---|---|"]; t=0
for i,(j,c,d) in enumerate(zip(J,caps,D),1): o.append(f"| {i} | {t:.1f} | {d} | {' '.join(c)} |"); t+=j['dur']
open('../docs/kich-ban-con-dieu.md','w').write('\n'.join(o)+'\n')
