// Nhân vật "đầu tròn": khối 3D trơn + viền vỏ lật ngược (inverted hull) + mặt 2D dán trước đầu.
import * as THREE from 'three';
import { V4, vien4 } from './ve4.js';
import { V5 } from './ve5.js';
const INK='#160a0c';
export const std=(c,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:.78,...o});
export const flat=(c,e=.0)=>new THREE.MeshStandardMaterial({color:c,roughness:.9,emissive:c,emissiveIntensity:e,side:THREE.DoubleSide});
export const ink=()=>new THREE.MeshBasicMaterial({color:INK,side:THREE.DoubleSide});
export function hullMat(w,c){ if(V4.on)w*=.82; if(V5.on)w*=.80; const m=new THREE.MeshBasicMaterial({color:c||INK,side:THREE.BackSide}); m.onBeforeCompile=s=>{ s.vertexShader=s.vertexShader.replace('#include <begin_vertex>',`vec3 transformed=position+normalize(normal)*${w.toFixed(4)};`); }; m.customProgramCacheKey=()=>'hull'+w; return m; }
export function outlined(geo,mat,w=.018){ const g=new THREE.Group(),a=new THREE.Mesh(geo,mat); a.castShadow=true; g.add(a,new THREE.Mesh(geo,hullMat(w,V4.on&&mat.color&&!mat.map&&!mat.vertexColors?vien4(mat.color):undefined))); return g; }
export const ellipse=(rx,ry,s=40)=>{ const g=new THREE.CircleGeometry(1,s); g.scale(rx,ry,1); return g; };
export const shape=(pts)=>{ const s=new THREE.Shape(); pts(s); return new THREE.ShapeGeometry(s,20); };
export const line=(pts,r)=>new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(p=>new THREE.Vector3(p[0],p[1],0))),20,r,6);

function mouths(){
  const M={}, add=(k,...m)=>{ const g=new THREE.Group(); m.forEach(([geo,mat,x=0,y=0,z=0])=>{ const q=new THREE.Mesh(geo,mat); q.position.set(x,y,z); g.add(q); }); M[k]=g; };
  const red=flat('#7d0f16',.15),pink=flat('#ec6a78',.2),white=flat('#fff4e8',.3);
  add('flat',[line([[-.055,0],[.055,0]],.011),ink()]);
  add('smile',[line([[-.1,.03],[-.05,-.025],[.05,-.025],[.1,.03]],.013),ink()]);
  add('sad',[line([[-.07,-.03],[0,.02],[.07,-.03]],.012),ink()]);
  add('wavy',[line([[-.09,0],[-.06,.025],[-.03,-.02],[0,.025],[.03,-.02],[.06,.025],[.09,0]],.011),ink()]);
  add('talk',[ellipse(.085,.05),ink()],[ellipse(.07,.036),red,0,0,.003],[ellipse(.05,.013),white,0,.022,.005],[ellipse(.04,.014),pink,0,-.02,.005]);
  add('open',[ellipse(.085,.09),ink()],[ellipse(.069,.074),red,0,0,.003],[ellipse(.045,.032),pink,0,-.04,.005]);
  add('scream',[ellipse(.085,.115),ink(),0,-.035],[ellipse(.068,.098),red,0,-.035,.003],[ellipse(.046,.042),pink,0,-.085,.005]);
  const tg=shape(s=>{ s.moveTo(-.09,-.035);s.lineTo(.09,-.035);s.lineTo(.09,.035);s.lineTo(-.09,.035); });
  add('teeth',[ellipse(.115,.06),ink()],[tg,white,0,0,.003],...[-.045,0,.045].map(x=>[line([[x,-.035],[x,.035]],.004),ink(),0,0,.005]));
  return M;
}
function limb(color,r){ const g=new THREE.Group(),a=new THREE.Mesh(new THREE.BufferGeometry(),std(color)),b=new THREE.Mesh(new THREE.BufferGeometry(),new THREE.MeshBasicMaterial({color:INK,side:THREE.BackSide})); a.castShadow=true; g.add(a,b);
  g.userData.set=(p,q,bend)=>{ const mid=p.clone().add(q).multiplyScalar(.5).add(bend),c=new THREE.CatmullRomCurve3([p,p.clone().lerp(mid,.75),q.clone().lerp(mid,.75),q]);
    a.geometry.dispose();b.geometry.dispose();a.geometry=new THREE.TubeGeometry(c,14,r,12);b.geometry=new THREE.TubeGeometry(c,14,r+.017,12); }; return g; }

