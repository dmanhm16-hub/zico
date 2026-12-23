"""kichban.py < text : "# tapNN" sections, one line per sentence:  scene | gap | sound@fraction ... | sentence   -> tapNN/script.json (the follow line is added)"""
import sys,json,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); e=None; D={}
for l in sys.stdin:
    l=l.strip()
    if l.startswith("#"): e=l[1:].strip(); D[e]=[]
    elif l:
        s,g,f,t=[x.strip() for x in l.split("|",3)]; o={"s":s,"t":t}
        if g: o["gap"]=float(g)
        if f: o["fx"]=[[x.split("@")[0],float(x.split("@")[1])] for x in f.split()]
        D[e].append(o)
for e,L in D.items():
    os.makedirs(f"{R}/{e}",exist_ok=True); L.append({"s":"sub","t":"À mà khoan. Bấm follow trước đã.","gap":3.0})
    open(f"{R}/{e}/script.json","w").write("[\n"+",\n".join(json.dumps(x,ensure_ascii=False) for x in L)+"\n]\n")
