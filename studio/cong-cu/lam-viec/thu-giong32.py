# Ghép phim nghe thử giọng ba nhân vật mới: mỗi người hai kiểu, kèm hình và nhãn
import sys,subprocess,numpy as np; sys.path.insert(0,'.')
from scipy.io import wavfile
from giong_sach import SR,chan,keo,rms
from PIL import Image,ImageDraw,ImageFont
import glob
A=Image.open('out/v5/8-nhan-vat-moi.jpg'); F=next(iter(glob.glob('src/**/*aloo*old*.ttf',recursive=True)+glob.glob('/usr/share/fonts/**/DejaVuSans-Bold.ttf',recursive=True)))
def tai(n,r,c):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'out/giong/{n}.wav','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').astype('f8'); x=x/rms(x)*.12
    if r!=1: n=int(len(x)/r); x=np.interp(np.arange(n)*r,np.arange(len(x)),x)
    if r!=1 or c: x=keo(x,r,c,0)
    return chan(x/rms(x)*10**(-17/20))
D=[('Tí Mập',3,[('thuM1',1.0,0),('thuM2',1.36,3.2)]),('Chị Lành',4,[('thuL1',.97,-1.2),('thuL2',1,0)]),('Anh Tám',7,[('thuA1',.94,0),('thuA2',1,0)])]
Y=[];k=0;L=[]
for ten,i,Q in D:
    for j,q in enumerate(Q):
        x=np.concatenate([np.zeros(int(.5*SR)),tai(*q),np.zeros(int(.6*SR))]); Y.append(x); im=A.crop((i%4*540,i//4*960,i%4*540+540,i//4*960+960)).resize((720,1280),1); d=ImageDraw.Draw(im)
        for s,z,y in((ten,64,60),(f'KIỂU {j+1}',90,130)): f=ImageFont.truetype(F,z); w=d.textlength(s,font=f); d.text(((720-w)/2,y),s,font=f,fill='#ffd34d',stroke_width=7,stroke_fill='#3a2312')
        im.save(f'out/thu32/{k}.png'); L.append(len(x)/SR); k+=1
wavfile.write('out/thu32/a.wav',SR,np.concatenate(Y).astype('f4')); open('out/thu32/l.txt','w').write(''.join(f"file '{i}.png'\nduration {l}\n" for i,l in enumerate(L))+f"file '{k-1}.png'\n")
subprocess.run('ffmpeg -v error -y -f concat -safe 0 -i out/thu32/l.txt -i out/thu32/a.wav -r 30 -c:v libx264 -pix_fmt yuv420p -crf 22 -c:a aac -b:a 160k -shortest -movflags +faststart out/thu32/giong-thu-tap-32.mp4',shell=True,check=True); print(F,L)
