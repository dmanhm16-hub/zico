import sys; sys.path.insert(0,'/home/user/zico/studio/cong-cu/lam-viec/cu'); import trong,json,re,numpy as np
from concurrent.futures import ProcessPoolExecutor as X
S='/home/user/zico/studio/cong-cu/lam-viec/cu/'; O='/home/user/zico/studio/out/audio.wav'; J=json.load(open('/home/user/zico/studio/scenes/la-to.giong.json')); T=np.cumsum([0]+[j['dur'] for j in J]); C=json.load(open('/home/user/zico/studio/scenes/la-to.cat.json'))
s=open('/home/user/zico/studio/scenes/la-to.js').read(); s=s[s.index('export const film'):]; caps=[re.findall(r"'((?:[^'\\]|\\.)*)'",c) for c in re.findall(r"\{ dur:[^\n]*? cap:\[(.*?)\], build",s)]
def f(q):
    n,i=q; a,b=J[n-1]['at'][i]; c=C[n-1]; k=c['roi'][i][4] if isinstance(c,dict) and len(c['roi'][i])>4 else 'g' if isinstance(c,dict) else c[3][i]
    try: r=[trong.do(p,T[n-1]+a,T[n-1]+b) for p in(S+'audio-cu.wav',O)]
    except Exception as e: return n,i,k,None
    return n,i,k,[tuple(float(x[z]) for z in('hnr','shim','cpps')) for x in r]
if __name__=='__main__':
    Q=[(n+1,i) for n,j in enumerate(J) for i in range(len(j['at']))]
    with X(4) as e: R=list(e.map(f,Q,chunksize=4))
    print('loi',[r[:2] for r in R if not r[3]]); R=[r for r in R if r[3]]; L={}
    for n,i,k,r in R: L.setdefault(k,[]).append(r)
    for k,v in L.items(): v=np.array(v); print(k,len(v),'truoc',np.median(v[:,0],0).round(1),'sau',np.median(v[:,1],0).round(1))
    print('kem nhat:'); [print(n,i,k,caps[n-1][min(i,len(caps[n-1])-1)][:28],r) for n,i,k,r in sorted(R,key=lambda r:r[3][1][0]-.3*r[3][1][1])[:22]]
