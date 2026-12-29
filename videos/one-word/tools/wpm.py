import json,subprocess,sys
lo,hi=1.32,1.37
HELD={'gran':.6,'me':.25,'write':1.15,'breath':.3,'hello':.2,'pm':.3,'not':.15,'pick':.95,'behind':.15}
for k in range(7):
    T=(lo+hi)/2; r=subprocess.run([sys.executable,'tools/voice_speko.py','.',str(T)],capture_output=True,text=True); assert r.returncode==0,r.stderr[-2000:]
    D=json.load(open('assets/audio/words.json')); w=len(D['words'])/(D['duration']-sum(HELD.values()))*60; print(round(T,3),D['duration'],round(w,1))
    if abs(w-262.5)<.4: break
    if w<262.5: lo=T
    else: hi=T
print(r.stdout)
for s in D['segs']: print(s['id'],s['s'],s['e'],[(t,x) for t,x in D['words'] if s['s']-.002<=t<=s['e']])
