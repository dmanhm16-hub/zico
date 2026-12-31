import json,re
J=json.load(open('scenes/doi-nguoi.giong.json')); s=open('scenes/doi-nguoi.js').read()
T=[]
for b in re.split(r'\n // ',s[s.index('const S0=['):s.index('export const film')])[1:]:
    T.append(re.sub(r'^[\d-]+(-\d+)? ','',b.split('\n')[0]) )
H="""Cận mặt ông Sáu 70 tuổi trên xích đu|Máy gắn theo ghế đu
Ông đánh đu bay bổng, hò "Đẩy mạnh nữa đi!"|Góc thấp, rộng, lia theo ghế
Tèo 9 tuổi ngồi uống trà nghiêm trang|Đối xứng, tiến chậm
Tèo hớp trà, nhăn mặt "Trà này nhạt quá"|Ập vào mặt
Hai người trong một khung, dừng hình, khoanh đỏ "?!"|Lùi ra lộ cảnh sau lưng
Băng tua lại một tiếng trước|Vút lên trời, loá trắng
Bà Tư rao chè|Từ khói nồi chè lùi ra
Tèo phóng như bay|Sát đất, lùi trước mặt rồi bị vượt
Tèo thắng két sau lưng ông|Trượt ngang theo
Ông Sáu chống gậy đi chậm, Tèo thập thò phía sau|Từ cây gậy ngước lên
Tèo nhảy choi choi giục|Khung nghiêng, ập dần
Ông Sáu: lưng ông đau|Cận, tiến nhẹ
Tèo khoe đi cái vèo|Giật ngang theo tay
Ông Sáu khoe bay luôn, gậy giơ lên trời|Hạ thấp nhìn lên
Hai người ước đổi được cho nhau|Bốc lên ngọn dừa
Trái dừa mở mắt, cười gian|Ập vào mặt trái dừa
Trái dừa rơi|Rơi cùng trái dừa
CỐP! CỐP! Hai hồn bay ra đổi chỗ|Bay trọn một vòng
Hai người mở mắt|Mí mắt mở, nhìn thẳng từ trên xuống
Thân ông, hồn Tèo: ai dán râu?|Ập vào bộ râu
Thân Tèo, hồn ông: hết đau lưng, nhảy tưng tưng|Hạ thấp nhìn lên
Nhìn nhau: Ớ! Ớ! Ớ!!!|Hất qua hất lại rồi giật ra
ĐỔI… THIỆT… RỒI!!!|Giật lên trời ba nấc
Bàn chân bước thử|Sát đất rồi ngước lên mặt
RỒI ÔNG CHẠY!!!|Bay nửa vòng quanh người chạy
Ông trèo dừa|Từ ngọn cây nhìn xuống
Ông nhảy sông, nước văng lên ống kính|Sát mặt nước
Ông lộn ba vòng|Chạy ngang theo
Nằm cỏ cười|Thẳng từ trên, xoay và lùi lên
Thân ông chạy như con nít|Lùi thấp trước mặt
RẮC! Cái lưng|Giật sát lưng rồi lên mặt
Một bước… nghỉ. Hai bước… nghỉ|Gần như đứng yên
Con ốc sên qua mặt|Sát đất, ngang tầm con ốc
Bi và Na vọt qua, ông xoay như chong chóng|Bị cuốn theo
"Đợi tui với!"|DOLLY-ZOOM
Những câu hồi sáng dội lại|Tiến rất chậm
Bàn tay run trên cây gậy|Siêu cận rồi ngước lên mặt
Một mình trên đường dài|Lùi và lên cao dần
Tiếng chân từ xa chạy tới, chậm lại, đi kế bên|Một cú liền, đổi nét ra xa rồi về gần
Vịn vai|Hai người, tiến nhẹ
"Ông không chạy nữa hả?"|Qua vai
"Chạy thì vui. Mà đi chung… vui hơn."|Cận, nắng chiều
Hai cái lưng, một nhịp bước|Từ gót chân nâng lên
Con xin lỗi. Có gì đâu con|Cận rồi mở ra hai người
Trái dừa khóc rồi cười gian|Tiến vào mặt
CỐP lần nữa, hai hồn về chỗ cũ|Bay vòng ngược
Con là con rồi! Lưng ông đau lại rồi|Hất qua, rồi mở ra
Tèo chạy cái vèo, rồi quay lại|Bám ông Sáu đứng lại một mình
Nắm tay đi|Từ hai bàn tay lùi ra
Một chén chè, hai cái muỗng|Siêu cận chén chè rồi lùi ra
Hết chuyện rồi hả? CHƯA!|Giật lên ngọn dừa
CỐP: bà Tư đổi hồn với con vịt|Lướt ngang
Con vịt gọi "Tèo ơi! Về ăn cơm!"|Hai lần giật vào
Bà Tư đập cánh "QUẠC! QUẠC! QUẠC!"|Rung theo tiếng kêu
Cả xóm hỏi khán giả, trái dừa rơi vào ống kính|Hạ xuống, rồi tối đen""".split('\n'); assert len(H)==len(J)==55,len(H)
N={'K':'Kể','T':'Hồn Tèo','S':'Hồn ông Sáu','B':'Bà Tư','I':'Bi','M':'Na','V':'Bà Tư trong con vịt'}
o=["# Kịch bản tập 10: Đổi người","","Tèo 9 tuổi chê ông Sáu 70 tuổi đi chậm. Một trái dừa rớt trúng đầu cả hai, hai người đổi hồn cho nhau. Ông được chạy nhảy như con nít, còn Tèo mới hiểu vì sao ông đi chậm. **Quy tắc cả phim:** giọng nói, tên và màu chữ đi theo HỒN; dáng người đi theo THÂN.","",f"Dài {sum(j['dur'] for j in J):.0f} giây, {len(J)} cảnh, 1080x1920.","","| # | Giây | Hình | Máy quay | Lời |","|---|---|---|---|---|"]; t=0
for i,(j,d) in enumerate(zip(J,H),1):
    a,b=d.split('|'); o.append(f"| {i} | {t:.1f} | {a} | {b} | "+' '.join(f"**{N[r['v']]}:** {r['s']}" for r in j['loi'])+" |"); t+=j['dur']
open('../docs/kich-ban-doi-nguoi.md','w').write('\n'.join(o)+'\n')
