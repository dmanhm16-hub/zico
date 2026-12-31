# mỗi cụm trong một lượt thu: thời điểm, độ gồng
import sys,re,subprocess; sys.path.insert(0,'/home/user/zico/studio/cong-cu/lam-viec/cu'); import gong; G='/home/user/zico/studio/out/giong/'
from concurrent.futures import ProcessPoolExecutor as X
def f(q):
    n,a,b=q
    try: return n,a,b,gong.g(G+n+'.wav',a,b)
    except Exception as e: return n,a,b,str(e)[:40]
if __name__=='__main__':
    Q=[]
    for z in sys.argv[1:]:
        n,*r=z.split(':'); r=[float(x) for x in r] or [0,999]
        for l in subprocess.run(['python3','/home/user/zico/studio/cong-cu/lam-viec/cu/do.py',G+n+'.wav'],capture_output=True,text=True).stdout.split('\n'):
            m=re.match(r'\s+([\d.]+)-([\d.]+)',l)
            if m and r[0]<=float(m[1])<=r[1]: Q.append((n,float(m[1]),float(m[2])))
    with X(4) as e:
        for r in e.map(f,Q): print(*r)
