# phong36.py <soat.txt> ra.jpg [cảnh,cảnh] : cắt phóng to từng chỗ soat-xuyen báo
import re,subprocess,sys,os
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw
S=set(map(int,sys.argv[3].split(','))) if len(sys.argv)>3 else None; L=[]
for l in open(sys.argv[1]):
    m=re.match(r'LỖI\s+(\d+) \| (.*?) \| .*lúc ([\d.]+)s.*ở ([\d.]+),([\d.]+)',l)
    if m and (not S or int(m[1]) in S): L.append((int(m[1]),m[2],float(m[3]),float(m[4]),float(m[5])))
W,H,N=720,1280,2; P=[L[i::N] for i in range(N)]
def lam(k):
    if not P[k]: return
    f=f'out/_ph{k}.png' if 0 else f'out/_ph{k}.jpg'; subprocess.run(['bash','cong-cu/lam-viec/diem36.sh',','.join(f'{c}:{t}' for c,_,t,_,_ in P[k]),f,'4',str(W),str(H)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
with ThreadPoolExecutor(N) as ex: list(ex.map(lam,range(N)))
C=6; q=300; R=-(-len(L)//C); O=Image.new('RGB',(C*q,R*(q+18))); d=ImageDraw.Draw(O)
im={k:Image.open(f'out/_ph{k}.jpg') for k in range(N) if P[k]}
for i,(c,n,t,x,y) in enumerate(L):
    k,j=i%N,i//N; g=im[k]; cw=g.width/ (4 if len(P[k])>=4 else len(P[k])); rr=-(-len(P[k])//4); ch=g.height/rr; s=cw/W
    X=(j%4)*cw+x*cw; Y=(j//4)*ch+y*ch; r=170*s; b=g.crop((int(X-r),int(Y-r),int(X+r),int(Y+r))).resize((q,q),3); px,py=(i%C)*q,(i//C)*(q+18); O.paste(b,(px,py+18)); d.text((px+2,py+3),f'{c} {t}s {n}'.encode('ascii','ignore').decode(),fill='yellow')
O.save(sys.argv[2],quality=88); print(O.size)
