exec(open('/home/user/zico/studio/cong-cu/lam-viec/cu/sua.py').read())
sua(S+'cn8-5.js',[
("d.position.set(-1.25,.20,-1.1); d.rotation.y=.42;","d.position.set(-.62,.20,-1.1); d.rotation.y=.42;"),
("[[.2,2.0,1.0,.36,0]]","[[-30,2.0,1.0,.1,0]]"),
("[mix(.30,mu.x+.12,e),mix(1.15,mu.y-.02,e)","[mix(.34,mu.x+.16,e),mix(1.05,mu.y-.02,e)"),("fov:mix(50,33,e),tay:.008","fov:mix(54,36,e),tay:.008"),
("cap_=0","cap_=0") if False else ("lean:.10+.04*Math.sin(t*4+i)*(i<3)","lean:.10+.04*Math.sin(t*4+i)*(i<3)"),
("b.position.set(.62,y0,-.10)","b.position.set(.74,y0,-.10)"),("T_.position.set(-.58,y0-.0,.0)","T_.position.set(-.74,y0-.0,.0)"),
(".add(V(-.13,.20,.10)); g.rotation.set(-.05,.16,","  .add(V(-.10,-.02,.12)); g.rotation.set(-.05,.16,"),
("g=bai2(.46)","g=bai2(.42)"),("const up=mix(.60,.16,xu);","const up=.60; n.scale.set(1.58,1.58*mix(1,1.72,xu),1.58);"),
("[.02,1.95,6.0],[.0,1.52,0],{fov:33","[.02,1.95,6.9],[.0,1.50,0],{fov:33"),
])
sua(S+'cn8-duoi.js',[]) if False else None
import json; f='scenes/cai-nut.giong.json'; J=json.load(open(f))
if len(J)==52: J[51]['dur']=1.4; J.append({"dur":.6,"at":[],"loi":[]}); json.dump(J,open(f,'w'),ensure_ascii=False)
