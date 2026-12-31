import json,re
J=json.load(open('scenes/bi-teo.giong.json')); s=open('scenes/bi-teo.js').read()
H=[d.strip() for _,d in re.findall(r'^\s*// (\d+) (.+)$',s,re.M)]
n=[int(a) for a,_ in re.findall(r'^\s*// (\d+) (.+)$',s,re.M)]
assert n==list(range(1,54))==list(range(1,len(J)+1)),n
N={'K':'Kể','T':'Tèo','B':'Bà Tư','U':'Kiến Út','C':'Cả bầy kiến','G':'Bà Tư khổng lồ','X':'Tèo khổng lồ'}
o=["# Kịch bản tập 11: Tèo bị teo","","Tèo ăn cơm rơi vãi khắp nơi, bà Tư nhắc thì búng hạt cơm đi: \"Có một hạt à!\". Ngủ trưa dậy, Tèo bị teo nhỏ bằng hạt cơm. Tèo gặp bầy kiến đang khiêng đúng hạt cơm đó về cho cả nhà, đi chung, bị con quái vật (gà con) rượt, rồi được chia phần trong tổ. Lớn lại rồi, chén của Tèo sạch bóng.","","**Hạt nối đầu với cuối:** một hạt cơm, câu \"Có một … à!\", và cú búng tay.","",f"Dài {sum(j['dur'] for j in J):.0f} giây, {len(J)} cảnh, 1080x1920.","","| # | Giây | Hình và máy quay | Lời |","|---|---|---|---|"]; t=0
for i,(j,d) in enumerate(zip(J,H),1):
    o.append(f"| {i} | {t:.1f} | {d[0].upper()+d[1:]} | "+' '.join(f"**{N[r['v']]}:** {r['s'].lstrip('^~*')}" for r in j['loi'])+" |"); t+=j['dur']
open('../docs/kich-ban-bi-teo.md','w').write('\n'.join(o)+'\n')
