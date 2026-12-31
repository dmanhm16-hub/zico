import re,json
s=open('scenes/khoanh-do.js').read(); s=s[s.index('export const film'):]; J=json.load(open('scenes/khoanh-do.giong.json'))
caps=[re.findall(r"'((?:[^'\\]|\\.)*)'",c) for c in re.findall(r"\{ dur:[^\n]*?cap:\[(.*?)\], (?:card|build)",s)]; assert len(caps)==len(J)==48,len(caps)
D="""Từ trên cao hạ xuống cả xóm vẫy tay dưới dây đèn lồng
Mận, Tí, Tèo lần lượt giơ bảng số 3, 2, 1, mỗi tiếng một góc máy
Cả xóm nhảy cẫng, pháo hoa nổ đầy trời, giấy màu bay
Đồng hồ chỉ mười hai giờ, lùi ra thấy Tí ngạc nhiên nhìn ra cửa
Cánh cửa rung, ba chữ "CỐC!" nổ kiểu truyện tranh
Tí bật cửa chạy ra bậc thềm, nhìn trái nhìn phải
Cuốn lịch đỏ đung đưa trên cột cửa, Tí ló mặt cười
Các tờ lịch lật nhanh rồi dừng ở mùng năm, vòng đỏ tự hiện
Tí giơ cuốn lịch chạy qua hai hàng nhà, ai cũng cầm một cuốn
Lia ngang ba người: 12 tháng Ba, 14 tháng Hai, 25 tháng Sáu
Cả xóm chạy tới quây quanh cái bàn
Tèo nhảy lên, bóng nghĩ con diều hiện ra
Ông Sáu gãi râu, bóng nghĩ cuốn sổ nợ, hai người bên cạnh hết hồn
Bà Tư cười, bóng nghĩ chén chè bốc khói
Cả xóm cãi nhau, ba bóng chữ nhảy loạn trên đầu
Mận xách đèn cúi xuống, phía sau vẫn đang cãi
Cận dấu dép rồi tới cái lỗ tròn
Mận tròn mắt, Tí và Tèo gãi cằm suy nghĩ
Tí cầm kính lúp dẫn đầu, Mận xách đèn, Tèo rón rén
Nhìn từ sau lưng ba đứa: căn nhà nhỏ sáng đèn
Nhìn qua đầu ba đứa nhỏ vào trong nhà
Cận bàn tay cầm bút đỏ khoanh ngày 12 rồi ngày 20
Trượt qua từng tờ giấy rồi lùi ra thấy cả vách tên và ngày
Tèo nhăn mũi, hai đứa kia chưa hay
Tèo hắt xì làm cả ba văng ra, rồi thụp xuống dưới cửa sổ
Ông cụ cầm đèn quay lại, đẩy kính, cười
Hồi tưởng: ông Năm đội mũ đưa thư đi giữa xóm, giơ lá thư
Tí ôm cuốn lịch ngước hỏi
Ông xoa đầu Tí, Tí ngạc nhiên rồi cười
Hồi tưởng: ông Năm trẻ trao giấy khai sinh cho người mẹ bế con
Hồi tưởng: người lớn gánh gồng qua lại, Tí đứng một mình ở giữa
Ông chống gậy, túi đầy lịch, đi trong đêm có pháo hoa (gậy là "chân" thứ ba)
Ông treo lịch lên cửa, quay lại cười
Mận dò tên trên vách, dừng ở tờ "ông Năm ?"
Mận ngước hỏi
Ông cúi đầu, máy tiến chậm
Hồi tưởng: đứa bé ôm bọc đồ nhìn mẹ con nhà khác đi qua, máy lùi xa
Tay người ta viết "1 / 1" rồi đóng dấu
Ba đứa nhìn nhau, Mận giơ cuốn lịch ngày 1, cả ba nhảy lên
Nắng sớm, ông uống trà, giật mình nhìn cửa
Lặp lại cảnh 5, lần này dưới khe cửa có cả đám chân
Ông mở cửa, Tèo ló đầu khỏi cái lu cười trộm
Lịch lật tới ngày 1, vòng đỏ và ba trái tim hiện ra
Cả xóm chạy ùa vào vây quanh ông, giấy màu bay
Bánh kem, ông thổi nến, khói bay lên
Cả xóm chụp hình chung, đèn máy ảnh loé
Tờ "ông Năm ?" đổi thành 1/1, ông ôm Mận và Tí
Ông cầm lịch, bốn đứa nhỏ vẫy chào người xem""".split('\n'); assert len(D)==48,len(D)
SEC={1:'Đêm giao thừa',11:'Cả xóm đoán',16:'Ba thám tử',27:'Ông Năm đưa thư',34:'Cuốn lịch còn thiếu',40:'Sinh nhật đầu tiên'}
T=sum(j['dur'] for j in J); o=f"""# Kịch bản phân cảnh: Ngày bị khoanh đỏ

48 cảnh · {T:.1f} giây · khung dọc 720×1280 · đăng dịp Tết Dương lịch 1/1. Mốc giây lấy từ `studio/scenes/khoanh-do.giong.json`.

**Ý chính:** đêm giao thừa, nhà nào ở Xóm Lá cũng được treo tặng một cuốn lịch có một ngày khoanh đỏ. Cả xóm đoán đủ kiểu, hoá ra đó là sinh nhật từng người. Người treo là ông Năm đưa thư, người duy nhất không biết mình sinh ngày nào.

**Không khí:** vui từ giây đầu (đếm ngược, pháo hoa, đèn lồng), không mở bằng cảnh u ám. Chỉ chùng xuống khoảng 20 giây ở phần ông Năm rồi vỡ oà.

**Đầu mối gài trước:** lỗ tròn cạnh dấu dép là đầu gậy (cảnh 17, giải ở cảnh 32); vách tên có cả ngày của từng người (cảnh 23); tờ của ông Năm chỉ có dấu hỏi (cảnh 34).

**Lặp có đổi:** ba tiếng gõ cửa ban đêm (cảnh 5) và sáng mùng một (cảnh 41); "Không có ai" (cảnh 6 và 42).
"""
t=0
for i,(c,j,d) in enumerate(zip(caps,J,D),1):
    if i in SEC: o+=f"\n## {SEC[i]}\n\n| Cảnh | Giây | Lời đọc | Hình ảnh |\n|---|---|---|---|\n"
    o+=f"| {i} | {t:.1f}–{t+j['dur']:.1f} | {' '.join(c)} | {d} |\n"; t+=j['dur']
