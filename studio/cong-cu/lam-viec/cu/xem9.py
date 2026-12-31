import json,os,subprocess,sys
os.chdir('/home/user/zico/studio'); J=json.load(open('scenes/la-to.giong.json')); t=0; T=[]
for j in J: T.append(round(t*30)); t+=j['dur']
T.append(round(t*30)); a,b,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; L=[]; miss=[]
for n in range(a,b+1):
    s,e=T[n-1],T[n]
    r=[f'out/frames-lt3/{int(s+(e-s)*q):05d}.jpg' for q in (.03,.2,.4,.6,.8,.97)]
    if all(map(os.path.exists,r)): L+=r
    else: miss.append(n)
open(out+'.txt','w').write(''.join(f"file '{os.path.abspath(l)}'\nduration 1\n" for l in L)); subprocess.run(f"ffmpeg -v error -y -f concat -safe 0 -i {out}.txt -vf scale=150:-1,tile=18x{max(1,-(-len(L)//18))} -frames:v 1 -q:v 2 {out}",shell=True); print(out,len(L),'thieu',miss)
