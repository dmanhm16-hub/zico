import sys; sys.path.insert(0,'/home/user/zico/studio/cong-cu/lam-viec/cu'); import trong,json,numpy as np,subprocess
from concurrent.futures import ProcessPoolExecutor as X
S='/home/user/zico/studio/cong-cu/lam-viec/cu/'; O='/home/user/zico/studio/out/am-thanh.wav'; J=json.load(open('/home/user/zico/studio/scenes/la-to.giong.json')); T=np.cumsum([0]+[j['dur'] for j in J])
Q=[(8,0),(11,0),(14,0),(17,0),(20,0),(32,0),(32,1),(33,0),(33,1),(33,2),(48,0),(48,1),(48,2),(34,0),(35,1),(42,0),(43,3),(2,1),(24,0),(51,1),(1,0),(3,0)]
def f(q): n,i=q; a,b=J[n-1]['at'][i]; a,b=T[n-1]+a,T[n-1]+min(b,a+1.4); r=[trong.do(p,a,b) for p in(S+'am-thanh-cu.wav',O)]; return n,i,[(float(x['hnr']),float(x['shim'])) for x in r]
if __name__=='__main__':
    with X(3) as e:
        for n,i,r in e.map(f,Q): print(f'canh {n}.{i}  truoc trong {r[0][0]:5} re {r[0][1]:5}  | sau trong {r[1][0]:5} re {r[1][1]:5}')
