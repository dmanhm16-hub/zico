import sys,re; sys.path.insert(0,'/home/user/zico/studio/cong-cu/lam-viec/cu'); from sua import sua; S='/home/user/zico/studio/cong-cu/lam-viec/cu/'
s=open(S+'mc-dau.js').read(); i=s.index("const TOI_="); j=s.index("\n",i)
s=s[:i]+"const TOI_={...KHO_,top:'#0b2166',mid:'#28509c',low:'#f0a070',cloud:'#5f78b4',fog:'#4a659e',fogD:.014,key:'#b9c8ff',keyI:1.5,hemi:'#8fa6e6',ground:'#4c4256',hemiI:1.35,nang:[-6,6,-1.5]};"+s[j:]
s=s.replace("'#ff8a35',I,d,1.7","'#ffa04e',I,d,1.7"); open(S+'mc-dau.js','w').write(s)
sua(S+'mc-1.js',[("den.position.set(-1.12,.03,.85)","den.position.set(.80,.03,.92)"),("p.position.set(-1.15,1.05,1.35)","p.position.set(.55,1.15,1.75)")])
sua(S+'mc-3.js',[("[[0,[.30,1.55,3.1],[0,1.18,.4],{n:[0,1.05,.7]}],[2.5,[-.05,1.40,2.35],[0,1.10,.5],{n:[0,1.05,.7]}]]","[[0,[.30,1.20,3.7],[0,.98,.4],{n:[0,.80,.8]}],[2.5,[-.05,1.05,2.75],[0,.86,.5],{n:[0,.75,.8]}]]")])
sua(S+'mc-4.js',[("SAN(sc,CH,G3)","SAN(sc,KHO2,G3)")])
sua('/home/user/zico/studio/src/nuoc-that.js',[("smoothstep(.90,.872,f)*.20","smoothstep(.90,.872,f)*.09"),("al:{value:1},to:{value:1}}","al:{value:1},to:{value:1},Wt:{value:mau==='#a9d4ee'||mau==='#8fd0f5'?.72:.16}}"),("uniform vec3 M;uniform float al;varying vec2 v;varying float s;void main(){float x","uniform vec3 M;uniform float al,Wt;varying vec2 v;varying float s;void main(){float x"),("mix(M,vec3(1.),.72)*1.12","mix(M,vec3(1.),Wt)*1.12")])
