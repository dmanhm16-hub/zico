exec(open('/home/user/zico/studio/cong-cu/lam-viec/cu/tgsua1.py').read().split("sua('src")[0])
f='src/thuyen-giay.js'; s=open(f).read(); i=s.index("export const nuocXiet"); j=s.index("/** THÁC",i); b=s[i:j]
b=b.replace("bot=.5,mua=0}","bot=.5,mua=0,cao=0}").replace("sg:{value:.012}","sg:{value:.012},Y0:{value:cao}").replace("uniform float t,K,B,sg;","uniform float t,K,B,sg,Y0;").replace("+w.y*1.1*B","+(w.y-Y0)*1.1*B").replace("+w.y*1.2,","+(w.y-Y0)*1.2,"); assert b.count('Y0')==4+0 or print(b.count('Y0'))
s=s[:i]+b+s[j:]; open(f,'w').write(s)
sua(f,[
("s.position.set((c-.5)*w*1.25+(c-.5)*k*1.4,.02+k*(.55+.8*e),z+1.0+.75*k*b+.2*e); s.scale.setScalar((.55+1.35*k)*(.55+.45*mu));","const R=(.55+1.35*k)*(.55+.45*mu); s.position.set((c-.5)*w*1.25+(c-.5)*k*1.4,Math.max(R*.40,.02+k*(.55+.8*e)),z+1.0+.75*k*b+.2*e); s.scale.setScalar(R);"),
("y+Math.max(0,(3.3*(.5+.6*e)*T-4.6*T*T)*v)","y+Math.max((.28+.75*q)*k*.38,(3.3*(.5+.6*e)*T-4.6*T*T)*v)"),
])
sua('scenes/thuyen-giay.js',[("k:.24,bot:.40}","k:.24,bot:.46,cao:TH+.03}"),("W(t,0,z,1.53,2.8,1.4)","W(t,0,z,1.53,2.2,1.4)")])
