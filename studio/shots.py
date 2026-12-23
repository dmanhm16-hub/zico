"""[chạy trong thư mục tập] in ra các mốc giây để chụp thử: mode fx = mỗi đồ họa lúc đầy đủ, bg = giữa mỗi cảnh"""
import json,sys
T=json.load(open('build/timeline.json'));E=T['ev'];m=sys.argv[1];o=[]
F=[e for e in E if e['c']in('fx','chapter','title','end')]
for a,b in zip(F,F[1:]+[dict(t=T['dur'])]):
    if m=='fx' and a['c']=='fx' and a['a']:o.append(b['t']-.6)
    if m=='fx' and a['c']in('title','chapter') and (a['c']=='title' or a['a'][0]=='1'):o.append(a['t']+3.6)
    if m=='fx' and a['c']=='end':o.append(a['t']+6)
if m=='bg':
    B=[e for e in E if e['c']in('bg','chapter','title','end')]
    for a,b in zip(B,B[1:]):
        if a['c']=='bg':o.append((a['t']*.35+b['t']*.65))
print(' '.join('%.1f'%x for x in o))
