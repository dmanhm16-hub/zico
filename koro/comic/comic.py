"""Motion-comic cut of KORO (9:16). Reads rendered film frames, inks them and lays them out as comic pages.
usage: comic.py <framesDir> <score.wav> <font> <out.mp4> [--still t,t,... out.jpg]"""
import sys, subprocess, numpy as np, cv2
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont
from scipy.io import wavfile
FR, WAV, FONT, OUT = sys.argv[1:5]
W, H, FPS = 1080, 1920, 24
M = 26
# poly, pop time, source second, crop centre x,y, zoom, sfx(text, time, x, y, size, angle, fill)
P = [
 dict(dur=6.2, audio=10.4, bg=(236,196,84), panels=[
  ([(M,M),(W-M,M),(W-M,560),(M,640)],0,9.6,.5,.5,1,None),
  ([(M,668),(W-M,588),(W-M,1270),(M,1190)],1.6,12.0,.5,.45,1.05,("FWOOSH!",2.8,700,760,150,-8,(255,214,60))),
  ([(M,1218),(W-M,1298),(W-M,H-M),(M,H-M)],4.1,15.0,.52,.6,1.35,("YAY!",4.9,860,1440,140,10,(255,120,90)))]),
 dict(dur=6.6, audio=29.4, bg=(120,70,170), panels=[
  ([(M,M),(W-M,M),(W-M,700),(M,600)],0,19.6,.45,.42,1,("RUMMMBLE",.7,520,560,130,4,(214,110,255))),
  ([(M,628),(W-M,728),(W-M,1200),(M,1290)],1.8,27.6,.5,.36,1.15,("GULP!",2.5,870,1150,130,8,(150,235,255))),
  ([(M,1318),(W-M,1228),(W-M,H-M),(M,H-M)],3.6,33.0,.52,.5,1,("BOOM!",5.5,370,1700,175,-7,(255,240,120)))]),
 dict(dur=6.4, audio=52.2, bg=(70,190,200), panels=[
  ([(M,M),(W-M,M),(W-M,590),(M,540)],0,46.6,.42,.5,1.15,("OH!",.8,850,170,130,8,(255,170,200))),
  ([(M,568),(W-M,618),(W-M,1330),(M,1250)],1.8,54.0,.52,.42,1.1,("SHIIING!",3.0,560,1200,170,-5,(190,255,245))),
  ([(M,1278),(W-M,1358),(W-M,H-M),(M,H-M)],4.1,64.6,.5,.45,1,("ZOOM!",4.7,270,1470,150,-10,(255,214,60)))]),
 dict(dur=7.0, audio=93.4, bg=(226,86,96), panels=[
  ([(M,M),(W-M,M),(W-M,520),(M,620)],0,71.6,.5,.5,1,("GRRRR",.6,790,130,140,6,(255,130,220))),
  ([(M,648),(W-M,548),(W-M,1180),(M,1120)],1.8,78.2,.45,.5,1,("SWISH!",2.4,250,1030,130,-9,(150,235,255))),
  ([(M,1148),(W-M,1208),(W-M,H-M),(M,H-M)],3.6,97.0,.5,.45,1,("KA-BOOM!",4.9,540,1700,165,-5,(255,214,60)))]),
 dict(dur=4.8, audio=117.6, bg=(250,190,150), panels=[
  ([(M,M),(W-M,M),(W-M,H-M),(M,H-M)],0,118.2,.46,.5,1,("KORO",1.2,540,1650,330,-4,(255,226,120)))]),
]
HOLD = {19.6:2.7, 27.6:2.6, 118.2:3.0, 97.0:3.4}  # seconds of motion before a panel freezes into a drawing (default 3.2)
T0 = np.cumsum([0]+[p['dur'] for p in P]); DUR = float(T0[-1])
def ob(x): x=min(max(x,0),1); c=1.9; return 1+(c+1)*(x-1)**3+c*(x-1)**2

yy, xx = np.mgrid[0:H,0:W].astype(np.float32)
S = 9.0
u, v = (xx+yy)/S*np.pi/1.4142, (xx-yy)/S*np.pi/1.4142
DOTS = (np.cos(u)*np.cos(v)*.5+.5)            # halftone screen 0..1

