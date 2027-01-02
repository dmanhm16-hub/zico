# co38.py : cảnh nào đã xuất đủ khung trong out/frames-hd
import json,os,numpy as np
T=np.cumsum([0]+[j['dur'] for j in json.load(open('scenes/ngon-den-nhay-ba-cai.giong.json'))]); H={int(f[:5]) for f in os.listdir('out/frames-hd') if f[:5].isdigit()}
q=[(s+1,sum(i in H for i in range(int(round(T[s]*30)),int(round(T[s+1]*30))))/(int(round(T[s+1]*30))-int(round(T[s]*30)))) for s in range(len(T)-1)]
print('đủ:',','.join(str(s) for s,k in q if k==1),'| dở:',' '.join(f'{s}:{k:.0%}' for s,k in q if 0<k<1),'|',len(H),'khung')
