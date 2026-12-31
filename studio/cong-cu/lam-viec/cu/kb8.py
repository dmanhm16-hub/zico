import re,json
s=open('scenes/ca-sau.js').read(); s=s[s.index('export const film'):]; J=json.load(open('scenes/ca-sau.giong.json'))
caps=[re.findall(r"'((?:[^'\\]|\\.)*)'",c) for c in re.findall(r"\{ dur:[^\n]*? cap:\[(.*?)\], build",s)]; assert len(caps)==len(J)==41,len(caps)
D="""Con muỗi ngáp trên bảng "XÓM LÁ", bụng réo "ỌT ỌT…"|Cần cẩu từ sát đất vọt lên nóc cổng
Muỗi bay qua cổng, sào đồ, nồi chè bốc khói, tới mặt Tèo|MỘT CÚ BAY LIỀN 8 giây đuổi sau lưng con muỗi, nghiêng cánh khi lượn
Vòi chích vào mũi, bụng muỗi phồng đỏ|Cận cực gần, giật máy đúng tiếng "Chích!"
Tèo nhắm tịt mắt rồi nhảy dựng, mũi sưng đỏ|Từ cận mặt giật lùi hết cỡ, khung nghiêng
Tèo ôm mũi khóc, phía sau Tí thò đầu lên hàng rào|Trượt ngang, kéo nét từ Tèo sang Tí
Tí nghe lỏm, mắt sáng rỡ|Lao thẳng vào mặt Tí, rồi vút sang cảnh sau
Tí chạy đi kể Mận, bong bóng "mũi sưng"|Máy lùi trước người chạy, vòng cung quanh hai đứa, vút
Mận kể cô Ba ở sạp trái cây, bong bóng "chó"|Trườn sát đất sau rổ cà chua, dưa hấu rồi nhô lên
Cô Ba kể thầy Tâm, bong bóng "trâu"|Máy nằm sát đất ngước lên, vừa bò vừa xoáy
Thầy Tâm kể bà Tư|Bò tới rất chậm, khung nghiêng dần cho hồi hộp
Bà Tư há hốc, rớt cái vá, hàm cá sấu ngậm kín màn hình|DOLLY-ZOOM: mặt đứng yên, cả con đường phình ra
Hàm cá sấu mở ra: cả xóm nhìn từ trên cao, bong bóng "CÁ SẤU!" nổi khắp nơi|Bay vút lên trời, xoáy
Cả xóm chạy ào tới|Máy nằm giữa đường, đoàn người phóng qua đầu ống kính
Cô Ba vác chảo, bà Tư vác chổi, thầy Tâm cầm sách "CÁCH BẮT CÁ SẤU"|Chạy song song, một cú lướt qua ba người
Tèo mũi sưng chen vào hỏi|Máy lùi trước đoàn chạy, rung tay
Ông Sáu vừa chạy vừa trả lời|Qua vai Tèo, rồi ghé sát mặt ông Sáu
Tèo thương Tèo, xin đi theo|MÁY GẮN VÀO NGƯỜI: mặt đứng yên, thế giới lắc
Cả đoàn đông cứng giữa bước chạy, thẻ tên "TÈO, chưa bị ai nuốt"|ĐÓNG BĂNG THỜI GIAN, bay trọn một vòng rồi sà vào mặt Tèo
Mấy người liếc cái mũi, dấu "?" nảy lên|Từ sát cái mũi vọt lùi ra
Tèo soi mặt vào đáy chảo bóng, nhún vai|Nhìn từ trong cái chảo ra, ống kính mắt cá
Cả xóm ra bờ sông|Bay qua đầu mọi người ra giữa sông rồi quay ngược lại
Tèo cũng gọi Tèo|Ống kính dài sát mặt nước, trượt dọc hàng người
Hai con mắt nổi lên|Là là mặt nước, lách lau sậy bò tới
Cả xóm hét|Quất ngang từng khuôn mặt rồi giật lùi
Cả xóm nhảy xuống sông|Thời gian chậm lại giữa trời, máy vòng sát mặt nước
"BỤP! BỐP! BÉP!"|Ba góc máy cho ba cú đập, rung máy
Khúc gỗ với hai con ếch, "ỘP!"|Cần cẩu xoáy từ trên cao xuống sát hai con ếch
Bà Tư khóc, Tèo đứng ngay bên cạnh|Bán nguyệt chậm quanh bà Tư, lộ dần ra Tèo
Tèo khóc theo, bốn chén chè nảy ra từng cái|Tiến chậm, rồi lùi ra thấy cả xóm khựng lại
Từng người quay đầu lại|Trượt dọc hàng người
Tèo lấy hơi, mũi phồng to, "HẮT XÌ!", mũi xẹp|Dolly-zoom vào mũi, rồi máy bị thổi bay ngược
Vòng mặt cả xóm chụm xuống|Góc nhìn của Tèo, nằm ngửa nhìn lên
Tèo ngơ ngác|Từ trên cao hạ xuống ngang mặt
Ông Sáu hỏi chuyện|Qua vai Tèo, tiến chậm
Bà Tư chỉ thầy Tâm, thầy Tâm chỉ cô Ba, cô Ba chỉ Mận, Mận chỉ Tí, Tí chỉ con muỗi|Máy đứng giữa vòng người, vút theo từng ngón tay
Cả xóm nhìn con muỗi, con muỗi nhìn lại|Từ sau lưng muỗi, kéo nét, vòng ra trước mặt nó
Ba cặp kể chuyện, ai cũng hỏi "THIỆT HÔNG?"|Một cú trượt ngang qua ba cặp
Con kiến bò tới chân ông Sáu, ông Sáu nhảy dựng|Bò sát đất theo con kiến rồi giật lùi, ngước lên
Bà Tư nghe lỏm, bong bóng "voi"|Vọt qua đầu ông Sáu, qua hàng rào, đáp trước mặt bà Tư
Tin đồn lại nổi khắp xóm, "VOI!"|Bay vút lên trời, xoáy ngược chiều lần trước
Con muỗi dặn khán giả, cả xóm vẫy tay phía sau|Muỗi bay sát vào ống kính""".split('\n'); assert len(D)==41,len(D)
o=["# Kịch bản tập 8: Cá sấu nuốt Tèo?!","","Hài về tin đồn: muỗi cắn Tèo, chuyện truyền qua năm người thì thành cá sấu nuốt Tèo. Tập này **nâng cấp lớn phần máy quay**: mỗi cảnh một ý đồ máy riêng, dùng thư viện `studio/src/may-quay.js`.","",f"Dài {sum(j['dur'] for j in J):.0f} giây, {len(J)} cảnh.","","| # | Giây | Hình | Máy quay | Lời |","|---|---|---|---|---|"]; t=0
for i,(j,c,d) in enumerate(zip(J,caps,D),1): a,b=d.split('|'); o.append(f"| {i} | {t:.1f} | {a} | {b} | {' '.join(c)} |"); t+=j['dur']
open('../docs/kich-ban-ca-sau.md','w').write('\n'.join(o)+'\n')
