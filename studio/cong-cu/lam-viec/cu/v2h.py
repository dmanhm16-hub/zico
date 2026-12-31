import re
exec(open('/home/user/zico/studio/cong-cu/lam-viec/cu/tgsua1.py').read().split("sua('src")[0])
sua('src/thuyen-giay.js',[("(s<0?1:-1)*PI*B*.985","(s<0?-1:1)*PI*B*.985"),("q.y+=B>.5?.006:0;","q.y+=B>.5?.003:0;")])
f='src/main.js'; s=open(f).read()
i=s.index('class Khe4'); j=s.index('/** nhoè do MÁY QUAY'); b=s[i:j]
b=b.replace("M:{value:W/720}}","M:{value:W/720},kh:{value:1}}").replace("uniform float n,f,K,M;","uniform float n,f,K,M,kh;").replace("o*.80);","o*.80*kh);").replace("this.uniforms.dz.value=S.dz;","this.uniforms.dz.value=S.dz; this.uniforms.kh.value=S.khe??1;")
assert b.count('kh')>=4; s=s[:i]+b+s[j:]
assert s.count('S.bam=')==1; s=s.replace('S.bam=','S.khe=sh.khe??1; S.bam='); open(f,'w').write(s)
sua('scenes/thuyen-giay.js',[(" D.vach(sc,{H:TH}).castShadow=false;"," D.vach(sc,{H:TH});")])
