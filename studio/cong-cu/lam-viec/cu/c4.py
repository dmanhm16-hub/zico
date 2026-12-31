import cv2,numpy as np,json
def fr(t): c=cv2.VideoCapture('in.mp4'); c.set(0,t*1000); return c.read()[1]
def crop(a,H=640):
    t,x,y,w,h=a; f=fr(t)[y:y+h,x:x+w]; f=cv2.resize(f,(int(w*H/h),H),interpolation=2); f=np.clip(255*(f/255.)**.55,0,255).astype(np.uint8); cv2.putText(f,f'{t}s',(5,20),0,.6,(0,255,255),2); return f
def sh(n,L,H=640): cv2.imwrite(n,np.hstack([crop(a,H) for a in L]),[1,90])
# viền: quét ngang mép, đo bề rộng rãnh tối ở nửa độ sâu + màu đáy
P=[('đầu trái',96.5,364,(10,440),(70,440)),('thân phải',96.5,364,(235,700),(285,700)),('tay ngoài',96.5,364,(392,690),(440,690)),('mắt',96.5,364,(120,350),(150,350)),('cằm',96.5,364,(205,535),(205,575)),('bàn tay',96.5,364,(65,815),(65,850)),
('đầu trái',54.4,218,(92,480),(120,480)),('thân phải',54.4,218,(270,690),(298,690)),('tay dưới',54.4,218,(90,610),(90,640)),('bàn tay',54.4,218,(46,515),(46,548)),('mắt',54.4,218,(145,466),(165,466)),
('đầu phải',28.9,175,(125,650),(155,650)),('thân đáy',28.9,175,(75,870),(75,912)),('thân',28.9,168,(530,800),(560,800)),
('đầu',56.3,275,(435,480),(465,480)),('thân',56.3,275,(645,700),(675,700)),('đầu',98.3,160,(145,430),(170,430)),('đầu',25.3,241,(70,700),(100,700)),('thân',25.3,241,(270,880),(300,880)),('đầu',9.4,264,(205,560),(235,560)),('thân',9.4,264,(462,760),(492,760)),('đầu',77.3,122,(405,790),(435,790)),('đầu',14.2,310,(205,690),(235,690))]
R={}
for n,t,W,a,b in P:
    g=fr(t).astype(np.float32); L=int(max(abs(b[0]-a[0]),abs(b[1]-a[1])))*4; u=np.linspace(0,1,L); X=(a[0]+(b[0]-a[0])*u).astype(np.float32)[None]; Y=(a[1]+(b[1]-a[1])*u).astype(np.float32)[None]
    v=cv2.remap(g,X,Y,1)[0]; l=v@[.114,.587,.299]; i=int(np.argmin(cv2.GaussianBlur(l[None].astype(np.float32),(9,1),0)[0][8:-8]))+8; lo=l[i]; hi=min(l[:i+1].max(),l[i:].max()); th=lo+(hi-lo)*.5; p=i; q=i
    while p>0 and l[p]<th: p-=1
    while q<L-1 and l[q]<th: q+=1
    w=(q-p)/4; ok=hi-lo>18; c=v[i][::-1].astype(int)
    print(n.ljust(10),t,'rong %.1fpx = %.1f%% dau'%(w,100*w/W),'mau #%02x%02x%02x'%tuple(c),'tphan %d'%(hi-lo),'' if ok else '(bo)')
