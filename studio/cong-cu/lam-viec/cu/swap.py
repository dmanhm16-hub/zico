def sub(f,ps):
  s=open(f).read()
  for a,b in ps:
    assert s.count(a)>=1,(f,a); s=s.replace(a,b)
  open(f,'w').write(s)
sub('scenes/con-do.js',[
 ("import { character } from '../src/character.js';","import { nhanVat } from '../src/nhan-vat.js';"),
 ("""const MAN={shirt:'#c23a45',pants:'#2b2f4a',style:'pigtail'}, SAU={shirt:'#6b5138',beard:true,style:'cap',hat:true,blush:false,skin:'#d49468'}, ME={shirt:'#7d6aa8',style:'long',pants:'#2a2438'};""",
  """const MAN={shirt:'#d23c48',pants:'#2f3a5e',hair:'pigtail',blush:true}, SAU={shirt:'#77573c',pants:'#3a2a30',beard:true,old:true,hat:'non',hatUp:true,skin:'#dc9c70'}, ME={shirt:'#8a6fc0',hair:'long',pants:'#2a2438'};"""),
 ("const h=character(o); h.position.set(x,y,z); h.scale.setScalar(s);","const h=nhanVat(o); h.position.set(x,y,z); h.scale.setScalar(s*U);"),
 ("const h=character(o); h.position.set(0,.13,z); h.scale.setScalar(s);","const h=nhanVat(o); h.position.set(0,.13,z); h.scale.setScalar(s*U);"),
 ("const P=(h,t,s)=>h.userData.pose(t,s);","""// lời nói: độ mở miệng liên tục; đám đông (seed>0) chớp mắt lệch nhau
const noi=(t,q=0)=>Math.max(0,Math.sin(t*21+q)*.5+.42+Math.sin(t*7.3+q*2)*.35);
const P=(h,t,s={})=>{ const q=s.seed||0,o={...s,blinkAt:.35+(q*.618%1)*2.2}; if(s.mouth==='scream'||(s.mouth==='open'&&s.mood==='shock')) Object.assign(o,{mouth:'open',level:.95}); else if(s.talk||s.mouth==='open') Object.assign(o,{mouth:s.talk?s.mouth:'smile',level:noi(t,q)}); h.userData.pose(t,o); };"""),
 ("/** dựng sông","const U=.84; // đổi đơn vị v3 (đầu rộng 1) sang đơn vị cảnh\n/** dựng sông"),
 ("{skin:o,shirt:o,pants:o,hair:o,hat:true,style:'cap',blush:false}","{skin:o,shirt:o,pants:o,hairColor:o,hat:'non'}"),
 ("{shirt:'#e6e0d0',style:'cap',beard:true,blush:false}","{shirt:'#efe8d6',pants:'#4a4038',beard:true,old:true}"),
 ("walk:2.7","walk:1"),("{...SAU,hat:false}","{...SAU,hat:null,hatUp:false}"),("FOLK[i%6]","FOLK[i%FOLK.length]")])
s=open('scenes/con-do.js').read()
i=s.index("const FOLK="); j=s.index("\n",i)
s=s[:i]+"""const FOLK=[{hat:'non',hatUp:true,shirt:'#2f7480',pants:'#231a28'},{shirt:'#b2984e',pants:'#33242a'},{hat:'non',shirt:'#b83560',pants:'#2a1c38'},{braid:true,shirt:'#d08a3c',pants:'#2a2238'},{hair:'side',shirt:'#4166ac',pants:'#20243c'},{hat:'taibeo',shirt:'#87a548',pants:'#4a5a30'},{scarf:true,old:true,shirt:'#9a5a8a',pants:'#241a2c'}];"""+s[j:]
open('scenes/con-do.js','w').write(s)
