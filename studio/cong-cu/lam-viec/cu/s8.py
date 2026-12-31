import sys; sys.path.insert(0,'/home/user/zico/studio/cong-cu/lam-viec/cu'); from sua import sua; S='/home/user/zico/studio/cong-cu/lam-viec/cu/'
sua(S+'mc-2.js',[("v=vt(sc,.45,1.75,1.1,-.2),mu=muaTo(sc)","v=vt(sc,.98,1.15,1.1,-.3),mu=muaTo(sc)")])
sua(S+'mc-3.js',[("v=vt(sc,-.52,1.75,1.10,.2)","v=vt(sc,-.80,1.75,1.0,.2)"),("[[0,[-1.6,.65,6.5],[-.30,1.25,.3],{r:.08}]","[[0,[-1.1,.65,6.9],[-.15,1.30,.3],{r:.07}]"),("[[0,[-1.2,.35,4.9],[0,1.35,.2],{r:.09,f:50}]","[[0,[-.35,.35,5.6],[0,1.45,.2],{r:.07,f:50}]")])
s=open(S+'ss17.py').read()
for a,b in(("'t16_1'","'t17_1'"),("RK1","T17K1"),("'t16_2'","'t17_2'"),("RK2","T17K2"),("'t16_3'","'t17_3'"),("RK3","T17K3")): s=s.replace(a,b)
open(S+'ss17.py','w').write(s)
s=open(S+'mc-duoi.js').read(); s=s.replace("DAM, vui, chu };","DAM, vui, chu, MUA_, KHO2, uotDat, muaTo, ngoiDat, tayCua, diem };"); open(S+'mc-duoi.js','w').write(s)
