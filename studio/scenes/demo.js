// Cảnh mẫu GỐC (truyện và nhân vật tự nghĩ) để kiểm chứng công thức. Sửa file này để làm phim mới.
import * as THREE from 'three';
import { MOODS, sky, water, mud, mudY, hut, planks, lamp, denTreo, sparks, lights, sun, rng } from '../src/world.js';
import { character } from '../src/character.js';
const ease=k=>k<0?0:k>1?1:k*k*(3-2*k);
const TI={shirt:'#4fa39a',pants:'#3b3350',style:'spiky'}, ONG={shirt:'#6d5a48',beard:true,style:'cap',blush:false,skin:'#d99a6c'};
const CROWD=['#7a5a34','#2f5a63','#8a2f45','#56652f'];
const at=(o,x,z,s=1)=>{ o.position.set(x,Math.max(0,mudY(x,z)),z); o.scale.setScalar(s); return o; };
function set(sc,m,o={}){ sc.fog=new THREE.FogExp2(m.fog,m.fogD); sc.background=new THREE.Color(m.fog); sc.add(sky(m),water(m),mud(),lights(m)); if(m.stars)sc.add(sparks()); if(o.huts)[[-4.2,-3.5,.5,1],[4.3,-5,-.5,2],[-5,-10,.4,3],[5,-11.5,-.4,4]].forEach(([x,z,r,s])=>{ const h=hut(s,s%2?'#8a6a35':'#8a2a20'); h.position.set(x,0,z); h.rotation.y=r; sc.add(h); }); }
function crowd(sc,n,x0=2.1,z0=-1,dz=1.25,lit=true){ const a=[],r=rng(5); for(let i=0;i<n;i++)for(const s of[-1,1]){ const c=character({shirt:CROWD[(i*2+(s>0?1:0))%4],style:'cap',hat:r()>.55,blush:false}); at(c,s*(x0+r()*.35),z0-i*dz,.8+r()*.12); c.rotation.y=-s*.35; if(lit){ const l=denTreo(false,i); c.userData.hold.add(l);} c.userData.pose(r()*3,{pose:'lamp',seed:i}); a.push(c); sc.add(c);} return a; }
const cam=(c,p,l)=>{ c.position.set(...p); c.lookAt(...l); }, mix=(a,b,k)=>a.map((v,i)=>v+(b[i]-v)*k);

export const film={
  captions:[[.05,.65,'Nửa đêm,'],[.65,1.35,'cậu Tí thấy'],[1.35,2.35,'cả làng thắp đèn.'],[2.5,3.1,'Không ai'],[3.1,3.9,'nói một lời.'],[4.05,4.7,'Ông ơi, làng'],[4.7,5.6,'mình bị sao thế?'],[5.75,6.4,'Hoá ra'],[6.4,7.2,'họ đang soi đường'],[7.2,8.1,'cho người về.'],[8.3,8.9,'Trời sáng,'],[8.9,9.7,'ai cũng về tới nhà.']],
  cards:[{at:5.9,dur:2.1,title:'100 ngọn đèn',sub:'thắp trong một đêm'}],
  shots:[
  { dur:2.4, fov:36, build(sc,c){ const m=MOODS.night; set(sc,m,{huts:1}); crowd(sc,4,2,-3.2,1.7); const h=character(TI),l=denTreo(true); h.userData.hold.add(l); sc.add(h);
      return (t,k)=>{ const z=-1.2+t*.75; h.position.set(-.15,.12,z); h.userData.pose(t,{pose:'lamp',walk:2.1,mouth:'flat',mood:t>1.3?'worry':'calm',look:[Math.sin(t*2)*.8,.1],sweat:t>1.3}); cam(c,[.25,1.25,z+5.6-k*.7],[0,1.62,z]); }; } },
  { dur:1.55, fov:30, build(sc,c){ const m=MOODS.night; set(sc,m); const a=[[-.95,0,ONG],[.05,.35,{shirt:'#7a5a34',style:'cap',blush:false}],[1.0,-.1,{shirt:'#8a2f45',style:'cap',hat:true,blush:false}]].map(([x,z,o],i)=>{ const h=at(character(o),x,z); h.userData.hold.add(denTreo(true,i)); sc.add(h); return h; }); crowd(sc,5,1.4,-1.5);
      return (t,k)=>{ a.forEach((h,i)=>h.userData.pose(t,{pose:'lamp',seed:i,look:[0,0]})); cam(c,[-.5+k*.7,1.5,6.2],[0,1.62,0]); }; } },
  { dur:1.7, fov:26, build(sc,c){ const m=MOODS.night; set(sc,m,{huts:1}); crowd(sc,4,2.2,-3); const h=at(character(TI),0,0),l=new THREE.PointLight('#ffab62',2.4,6,1.6); l.position.set(.9,1.1,1.2); sc.add(h,l);
      return (t,k)=>{ h.userData.pose(t,{pose:'panic',from:'idle',k:Math.min(1,t/.3),mood:'shock',mouth:t<.15||t>1.5?'open':undefined,talk:t>=.15&&t<=1.5,sweat:true,shake:t<.35?1:0,tilt:Math.sin(t*5)*.05}); const q=1-Math.pow(1-Math.min(1,t/.35),3); cam(c,[0,1.55,6.4-q*1.5-k*.3],[0,1.68,0]); }; } },
  { dur:2.55, fov:42, bloom:.42, build(sc,c){ const m=MOODS.night; set(sc,m,{huts:1}); sc.add(planks(34,3)); crowd(sc,15,1.75,1,1.15); const h=at(character(TI),0,.5,.9); h.position.y=.28; sc.add(h); for(const z of[1,-3,-8,-14])for(const s of[-1,1]){ const l=new THREE.PointLight('#ff9d50',4,6,1.4); l.position.set(s*1.5,1.5,z); sc.add(l); }
      return (t,k)=>{ h.userData.pose(t,{mood:'shock',mouth:'open',look:[0,.6]}); h.rotation.y=.4; const e=ease(k); cam(c,mix([.5,1.7,5],[2.6,6.2,8.4],e),mix([0,1.6,0],[0,.9,-4.5],e)); }; } },
  { dur:1.8, fov:36, bloom:.25, build(sc,c){ const m=MOODS.dawn; set(sc,m,{huts:1}); sc.add(planks(34,3),sun(5,13,-60,4.5)); crowd(sc,7,1.9,-1,1.4,false); const a=at(character(TI),-.5,.3),b=at(character(ONG),.55,.1); a.position.y=b.position.y=.28; const l=new THREE.PointLight('#ffc79a',3,8,1.5); l.position.set(1.5,2.2,3); sc.add(a,b,l);
      return (t,k)=>{ a.userData.pose(t,{pose:'wave',mood:'happy',mouth:'smile'}); b.userData.pose(t,{mood:'happy',mouth:'smile',seed:2,look:[-.6,0]}); cam(c,[0,1.6+k*.5,5.6+k*1.3],[0,1.75,0]); }; } } ]
};
