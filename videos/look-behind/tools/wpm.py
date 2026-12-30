import json,subprocess,sys
lo,hi=1.2,1.6
HELD={'hid':.2,'fell':.6,'turn':.8,'that':.25,'waf':.05}
for k in range(7):
    T=(lo+hi)/2; r=subprocess.run([sys.executable,'tools/voice_speko.py','.',str(T)],capture_output=True,text=True); assert r.returncode==0,r.stderr[-2000:]
    D=json.load(open('assets/audio/words.json')); w=len(D['words'])/(D['duration']-sum(HELD.values()))*60; print(round(T,3),D['duration'],round(w,1))
    if abs(w-262.5)<.4: break
    if w<262.5: lo=T
    else: hi=T
print(r.stdout)
for s in D['segs']: print(s['id'],s['s'],s['e'],[(t,x) for t,x in D['words'] if s['s']-.002<=t<=s['e']])
