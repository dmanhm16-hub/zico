# phong38.py "cảnh@giây@x,y ; …" ra.jpg : cắt phóng to quanh điểm soát (ảnh 1080x1920 thật), 4 luồng. x,y là tỉ lệ như soat-xuyen in ra
import sys,os,json,subprocess; from PIL import Image,ImageDraw
L=[q.strip().split('@') for q in sys.argv[1].split(';') if q.strip()]; J=json.load(open('scenes/ngon-den-nhay-ba-cai.giong.json')); K=4; G=[L[i::K] for i in range(K)]; P=[]
for i,g in enumerate(G):
    if not g: continue
    T=','.join(str(round(sum(j['dur'] for j in J[:int(a)-1])+float(b)+.001,3)) for a,b,_ in g); P.append((g,i,subprocess.Popen(['bash','cong-cu/xem.sh','ngon-den-nhay-ba-cai',T,f'out/_z{i}.jpg','1','1080','1920'])))
Z=[]
for g,i,p in P:
    p.wait(); m=Image.open(f'out/_z{i}.jpg'); h=m.height//len(g)
    for k,(a,b,c) in enumerate(g):
        x,y=[float(v) for v in c.split(',')]; f=m.crop((0,k*h,m.width,(k+1)*h)); s=270; X=min(max(x*f.width,s),f.width-s); Y=min(max(y*f.height,s),f.height-s); q=f.crop((int(X-s),int(Y-s),int(X+s),int(Y+s))).resize((470,470)); d=ImageDraw.Draw(q); d.rectangle((0,0,110,20),fill='white'); d.text((4,4),f'{a} @ {b}',fill='red'); r=470/(2*s); cx,cy=(x*f.width-X+s)*r,(y*f.height-Y+s)*r; d.ellipse((cx-9,cy-9,cx+9,cy+9),outline='red',width=2); Z.append((L.index([a,b,c]),q))
    os.remove(f'out/_z{i}.jpg')
Z.sort(key=lambda z:z[0]); C=4; o=Image.new('RGB',(C*470,-(-len(Z)//C)*470))
for n,(_,q) in enumerate(Z): o.paste(q,(n%C*470,n//C*470))
o.save(sys.argv[2],quality=90)
