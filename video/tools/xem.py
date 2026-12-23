"""xem.py out.png tap03 ... : contact sheet, two moments per line (needs timeline.json; makes a guessed one if there is no voice yet)"""
import sys,json,os,subprocess as sp
out,eps=sys.argv[1],sys.argv[2:]; R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R); im=[]
for e in eps:
    tl=e+"/timeline.json"
    if not os.path.exists(tl):
        t=.5; sc=[]
        for l in json.load(open(e+"/script.json")):
            d=len(l["t"])/17
            if not sc or sc[-1]["id"]!=l["s"]: sc.append({"id":l["s"],"start":round(max(0,t-.3),2) if sc else 0,"lines":[]})
            sc[-1]["lines"].append([round(t,2),round(d,2)]); t+=d+l.get("gap",.35)
        for a,b in zip(sc,sc[1:]+[{"start":round(t+.3,2)}]): a["end"]=b["start"]
        json.dump({"total":round(t+.3,2),"scenes":sc},open(tl,"w"))
    T=json.load(open(tl)); ts=[]
    for s in T["scenes"]:
        for a,d in s["lines"]: ts+=[a+d*.95]
    ts=ts[:-1]+[T["total"]-1.2]; p=f"/tmp/_{os.path.basename(e)}.png"
    r=sp.run(["node","render.js","sheet",",".join(f"{x:.2f}" for x in ts),p],env=dict(os.environ,EP=e,VERTICAL="1",COLS="17"),capture_output=True,text=True)
    if r.returncode: print(e,r.stderr[:900]); continue
    im.append(p)
if im:
    a=["ffmpeg","-y","-v","error"]+sum((["-i",p] for p in im),[]); sp.run(a+(["-filter_complex",f"vstack={len(im)}"] if len(im)>1 else [])+[out])