const V=(x,y,z)=>new THREE.Vector3(x,y,z);
export function character(o={}){
  const c={skin:'#e2a273',shirt:'#8fb0d6',pants:'#33415e',hair:'#1d1020',style:'spiky',hat:false,beard:false,blush:true,...o};
  const root=new THREE.Group(),bob=new THREE.Group(),head=new THREE.Group(),face=new THREE.Group(); root.add(bob);
  // thân quả trứng
  const bg=new THREE.SphereGeometry(.31,36,28); bg.scale(1,1.42,.72); { const p=bg.attributes.position; for(let i=0;i<p.count;i++){ const y=p.getY(i),k=1-.2*Math.max(0,y/.44); p.setX(i,p.getX(i)*k);p.setZ(i,p.getZ(i)*k);} bg.computeVertexNormals(); }
  const body=outlined(bg,std(c.shirt)); body.position.y=.82; bob.add(body);
  const onBody=(geo,m,x,y)=>{ const q=new THREE.Mesh(geo,m); const k=Math.max(0,1-(x/.3)**2-((y-.82)/.44)**2); q.position.set(x,y,.223*Math.sqrt(k)+.012); bob.add(q); };
  const seam=new THREE.MeshBasicMaterial({color:new THREE.Color(c.shirt).multiplyScalar(.28)});
  for(const y of[1.0,.85,.7]) onBody(new THREE.SphereGeometry(.014,10,8),ink(),0,y);
  onBody(line([[-.09,.08],[0,-.03],[.09,.08]],.008),seam,0,1.12);
  for(const s of[-1,1]) onBody(line([[-.055,.05],[-.055,-.055],[.055,-.055],[.055,.05],[-.055,.05]].map(p=>p),.005),seam,.13*s,.72);
  // đầu
  head.position.y=1.62; bob.add(head);
  const hg=new THREE.SphereGeometry(.42,48,36); hg.scale(1,1.02,.72); head.add(outlined(hg,std(c.skin),.02));
  const hair=std(c.hair,{roughness:.55});
  const hc=new THREE.SphereGeometry(.445,48,24,0,Math.PI*2,0,Math.PI*.5); hc.scale(1,1.02,.8); { const p=hc.attributes.position; // đường chân tóc nhọn ở giữa trán, thấp dần về hai bên
    for(let i=0;i<p.count;i++){ const y=p.getY(i); if(y<.27){ const x=p.getX(i),f=p.getZ(i)>-.05?.27-Math.abs(x)*.5:-.12; p.setY(i,f+(y/.27)*(.27-f)); } } hc.computeVertexNormals(); }
  const cap=new THREE.Mesh(hc,hair); hair.side=THREE.DoubleSide; cap.castShadow=true; head.add(cap,new THREE.Mesh(hc,hullMat(.014)));
  if(c.style==='spiky') [-.24,-.13,-.02,.1,.21].forEach((x,i)=>{ const s=new THREE.ConeGeometry(.065,.27,14); const m=outlined(s,std(c.hair,{roughness:.55}),.012); m.position.set(x,.47-Math.abs(x)*.28,0); m.rotation.z=-x*2.6+(i%2?.18:-.12); head.add(m); });
  if(c.style==='pigtail') for(const s of[-1,1]){ const t=new THREE.SphereGeometry(.13,20,16); t.scale(.8,1.5,.8); const m=outlined(t,std(c.hair,{roughness:.55}),.014); m.position.set(s*.47,-.06,-.02); m.rotation.z=s*.45; const b=outlined(new THREE.SphereGeometry(.055,14,10),std('#e8b23a'),.01); b.position.set(s*.42,.12,.03); head.add(m,b); }
  if(c.style==='long'){ const s=new THREE.SphereGeometry(.46,36,26); s.scale(1.02,1.25,.6); const m=outlined(s,std(c.hair)); m.position.set(0,-.12,-.13); head.add(m); }
  if(c.style==='scarf'){ const s=new THREE.SphereGeometry(.47,40,30); s.scale(1.02,1.05,.7); const m=outlined(s,std(c.hair)); m.position.z=-.09; head.add(m); }
  if(c.hat){ const pts=[[.56,0],[.4,.12],[.22,.25],[.02,.38]].map(p=>new THREE.Vector2(...p)); const m=outlined(new THREE.LatheGeometry(pts.reverse(),40),std('#efbd84',{side:THREE.DoubleSide}),.014); m.position.y=.2; head.add(m);
    for(const k of[.18,.4,.62,.84]){ const t=new THREE.Mesh(new THREE.TorusGeometry(.56*k+.02,.005,6,40),ink()); t.rotation.x=Math.PI/2; t.position.y=.2+.385*(1-k); head.add(t);} }
  // mặt 2D: mọi chi tiết bám theo mặt cong
  head.add(face); const fz=(x,y)=>.302*Math.sqrt(Math.max(0,1-(x/.42)**2-(y/.43)**2));
  const put=(obj,x,y,z=.012,p=face)=>{ obj.position.set(x,y,fz(x,y)+z); obj.rotation.y=x*.75; p.add(obj); return obj; };
  const eyes=[-1,1].map(s=>{ const g=new THREE.Group(),op=new THREE.Group(),bl=new THREE.Mesh(line([[-.065,0],[.065,0]],.012),ink()),sq=new THREE.Mesh(line([[-.055*s,.045],[.05*s,0],[-.055*s,-.045]].reverse(),.012),ink());
    op.add(new THREE.Mesh(ellipse(.1,.1),ink())); const w=new THREE.Mesh(ellipse(.085,.085),flat('#fff6ea',.35)); w.position.z=.004; op.add(w);
    const p=new THREE.Group(); p.position.z=.008; p.add(new THREE.Mesh(ellipse(.034,.036),ink())); const hl=new THREE.Mesh(ellipse(.012,.012),new THREE.MeshBasicMaterial({color:'#fff'})); hl.position.set(-.012,.014,.003); p.add(hl); op.add(p);
    g.add(op,bl,sq); put(g,.115*s,.0,.03); return {g,op,bl,sq,p,s}; });
  const bm=c.beard||c.style==='scarf'?flat('#efe3d3',.1):ink();
  const brows=[-1,1].map(s=>put(new THREE.Mesh(line([[-.06,0],[0,.012],[.06,0]],.014),bm),.12*s,.135,.03));
  put(new THREE.Mesh(line([[0,.03],[.006,-.03]],.009),std(new THREE.Color(c.skin).multiplyScalar(.6))),0,-.075);
  if(c.blush) for(const s of[-1,1]) put(new THREE.Mesh(ellipse(.055,.036),new THREE.MeshStandardMaterial({color:'#ff7d63',transparent:true,opacity:.55})),.23*s,-.11,.02);
  const M=mouths(),mg=put(new THREE.Group(),0,-.2,.022); Object.values(M).forEach(m=>mg.add(m));
  if(c.beard){ const b=shape(s=>{ s.moveTo(-.16,0);s.quadraticCurveTo(0,-.06,.16,0);s.lineTo(.03,-.36);s.quadraticCurveTo(0,-.4,-.03,-.36); }); const w=flat('#f3e7d6',.12),bk=new THREE.Mesh(b,ink()),f=new THREE.Mesh(b,w); bk.scale.set(1.14,1.09,1);bk.position.set(0,-.255,.27);f.position.set(0,-.262,.275);face.add(bk,f);
    for(const s of[-1,1]) put(new THREE.Mesh(line([[0,.012],[.08*s,0],[.15*s,-.05]],.022),w),0,-.145,.03); }
  const drop=put(new THREE.Mesh(shape(s=>{ s.moveTo(0,.06);s.bezierCurveTo(.05,-.01,.035,-.05,0,-.05);s.bezierCurveTo(-.035,-.05,-.05,-.01,0,.06); }),flat('#9fd0ff',.45)),-.2,.15,.1);
  // tay chân ống mềm
  const aL=limb(c.shirt,.062),aR=limb(c.shirt,.062),lL=limb(c.pants,.06),lR=limb(c.pants,.06); bob.add(aL,aR); root.add(lL,lR);
  const hand=()=>outlined(new THREE.SphereGeometry(.072,20,16),std(c.skin),.015),hL=hand(),hR=hand(); bob.add(hL,hR);
  const foot=()=>{ const g=new THREE.SphereGeometry(.085,18,12); g.scale(1,.55,1.5); return outlined(g,std('#3a1a1a'),.012); },fL=foot(),fR=foot(); root.add(fL,fR);
  const hold=new THREE.Group(); hR.add(hold); hold.position.set(0,.1,.07);
  const POSE={ idle:{l:[-.42,.62,.08],r:[.42,.62,.08]}, lamp:{l:[-.44,.62,.08],r:[.27,.86,.34]}, panic:{l:[-.5,1.42,.1],r:[.5,1.42,.1]}, wave:{l:[-.42,.62,.08],r:[.5,1.5,.1]}, pull:{l:[-.1,.98,.42],r:[.1,.9,.46]}, think:{l:[-.42,.62,.08],r:[.12,1.3,.34]} };
  const lerp=(a,b,k)=>a.map((v,i)=>v+(b[i]-v)*k);
  root.userData={ hold, head, face,
    /** t giây; s:{pose,from,k,walk(tốc độ),mood,mouth,talk,look:[x,y],tilt,sweat,shake,seed} */
    pose(t,s={}){ s={pose:'idle',walk:0,mouth:'flat',mood:'calm',look:[0,0],tilt:0,sweat:false,shake:0,seed:0,...s};
      const ph=t*s.walk*Math.PI*2, w=s.walk?1:0, br=Math.sin(t*2.6+s.seed);           // chu kỳ bước ~0.47s = 2.1 bước/giây
      bob.position.set(s.shake*Math.sin(t*55)*.02, w?Math.abs(Math.sin(ph))*.045:0, 0); bob.rotation.z=w*Math.sin(ph)*.035; body.scale.y=1+br*.012;
      head.position.y=1.62+br*.008; head.rotation.z=s.tilt+w*Math.sin(ph+.6)*.05; head.rotation.y=s.look[0]*.25;
      let P=POSE[s.pose]; if(s.from){ const k=s.k<1?1-Math.pow(1-s.k,3)*Math.cos(s.k*7):1; P={l:lerp(POSE[s.from].l,P.l,k),r:lerp(POSE[s.from].r,P.r,k)}; }
      const sw=w*Math.sin(ph); let l=V(...P.l),r=V(...P.r); if(s.pose==='idle'){ l.y+=.16*w+sw*.2; l.z+=sw*.15; r.y+=.16*w-sw*.2; r.z-=sw*.15; } if(s.pose==='panic'){ l.y+=Math.sin(t*16)*.05; r.y-=Math.sin(t*16)*.05; } bob.rotation.x=0; if(s.pose==='pull'){ const q=Math.sin(t*3.6+s.seed*.15); l.z+=q*.09; r.z+=q*.09; bob.rotation.x=-.1+q*.09; } if(s.pose==='wave') r.x+=Math.sin(t*9)*.09;
      hL.position.copy(l);hR.position.copy(r); aL.userData.set(V(-.16,1.03,0),l,V(-.13,-.02,0)); aR.userData.set(V(.16,1.03,0),r,V(s.pose==='think'?.2:.13,-.02,0));
      [[lL,fL,-1],[lR,fR,1]].forEach(([L,F,q])=>{ const a=w*Math.sin(ph+(q>0?Math.PI:0)),up=w*Math.max(0,Math.cos(ph+(q>0?Math.PI:0)))*.11; const f=V(.12*q+a*.05,.06+up,a*.24); F.position.set(f.x,f.y-.01,f.z+.04); L.userData.set(V(.11*q,.5+bob.position.y,0),f,V(0,0,.05+up*.6)); });
      const bk=((t+s.seed*1.7+1.1)%2.7)<.15, sh=s.mood==='squint', wide=s.mood==='shock'?1.1:1;
      eyes.forEach(e=>{ e.op.visible=!bk&&!sh; e.bl.visible=bk&&!sh; e.sq.visible=sh; e.op.scale.setScalar(wide); e.p.scale.setScalar(s.mood==='shock'?.72:1); e.p.position.x=s.look[0]*.036; e.p.position.y=s.look[1]*.036; });
      const br2={calm:[0,0],shock:[.035,.3],worry:[.02,.38],angry:[-.012,-.5],happy:[.025,.1],squint:[-.01,-.4]}[s.mood]; brows.forEach((b,i)=>{ const q=i?1:-1; b.position.y=.135+br2[0]; b.rotation.z=-q*br2[1]; });
      let m=s.mouth; if(s.talk) m=(s.mood==='shock'?['open','talk','scream','open','talk','scream']:['talk','flat','open','talk','smile','open'])[Math.floor(t*9+s.seed)%6]; for(const k in M) M[k].visible=k===m;
      drop.visible=s.sweat; drop.position.y=.15-((t*.35)%1)*.07; } };
  root.userData.pose(0); return root;
}