open('../docs/kich-ban-khoanh-do.md','w').write(o)
open('../docs/dang-tiktok-tap-5.md','w').write("""# Đăng TikTok: tập 5 (Tết Dương lịch 1/1)

Ảnh bìa: `studio/scenes/khoanh-do-bia.js` (hình nền) + `studio/bia.mjs` (chữ). Nên đăng tối 31/12 hoặc sáng 1/1.

## Tập 5: Ngày bị khoanh đỏ

**Tiêu đề**
1. **Đêm giao thừa, cả xóm nhận được cuốn lịch có một ngày bị khoanh đỏ… 🎆** (nên dùng)
2. Ai đã gõ cửa từng nhà lúc 12 giờ đêm giao thừa? 🚪
3. Cả xóm đoán đủ kiểu, không ai đoán trúng ngày bị khoanh đỏ

**Mô tả**
Đêm giao thừa, nhà nào ở Xóm Lá cũng nghe cốc, cốc, cốc. Mở cửa ra chỉ có một cuốn lịch mới, khoanh đỏ đúng một ngày.
Tèo đoán ngày nghỉ học, ông Sáu đoán ngày trả nợ, bà Tư đoán ngày ăn chè 😂
Xem hết mới biết đó là ngày gì 🎂 Chúc mừng năm mới cả nhà!
(Truyện hư cấu)

#kechuyen #hoathinh3d #xomla #tetduonglich #chucmungnammoi

**Bình luận ghim**
Nhà bạn có ai sinh ngày 1/1 không? Nhắn một câu chúc mừng sinh nhật ở đây nhé 🎂👇
""")
f='../.claude/skills/phim-hoat-hinh-3d/SKILL.md'; k=open(f).read().rstrip('\n')
k+="""

## Chủ đề và không khí (yêu cầu của chủ kênh)
- Đừng mặc định mở đầu u ám. Tập 5 trở đi: mở bằng việc vui, lạ hoặc buồn cười, đêm vẫn phải sáng và nhiều màu.
- Từ tập 6: tự chọn chủ đề, KHÔNG theo khuôn "tưởng ma, hoá ra người tốt". Đổi cả thể loại, bối cảnh và cách kể, nhưng chất lượng phải bằng hoặc hơn tập trước.
- Có sẵn cho cảnh vui trong `scenes/khoanh-do.js`: `hoi` (sân đêm hội có đèn lồng), `denDay`, `phao` (pháo hoa), `giayMau`, `dayCo`, `banhKem`, `mayNghi` (bóng nghĩ có hình vẽ), `no` (chữ nổ kiểu truyện tranh), `lich` (lịch bloc lật tờ, tự khoanh đỏ), `kinhLup`, `phong` (buồng gỗ ngày/đêm, cửa và cửa sổ), `nhaCua` (nhà có cửa mở được), `ong`/`tui` (ông Năm đưa thư).
- `nen.json` có thêm: `nhun` (đệm nhún nhảy: [từ, tới, hợp âm "F2,A3,C4,F4 ...", nhịp, mức]), `phao`, `go` (gõ cửa), `po` (bóng nghĩ bật ra), `chuong` (lấp lánh).
- Cảnh trong nhà có đèn cách mặt dưới 1,5 đơn vị rất dễ cháy sáng: giữ cường độ dưới 3 và `bloom` dưới .08.
"""
open(f,'w').write(k)
