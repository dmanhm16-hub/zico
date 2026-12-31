import json,re
J=json.load(open('scenes/cho-noi.giong.json')); s=open('scenes/cho-noi.js').read()
M=re.findall(r'^\s*// (\d+) (.+)$',s,re.M); H=[d.strip() for _,d in M]; n=[int(a) for a,_ in M]
assert n==list(range(1,56)),n
N={'K':'Kể','T':'Tèo','B':'Bà Tư','S':'Ông Sáu','I':'Bi','Y':'Cô Bảy','X':'Vịt'}
o=["# Kịch bản tập 13: Lỡ bán ông Sáu!","","Ở chợ nổi miền Tây, muốn bán gì thì treo cái đó lên cây sào. Tàu lá dừa treo trên sào nghĩa là bán luôn chiếc ghe. Tèo không biết, nên \"Dạ, bán hết luôn!\", và chiếc ghe bị kéo đi khi ông Sáu còn ngủ bên trong. Rượt theo xong Tèo mới biết: tàu lá đó do chính ông Sáu treo, ông tính bán ghe mua xe đạp cho Tèo đi học.","","**Hạt nối đầu với cuối:** tàu lá dừa, mấy cái vạch đo chiều cao trên cây sào, luật \"treo gì bán nấy\" (Tèo tự treo mình), và cái quần phơi của bà Tư đầu phim với cái quần của ông Sáu cuối phim.","","**Kiểm chứng:** cây bẹo ở chợ nổi treo món hàng muốn bán, quần áo phơi thì không bán, và tàu lá dừa treo trên sào báo bán chính chiếc ghe là tập tục có thật ở chợ nổi miền Tây. Nhân vật và câu chuyện là hư cấu.","","| Cảnh | Giây | Hình và máy | Lời |","|---|---|---|---|"]
t=0
for i,(j,d) in enumerate(zip(J,H),1):
    o.append(f"| {i} | {t:.1f} | {d[0].upper()+d[1:]} | "+' '.join(f"**{N[r['v']]}:** {r['s'].lstrip('^~*')}" for r in j['loi'])+" |"); t+=j['dur']
open('../docs/kich-ban-cho-noi.md','w').write('\n'.join(o)+'\n'); print(t)
