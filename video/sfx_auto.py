# episodes 3+: sounds are listed next to each line in script.json as "fx":[[name, fraction of the line, gain?, seconds offset?],...]
crunch=noise(.25,1500,7000)*np.exp(-14*T(.25)); buzz=np.sign(np.sin(2*np.pi*110*T(.45)))*.35*np.exp(-3*T(.45))
seq=lambda fs,step=.13,last=.9: np.concatenate([bell(f,.28)[:int(step*SR)] for f in fs[:-1]]+[bell(fs[-1],last)])
_b=lambda f,s:np.sin(2*np.pi*f*T(s))*np.exp(-10*T(s))
SND={"pop":(pop,.3),"ding":(bell(1318),.2),"thud":(thud,.7),"boing":(boing,.32),"click":(click,.8),"splash":(splash,.28),"horn":(horn,.25),"tick":(tick,.28),
 "crunch":(crunch,.4),"buzz":(buzz,.26),"squeak":(sweep(900,1500,.18,9),.2),"win":(seq([523,659,784,1046]),.22),"coin":(seq([1046,1568],.12),.28),"down":(sweep(420,140,1.,2.5),.22),"up":(sweep(200,800,.6,2),.18),
 "fall":(sweep(1000,200,.7,3),.25),"whoosh":(whoosh,.5),"rumble":(sweep(90,55,.9,2.5)*(1+.6*np.sin(2*np.pi*14*T(.9))),.4),"wind":(noise(2.5,200,1200)*np.sin(np.pi*T(2.5)/2.5)**2,.14),
 "boom":(noise(1.2,40,500)*np.exp(-4*T(1.2))*1.6+sweep(90,30,1.2,3),.8),"zap":(noise(.35,2000,9000)*np.exp(-9*T(.35))+.4*sweep(2000,200,.35,8),.4),"gulp":(sweep(260,520,.14,9),.4),"beep":(_b(1000,.18),.25),
 "heart":(np.concatenate([_b(70,.18),_b(58,.3)]),.9),"slurp":(noise(.5,700,3500)*np.linspace(.2,1,len(T(.5)))**2*(1+.5*np.sin(2*np.pi*23*T(.5))),.3),"alarm":(np.concatenate([_b(1400,.09)*(j%2) for j in range(10)]),.3),
 "sad":(seq([392,370,349,330],.22,1.2),.2),"magic":(seq([784,988,1175,1568,1976],.07),.14),"cam":(np.concatenate([click,np.zeros(int(.05*SR)),click]),.7),"laugh":(np.concatenate([sweep(500+40*(j%2),380,.11,8) for j in range(6)]),.2)}
_i=0
for s in scenes:
    for j,ln in enumerate(s["lines"]):
        for ev in L[_i].get("fx",[]):
            x,g0=SND[ev[0]]; add(fx,x,ln[0]+ln[1]*ev[1]+(ev[3] if len(ev)>3 else 0),ev[2] if len(ev)>2 and ev[2] else g0)
        if L[_i].get("mute"): mute.append((ln[0]+ln[1]*L[_i]["mute"],s["end"]))
        _i+=1
for k in range(3): add(fx,pop,at("title",0,.15+k*.5),.3)
if "sub" in S: add(fx,click,at("sub",0,0,.88),1.); add(fx,bell(1318),at("sub",0,.03,.88),.2); add(fx,SND["coin"][0],at("sub",0,.8,.88),.3)
# a different tune per episode
_n=int("".join(q for q in os.path.basename(os.getcwd()) if q.isdigit()) or 0); _r=np.random.default_rng(_n)
_prog=[[0,5,3,4],[0,4,5,3],[5,3,0,4],[0,3,5,4],[0,2,3,4],[3,4,0,5]][_n%6]; _root=[60,62,65,67,57,64][(_n//2)%6]; _sc=[0,2,4,5,7,9,11]
_deg=lambda d:_root+_sc[d%7]+12*(d//7)
ch=[[_deg(d),_deg(d+2),_deg(d+4),_deg(d+7)] for d in _prog]; ch=[[n-12 if c0[0]>64 else n for n in c0] for c0 in ch]
e=60/[100,108,116,122,104][_n%5]/2; pat=[[0,2,1,3,2,1,3,2],[0,3,2,3,1,3,2,3],[0,1,2,3,2,1,2,3]][_n%3]
mel=[]
for d in _prog:
    for q in range(8): mel.append(_deg(d+int(_r.choice([0,2,4,7])))+12 if _r.random()<(.85 if q%2==0 else .3) else None)
mel=[n-12 if n and n>86 else n for n in mel]
