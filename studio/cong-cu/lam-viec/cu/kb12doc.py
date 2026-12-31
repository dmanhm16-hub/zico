import json,re
J=json.load(open('scenes/de-mai.giong.json')); s=open('scenes/de-mai.js').read()
H=[d.strip() for _,d in re.findall(r'^\s*// (\d+) (.+)$',s,re.M)]
n=[int(a) for a,_ in re.findall(r'^\s*// (\d+) (.+)$',s,re.M)]
assert n==list(range(1,58))==list(range(1,len(J)+1)),n
N={'K':'Kể','T':'Tèo','B':'Bà Tư','S':'Ông Sáu','I':'Bi','R':'Con gà','L':'Ngày Mai'}
o=["# Kịch bản tập 12: Để mai!","","Bà Tư nhờ lợp mái, ông Sáu rủ đi câu, Bi nhờ sửa diều, Tèo đều nói \"Để mai!\". Ngày Mai nghe hoài nên giận, không thèm tới: ngày thứ bảy lặp lại một trăm lần. Tèo chơi chán chê, rồi nhận ra cả xóm vẫn đang đợi cái ngày mai của mình. Tèo làm hết trong một ngày, và tờ lịch chịu rớt.","","**Hạt nối đầu với cuối:** hai chữ \"để mai\", cái vỏ chuối, và cú té của ông Sáu (đầu phim) với cú té của Tèo (cuối phim) cùng một góc máy.","","**Cú lật cuối:** vỏ chuối đó là của ông Sáu, ông cũng \"tính để mai mới lượm\". Còn con vịt thì nhớ hết, nó vạch đủ một trăm nét sau hè.","",f"Dài {sum(j['dur'] for j in J):.0f} giây, {len(J)} cảnh, 1080x1920.","","| # | Giây | Hình và máy quay | Lời |","|---|---|---|---|"]; t=0
for i,(j,d) in enumerate(zip(J,H),1):
    o.append(f"| {i} | {t:.1f} | {d[0].upper()+d[1:]} | "+' '.join(f"**{N[r['v']]}:** {r['s'].lstrip('^~*')}" for r in j['loi'])+" |"); t+=j['dur']
open('../docs/kich-ban-de-mai.md','w').write('\n'.join(o)+'\n')