def ink(im):
    h, w = im.shape[:2]
    b = im
    for _ in range(2): b = cv2.bilateralFilter(b, 7, 32, 5)
    lab = cv2.cvtColor(b.astype(np.float32)/255, cv2.COLOR_RGB2Lab); L = lab[...,0]
    n = 9.; q = L/n; f = np.floor(q); L2 = (f+1/(1+np.exp(-(q-f-.5)*14)))*n
    lab[...,0] = np.clip((L2-46)*1.18+52, 0, 100); lab[...,1:] *= 1.22
    c = np.clip(cv2.cvtColor(lab, cv2.COLOR_Lab2RGB), 0, 1)
    tone = np.clip((62-L)/62, 0, 1)*.62                       # darker area = bigger dot
    d = np.clip((tone-DOTS[:h,:w])*5+.5, 0, 1)[...,None]
    c = c*(1-.34*d)
    g = cv2.GaussianBlur(cv2.cvtColor(b, cv2.COLOR_RGB2GRAY).astype(np.float32), (0,0), .8)
    col = cv2.GaussianBlur(b.astype(np.float32), (0,0), 1.2)
    e = np.sqrt(sum(cv2.Sobel(col[...,i],cv2.CV_32F,1,0)**2+cv2.Sobel(col[...,i],cv2.CV_32F,0,1)**2 for i in range(3)))
    dog = cv2.GaussianBlur(g,(0,0),1.5)-g
    line = np.clip((e-105)/90,0,1)*.75+np.clip((dog-2.2)/4,0,1)
    line = cv2.GaussianBlur(np.clip(line,0,1),(0,0),.7)[...,None]
    c = c*(1-line)+np.array([.07,.04,.13],np.float32)*line
    return (c*255).astype(np.uint8)

def panel(p, lt):
    poly, pop, src, cx, cy, z, _ = p
    q = np.array(poly); x0,y0 = q.min(0); x1,y1 = q.max(0); w,h = x1-x0, y1-y0
    k = max(0, lt-pop); s = src+np.floor(min(k,HOLD.get(src,3.2))*12)/12              # art animates on twos
    im = cv2.cvtColor(cv2.imread(f"{FR}/{int(round(s*24)):05d}.jpg"), cv2.COLOR_BGR2RGB)
    z *= 1+.012*k; ch = min(1080, 1920*h/w)/z; cw = ch*w/h
    a = min(max(cx*1920-cw/2,0),1920-cw); b = min(max(cy*1080-ch/2,0),1080-ch)
    return (x0,y0,w,h), ink(cv2.resize(im[int(b):int(b+ch), int(a):int(a+cw)], (int(w),int(h)), interpolation=cv2.INTER_CUBIC))

