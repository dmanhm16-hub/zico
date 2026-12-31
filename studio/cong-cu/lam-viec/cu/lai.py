import json
p='/root/.claude/projects/-home-user-zico/525733af-7502-55c5-b978-9a05d7ca9540.jsonl'; best=None
for l in open(p):
    if 'đậu đúng mũi' not in l and '\\u0111\\u1eadu \\u0111\\u00fang' not in l: continue
    try: d=json.loads(l)
    except: continue
    for c in (d.get('message') or {}).get('content') or []:
        if isinstance(c,dict) and c.get('type')=='tool_use' and '# 2-3: đậu đúng mũi' in c['input'].get('command','') and 'lai.py' not in c['input']['command']: best=c['input']['command']
a=best.index("f='scenes/ca-sau.js'"); b=best.index("open(f,'w').write(s)",a)+len("open(f,'w').write(s)")
x=best[a:b].replace(""" r("[N[0],N[1]+.055,N[2]+.12-g*.32]".replace('[','(').replace(']',')'),""",""" r("(N[0],N[1]+.055,N[2]+.12-g*.32)",""").replace("const T_=[0,2.0,3.3-2.6*cl(q)];","const T_=[0,2.35,3.3-2.6*cl(q)];")
open('/home/user/zico/studio/cong-cu/lam-viec/cu/sua.py','w').write('import re\n'+x)
