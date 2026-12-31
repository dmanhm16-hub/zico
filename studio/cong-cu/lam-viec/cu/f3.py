S='/home/user/zico/studio/cong-cu/lam-viec/cu/'; exec(open(S+'sua.py').read())
import re
s=open('/home/user/zico/studio/scenes/chen-com.js').read(); MB=float(re.search(r'MB=([0-9.]+)',s).group(1)); print(MB)
q=open(S+'bc-2.js').read(); i=q.index('Z[8]='); j=q.index('Z[9]='); z=q[i:j].replace('.735',f'{MB:.3f}'.replace('0.','.')); q=q[:i]+z+q[j:]
q=q.replace("s=ongT(sc,.98,1.55,PI+.42)","s=ongT(sc,.74,1.30,PI+.36)",1).replace("{w:1.4,h:.60}),q=CUC(sc,.10,.65,.25","{w:1.8,h:.50}),q=CUC(sc,.10,.55,.25",1).replace("mix(.625,.03,u*u)","mix(.525,.03,u*u)",1).replace("mix(1.12,.55,k),1.05,v)","mix(1.02,.50,k),1.05,v)",1).replace("mix(.86,.30,k),.92,v)","mix(.74,.28,k),.92,v)",1)
open(S+'bc-2.js','w').write(q)