def sfx(d):
    txt,_,_,_,size,ang,fill = d; f = ImageFont.truetype(FONT, size); st = max(8,size//13)
    bb = f.getbbox(txt, stroke_width=st*2); w,h = bb[2]-bb[0], bb[3]-bb[1]; pad = size//2 if txt!='KORO' else 30
    im = Image.new('RGBA',(w+pad*2+20,h+pad*2+20)); D = ImageDraw.Draw(im); c = (im.width/2,im.height/2)
    if txt != 'KORO':
        r = np.random.default_rng(len(txt)); n = 34
        for col,k in (((18,10,34,255),1.),((255,255,255,255),.94)):
            r = np.random.default_rng(len(txt))
            D.polygon([(c[0]+np.cos(i/n*2*np.pi)*im.width/2*k*(1-(i%2)*.2-r.random()*.07), c[1]+np.sin(i/n*2*np.pi)*im.height/2*k*(1-(i%2)*.26-r.random()*.07)) for i in range(n)], fill=col)
    o = (c[0]-w/2-bb[0], c[1]-h/2-bb[1]); s = size//16
    D.text((o[0]+s,o[1]+s), txt, font=f, fill=(18,10,34), stroke_width=st, stroke_fill=(18,10,34))
    D.text(o, txt, font=f, fill=fill, stroke_width=st, stroke_fill=(18,10,34))
    return np.array(im.rotate(ang, expand=True, resample=Image.BICUBIC))
SFX = {}
def over(pg, im, al, cx, cy, sc, rot=0):
    h,w = im.shape[:2]; A = cv2.getRotationMatrix2D((w/2,h/2),rot,sc); A[0,2]+=cx-w/2; A[1,2]+=cy-h/2
    a = cv2.warpAffine(al,A,(W,H),flags=cv2.INTER_AREA if sc<1 else cv2.INTER_LINEAR)[...,None].astype(np.float32)/255
    return (pg*(1-a)+cv2.warpAffine(im,A,(W,H))*a).astype(np.uint8)

def page(i, lt):
    p = P[i]; pg = np.empty((H,W,3),np.uint8); pg[:] = (250,244,230)
    d = np.clip((.36*(yy/H)+.1-DOTS)*5+.5,0,1)[...,None]; pg = (pg*(1-d)+np.array(p['bg'])*d).astype(np.uint8)
    for q in p['panels']:
        if lt < q[1]: continue
        (x,y,w,h), im = panel(q, lt); m = np.zeros((h,w),np.uint8); pts = np.array(q[0])-[x,y]
        cv2.fillPoly(m,[pts],255); cv2.polylines(im,[pts],True,(18,10,34),20,cv2.LINE_AA)
        k = min(1,(lt-q[1])/.22) if q[1] else 1; e = 1-(1-k)**3
        if k>=1: r = pg[y:y+h,x:x+w]; r[m>0] = im[m>0]
        else: pg = over(pg, im, (m*min(1,k*2.5)).astype(np.uint8), x+w/2, y+h/2, 1.35-.35*e, (1-e)*-5)
    for q in p['panels']:
        s = q[6]
        if s and lt >= s[1]:
            if s[0] not in SFX: SFX[s[0]] = sfx(s)
            k = lt-s[1]; im = SFX[s[0]]; j = np.floor(k*12)
            al = im[...,3]; hold = 9 if s[0]=='KORO' else 1.5
            if k < hold+.15: pg = over(pg, im[...,:3], al, s[2]+(np.sin(j*2.4)*5 if k<.8 else 0), s[3]+(np.cos(j*3.1)*5 if k<.8 else 0), max(.02,ob(k/.24)*(1-max(0,(k-hold)/.15))), np.sin(j*1.9)*1.2)
            if k < .09: pg = np.clip(pg.astype(np.int16)+60,0,255).astype(np.uint8)
    return pg

def frame(n):
    cv2.setNumThreads(1); t = n/FPS; i = min(int(np.searchsorted(T0,t,'right')-1), len(P)-1); lt = t-T0[i]
    pg = page(i, lt)
    if i and lt < .3:                                          # page turn
        k = 1-(1-lt/.3)**3; x = int(W*(1-k)); old = page(i-1, P[i-1]['dur']-1/FPS); o = np.roll(old,-(W-x),1); o[:,x:] = pg[:,:W-x]
        if x>2: o[:,max(0,x-10):x] = (18,10,34)
        pg = o
    f = min(1, t/.3, (DUR-t)/.4)
    return (pg*max(0,f)).astype(np.uint8)

def audio(path):
    sr, a = wavfile.read(WAV); a = a.astype(np.float32); a /= max(1,np.abs(a).max()) if a.max()>1 else 1
    if a.ndim==1: a = np.stack([a,a],1)
    N = int(DUR*sr); o = np.zeros((N+sr,2),np.float32); x = int(.25*sr); rs = np.random.default_rng(3)
    for i,p in enumerate(P):
        n = int(p['dur']*sr)+x; s = int(p['audio']*sr); g = a[s:s+n].copy(); r = np.linspace(0,1,x)[:,None]
        g[:x] *= np.sqrt(r); g[-x:] *= np.sqrt(1-r); b = int(T0[i]*sr); o[b:b+len(g)] += g
        for q in p['panels']:                                  # paper slap + low thump on every panel / sfx hit
            for tt,amp in ((q[1]+.16 if q[1] else .02,.16),)+(((q[6][1],.2),) if q[6] else ()):
                m = int(.3*sr); k = np.arange(m)/sr; w = np.sin(2*np.pi*(60*k+70*(1-np.exp(-k*22))/22))*np.exp(-k*13)+rs.normal(0,.35,m)*np.exp(-k*60)
                c = b+int(tt*sr); o[c:c+m] += (w*amp)[:,None]
    o = o[:N]; o[-int(.5*sr):] *= np.linspace(1,0,int(.5*sr))[:,None]; o *= .89/np.abs(o).max()
    wavfile.write(path, sr, (o*32767).astype(np.int16))

if __name__ == '__main__':
    if '--still' in sys.argv:
        ts = [float(x) for x in sys.argv[6].split(',')]
        with Pool(4) as p: fs = p.map(frame,[int(t*FPS) for t in ts])
        Image.fromarray(np.hstack([cv2.resize(f,(480,853),interpolation=cv2.INTER_AREA) for f in fs])).save(sys.argv[7],quality=90); sys.exit()
    audio(OUT+'.wav')
    ff = subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',OUT+'.wav','-c:v','libx264','-preset','veryfast','-crf','19','-maxrate','14M','-bufsize','28M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-af','loudnorm=I=-14:TP=-1.5','-ar','48000','-movflags','+faststart','-shortest',OUT],stdin=subprocess.PIPE)
    with Pool(4) as p:
        for f in p.imap(frame, range(int(DUR*FPS)), 4): ff.stdin.write(f.tobytes())
    ff.stdin.close(); ff.wait(); print('done', DUR)
