// Đo chân nhân vật so với mặt đứng ở mọi cảnh: lún, hở, bị đất che. Gọi qua soat-chan.mjs
import * as THREE from 'three'; import { film } from 'film';
const V=(...a)=>new THREE.Vector3(...a);
window.soat=(W,H,moc)=>{ const O=[]; let a=0; film.shots.forEach((sh,i)=>{ const sc=new THREE.Scene(),c=new THREE.PerspectiveCamera(sh.fov||38,W/H,.12,200),up=sh.build(sc,c),m=sh.at?.map(q=>q[0])??[]; let kq={};
  for(const f of moc){ const t=sh.dur*f; up(t,f,m); sc.updateMatrixWorld(true); c.updateMatrixWorld(true); const N=[]; sc.traverseVisible(o=>{ if(o.userData.pose&&o.userData.an)N.push(o); });
    const X=[]; const di=(o)=>{ if(!o.visible||N.includes(o))return; if(o.isMesh&&!o.isInstancedMesh&&!o.isReflector&&!o.material?.transparent)X.push(o); o.children.forEach(di); }; di(sc);
    N.forEach((h,j)=>{ let trong=0,che=0,lun=[]; const s=h.getWorldScale(V()).y; for(const F of h.userData.an.chan.slice(2)){ if(!F.visible)continue; const p=F.getWorldPosition(V()),b=new THREE.Box3().setFromObject(F),q=p.clone().project(c); if(Math.abs(q.x)>1||Math.abs(q.y)>1||q.z>1)continue; trong++;
        const r=new THREE.Raycaster(V(p.x,b.min.y+.40*s,p.z),V(0,-1,0),0,2.5),x=r.intersectObjects(X,false)[0]; lun.push(x?x.point.y-b.min.y:-9); if(x&&x.point.y-b.min.y>.04)kq[j]&&(kq[j].vao=(x.object.userData.dat?'DAT':x.object.geometry.type));
        const d=V(p.x,b.max.y-.01,p.z),n=d.clone().sub(c.position),L=n.length(),r2=new THREE.Raycaster(c.position.clone(),n.normalize(),.12,L-.10); const e=r2.intersectObjects(X.filter(o=>o.userData.dat),false)[0]; if(e)che++; }
      if(!trong)return; const k=kq[j]??={lun:-9,ho:9,che:0,n:0}; k.lun=Math.max(k.lun,...lun); k.ho=Math.min(k.ho,-Math.max(...lun)); k.che+=che; k.n+=trong; }); }
  for(const j in kq){ const k=kq[j]; O.push([i+1,+j,+k.lun.toFixed(3),+k.ho.toFixed(3),k.che,k.n,k.vao||'']); } a+=sh.dur; }); return O; };
