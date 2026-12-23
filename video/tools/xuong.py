"""xuong.py [--draw] tap03 tap15 ... : full production of vertical episodes. TTS_PY / PY = pythons with vieneu / faster-whisper+scipy.
Voice: one take per line, two more for lines scoring < .86, best take kept. --draw skips the voice step."""
import sys,os,json,subprocess as sp,shutil,time
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R); W=os.environ.get("WORK","/tmp/xuong"); os.makedirs(W+"/out",exist_ok=True)
TP,PY=os.environ["TTS_PY"],os.environ["PY"]; VO=os.environ.get("VOICE","Mạnh Dũng"); env=dict(os.environ,HF_HUB_OFFLINE="1",OMP_NUM_THREADS="2")
a=sys.argv[1:]; draw="--draw" in a; eps=[x.split(":")[0] for x in a if x[0]!="-"]; only={x.split(":")[0]:[int(q) for q in x.split(":")[1].split(",")] for x in a if ":" in x}; T0=time.time()
log=lambda *x:print(f"[{time.time()-T0:.0f}s]",*x,flush=True)
def par(cmds,stop=True,**k):
    bad=None; ps=[sp.Popen(c,stdout=sp.DEVNULL,stderr=sp.PIPE,text=True,**k) for c in cmds]
    for p in ps:
        e=p.communicate()[1]
        if p.returncode: bad=e[-1500:]
    if bad is not None:
        log("FAIL",bad)
        if stop: sys.exit(1)
    return bad is None
if not draw:
    best={}; tag=eps[0]; d=f"{W}/{tag}"; shutil.rmtree(d,ignore_errors=True); os.makedirs(d)
    lines=[(e,i,l.get("say",l["t"])) for e in eps for i,l in enumerate(json.load(open(e+"/script.json"))) if e not in only or i in only[e]]
    todo=lines
    for rnd,takes in((0,[0]),(1,[1,2]),(2,[3,4,5])):
        jobs=[[t,f"{d}/{e}_{i:02d}_{k}.wav"] for e,i,t in todo for k in takes]
        if not jobs: break
        J=f"{d}/j{rnd}.json"; json.dump(jobs,open(J,"w"))
        par([[TP,"tools/tts_jobs.py",J,str(s),"2",VO] for s in(0,1)],env=env); log("tts",len(jobs))
        par([[PY,"tools/score_jobs.py",J,str(s),"2",f"{d}/s{rnd}{s}.json"] for s in(0,1)],env=env); log("scored")
        sc={**json.load(open(f"{d}/s{rnd}0.json")),**json.load(open(f"{d}/s{rnd}1.json"))}
        for e,i,t in todo:
            for k in takes:
                p=f"{d}/{e}_{i:02d}_{k}.wav"
                if (e,i) not in best or sc[p][0]>best[e,i][0]: best[e,i]=(sc[p][0],p,t,sc[p][1])
        todo=[(e,i,t) for e,i,t in todo if best[e,i][0]<(.86 if rnd==0 else .8)]
    for (e,i),b in best.items(): os.makedirs(e+"/voice",exist_ok=True); shutil.copy(b[1],f"{e}/voice/{i:02d}.wav")
    for (e,i),b in best.items():
        if b[0]<.8: log("LOW",e,i,b[0],b[2],"=>",b[3])
    shutil.rmtree(d)
for e in eps:
    if sp.run([PY,"../mix.py","voice",f"{W}/{e}.wav"],cwd=e,stdout=sp.DEVNULL).returncode: log("MIX FAIL",e); continue
    n=int(json.load(open(e+"/timeline.json"))["total"]*30); v=dict(os.environ,EP=e,VERTICAL="1")
    if not par([["node","render.js","seg",str(n*i//4),str(n*(i+1)//4),f"{W}/{e}_{i}.mp4"] for i in range(4)],env=v,stop=False): log("RENDER FAIL",e); continue
    open(f"{W}/{e}.txt","w").write("".join(f"file '{W}/{e}_{i}.mp4'\n" for i in range(4)))
    sp.run(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i",f"{W}/{e}.txt","-i",f"{W}/{e}.wav","-c:v","copy","-af","loudnorm=I=-15:TP=-2,aresample=192000,alimiter=limit=0.75:level=0","-ar","48000","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart",f"{e}/{e}.mp4"],check=True)
    sp.run(["node","render.js","cover",f"{e}/bia.png"],env=v,check=True)
    ok=sp.run(["ffmpeg","-v","error","-i",f"{e}/{e}.mp4","-f","null","-"],capture_output=True,text=True).stderr==""
    log(e,"done",f"{n/30:.0f}s","ok" if ok else "DECODE ERROR",f"{os.path.getsize(e+'/'+e+'.mp4')/1e6:.1f}MB")
    for i in range(4): os.remove(f"{W}/{e}_{i}.mp4")
