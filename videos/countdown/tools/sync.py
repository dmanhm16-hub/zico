"""Real-time clock: 30.00 s from the word "thirty" to "Got you!", 3-2-1 on whole seconds, "eighteen" while the number says 18."""
import json,subprocess,sys
T=float(sys.argv[1]); p='tools/script.json'
def run():
    r=subprocess.run([sys.executable,'tools/voice_speko.py','.',str(T)],capture_output=True,text=True); assert r.returncode==0,r.stderr
    return json.load(open('assets/audio/words.json'))
for k in range(4):
    D=run(); S={s['id']:s for s in D['segs']}; W=D['words']; at=lambda x: next(t for t,w in W if w.lower().startswith(x)); Z=S['zero']['s']
    L=json.load(open(p)); G={l['id']:l for l in L}
    print(k,'thirty->got',round(Z-at('thirty'),3),'eighteen',round(Z-at('eighteen'),3),'3 2 1',[round(Z-S[c]['s'],3) for c in('c3','c2','c1')])
    for a in ('c3','c2','c1'): G[a]['gap']=round(G[a]['gap']+1-((S[{'c3':'c2','c2':'c1','c1':'zero'}[a]]['s'])-S[a]['s']),3)
    m=17.75-(3+S['c3']['s']-at('eighteen')); G['turn']['gap']=round(G['turn']['gap']+m*.45,3); G['same']['gap']=round(G['same']['gap']+m*.55,3)
    e=(30-17.75)-(at('eighteen')-at('thirty'))
    for a,f in (('gran',.4),('mayor',.2),('baker',.25),('run',.15)): G[a]['gap']=round(max(.08,G[a]['gap']+e*f),3)
    json.dump(L,open(p,'w'),indent=1)
D=run(); S={s['id']:s for s in D['segs']}; n=lambda q:len(q['text'].split())
w=[s for s in D['segs'] if s['id'] in('c3','c2','c1','zero')]; q0,q1=S['c3']['s'],S['zero']['e']
stop=G['same']['gap']+G['turn']['gap']+G['zero']['gap']-.5
print('T0',S['zero']['s'],'dur',D['duration'],'wpm all',round(sum(map(n,D['segs']))/D['duration']*60,1),'wpm without the held silences',round((sum(map(n,D['segs']))-5)/(D['duration']-(q1-q0)-stop)*60,1)); print({l['id']:l['gap'] for l in L})
