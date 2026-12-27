// Bối cảnh: trời, mặt nước phản chiếu, bùn ướt, nhà tranh, ván, tàn lửa, đèn dầu.
import * as THREE from 'three';
import { Reflector } from 'three/examples/jsm/objects/Reflector.js';

export const MOODS = {
  // màu lấy mẫu từ khung hình tham khảo bằng k-means
  night: { top:'#03082a', mid:'#06214a', low:'#0d3a5e', cloud:'#1c3f68', fog:'#0a2a48', fogD:.045, key:'#7f9fe0', keyI:1.5, hemi:'#35558f', ground:'#1a0e10', hemiI:1.7, stars:1 },
  dawn:  { top:'#7d74b4', mid:'#e58f86', low:'#f3b592', cloud:'#f6cfa6', fog:'#e79a78', fogD:.035, key:'#ffc08a', keyI:2.6, hemi:'#c79bb0', ground:'#3a1a18', hemiI:1.1, stars:0 },
};
export function rng(seed){ let s=seed>>>0; return ()=>{ s=(s+0x6D2B79F5)|0; let t=Math.imul(s^s>>>15,1|s); t=t+Math.imul(t^t>>>7,61|t)^t; return((t^t>>>14)>>>0)/4294967296; }; }
const h2=(x,y)=>{ const s=Math.sin(x*127.1+y*311.7)*43758.5453; return s-Math.floor(s); };
const vn=(x,y)=>{ const i=Math.floor(x),j=Math.floor(y); let u=x-i,v=y-j; u=u*u*(3-2*u); v=v*v*(3-2*v);
  return (h2(i,j)*(1-u)+h2(i+1,j)*u)*(1-v)+(h2(i,j+1)*(1-u)+h2(i+1,j+1)*u)*v; };
export const fbm=(x,y,o=4)=>{ let a=.5,s=0; for(let i=0;i<o;i++){ s+=a*vn(x,y); x=x*2.03+17; y=y*2.03+5; a*=.5; } return s; };
const NOISE=`float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*n(p);p=p*2.03+17.;a*=.5;}return s;}`;

export function sky(m){
  const g=new THREE.Group(), c=k=>new THREE.Color(m[k]);
  const mat=new THREE.ShaderMaterial({ side:THREE.BackSide, depthWrite:false, fog:false,
    uniforms:{ t:{value:0}, top:{value:c('top')}, mid:{value:c('mid')}, low:{value:c('fog')}, cl:{value:c('cloud')} },
    vertexShader:'varying vec3 d;void main(){d=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
    fragmentShader:`uniform float t;uniform vec3 top,mid,low,cl;varying vec3 d;${NOISE}
    void main(){vec3 v=normalize(d);float y=max(v.y,0.);vec3 c=mix(low,mid,smoothstep(0.,.18,y));c=mix(c,top,smoothstep(.18,.75,y));
    vec2 p=v.xz/(y+.22);float k=fbm(vec2(p.x*1.6+t*.03,p.y*4.));c=mix(c,cl,smoothstep(.46,.72,k)*smoothstep(.03,.2,y)*.75);
    c+=(h(gl_FragCoord.xy)-.5)*.006;gl_FragColor=vec4(c,1.);}`});
  g.add(new THREE.Mesh(new THREE.SphereGeometry(90,48,32),mat));
  if(m.stars){ const r=rng(4),p=[]; for(let i=0;i<260;i++){ const a=r()*6.283,y=.12+r()*.85,q=Math.sqrt(1-y*y); p.push(Math.cos(a)*q*85,y*85,Math.sin(a)*q*85); }
    const b=new THREE.BufferGeometry(); b.setAttribute('position',new THREE.Float32BufferAttribute(p,3));
    g.add(new THREE.Points(b,new THREE.PointsMaterial({color:'#dfe9ff',size:3.2,sizeAttenuation:false,fog:false}))); }
  g.userData.tick=t=>{ mat.uniforms.t.value=t; }; return g;
}
// Nước = gương phẳng (Reflector) + gợn sóng + sương
export function water(m,w=720,h=1280){
  const r=new Reflector(new THREE.PlaneGeometry(120,120),{ textureWidth:w/2,textureHeight:h/2,
    shader:{ uniforms:{ color:{value:null},tDiffuse:{value:null},textureMatrix:{value:null},t:{value:0},fc:{value:new THREE.Color(m.fog)},fd:{value:m.fogD},tint:{value:new THREE.Color(m.mid)},lim:{value:m.stars?.16:.62} },
    vertexShader:'uniform mat4 textureMatrix;varying vec4 u;varying vec3 w;varying float z;void main(){u=textureMatrix*vec4(position,1.);w=(modelMatrix*vec4(position,1.)).xyz;vec4 q=modelViewMatrix*vec4(position,1.);z=-q.z;gl_Position=projectionMatrix*q;}',
    fragmentShader:`uniform sampler2D tDiffuse;uniform vec3 fc,tint;uniform float t,fd,lim;varying vec4 u;varying vec3 w;varying float z;${NOISE}
    void main(){vec4 q=u;vec2 k=vec2(n(w.xz*2.+t*.6),n(w.xz*vec2(2.,5.)-t*.5))-.5;q.xy+=k*.035*q.w;
    vec3 c=texture2DProj(tDiffuse,q).rgb*.72+tint*.05;float hi=max(c.r,max(c.g,c.b));c*=min(1.,(lim+max(0.,hi-lim)*.06)/max(hi,1e-4)); /* nén bóng trăng/mặt trời */float f=1.-exp(-fd*fd*z*z);gl_FragColor=vec4(mix(c,fc,f),1.);}` }});
  r.rotation.x=-Math.PI/2; r.userData.tick=t=>{ r.material.uniforms.t.value=t; }; return r;
}
// Bùn: nhấp nhô quanh mực nước 0 => tự tạo vũng; roughness thấp => lấp lánh ánh đèn
export const mudY=(x,z)=>(fbm(x*.55+3,z*.55+9)-.5)*1.1+Math.max(0,.13-Math.abs(x)*.1);
export function mud(yfn=mudY){
  const g=new THREE.PlaneGeometry(44,60,260,340); g.rotateX(-Math.PI/2); const p=g.attributes.position;
  for(let i=0;i<p.count;i++){ const x=p.getX(i),z=p.getZ(i); p.setY(i,yfn(x,z)+(fbm(x*5,z*5,3)-.44)*.09); }
  g.computeVertexNormals();
  const N=256,d=new Uint8Array(N*N*4),H=(i,j)=>{ const a=i/N*6.283,b=j/N*6.283; return fbm(Math.cos(a)*5+20+Math.cos(b)*5,Math.sin(a)*5+20+Math.sin(b)*5,5); };
  for(let j=0;j<N;j++)for(let i=0;i<N;i++){ const e=H(i,j),n=new THREE.Vector3((e-H(i+1,j))*14,(e-H(i,j+1))*14,1).normalize(),k=(j*N+i)*4; d[k]=n.x*127+128;d[k+1]=n.y*127+128;d[k+2]=n.z*127+128;d[k+3]=255; }
  const nt=new THREE.DataTexture(d,N,N); nt.wrapS=nt.wrapT=THREE.RepeatWrapping; nt.repeat.set(14,19); nt.magFilter=THREE.LinearFilter; nt.minFilter=THREE.LinearMipmapLinearFilter; nt.generateMipmaps=true; nt.needsUpdate=true;
  const m=new THREE.Mesh(g,new THREE.MeshStandardMaterial({color:'#4a2c1c',roughness:.34,metalness:.05,normalMap:nt,normalScale:new THREE.Vector2(1.1,1.1)}));
  m.receiveShadow=true; return m;
}
const box=(w,h,d,c,r=.8)=>{ const m=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),new THREE.MeshStandardMaterial({color:c,roughness:r})); m.castShadow=m.receiveShadow=true; return m; };
export function hut(seed=1,roof='#8a6a35'){
  const g=new THREE.Group(),r=rng(seed);
  for(let i=0;i<13;i++){ if(i>4&&i<8)continue; const b=box(.29,2,.08,new THREE.Color('#7a4a22').multiplyScalar(.75+r()*.5)); b.position.set(-1.8+i*.3,1,1.4); g.add(b); }
  const w=box(3.8,2,.08,'#8a5626'); w.position.set(0,1,-1.2); g.add(w);
  for(const s of[-1,1]){ const q=box(.08,2,2.6,'#6b4020'); q.position.set(1.85*s,1,.1); g.add(q);
    for(let k=0;k<5;k++){ const t=box(4.6,.09,.62,new THREE.Color(roof).multiplyScalar(.8+r()*.35),1); t.position.set(0,2.0+k*.22,.1+s*(1.95-k*.4)); t.rotation.x=s*.52; g.add(t); }
    for(let k=0;k<46;k++){ const t=box(.03,.2+r()*.2,.03,roof,1); t.position.set(-2.25+k*.1,1.82,.1+s*2.18); t.rotation.z=(r()-.5)*.5; g.add(t); } }
  const l=new THREE.PointLight('#ff9a3c',5,6,1.8); l.position.set(0,1.3,.3); g.add(l); return g;
}
export function planks(n=26,z0=3,step=-.62,seed=3){
  const g=new THREE.Group(),r=rng(seed);
  for(let i=0;i<n;i++){ const b=box(2.5+r()*.6,.07,.44,new THREE.Color('#7b5234').multiplyScalar(.7+r()*.6),.55); b.position.set((r()-.5)*.3,.24+r()*.05,z0+i*step); b.rotation.set((r()-.5)*.05,(r()-.5)*.22,(r()-.5)*.05); g.add(b); } return g;
}
let glowTex; export const glow=()=>{ if(glowTex)return glowTex; const c=document.createElement('canvas'); c.width=c.height=128; const x=c.getContext('2d'),g=x.createRadialGradient(64,64,0,64,64,64);
  g.addColorStop(0,'rgba(255,190,100,.6)');g.addColorStop(.18,'rgba(255,130,40,.22)');g.addColorStop(.5,'rgba(255,110,25,.05)');g.addColorStop(1,'rgba(255,90,10,0)'); x.fillStyle=g;x.fillRect(0,0,128,128); return glowTex=new THREE.CanvasTexture(c); };
// Đèn dầu chai: chỉ nhân vật chính có PointLight thật, đám đông chỉ có lửa + quầng sáng
export function lamp(real=true,seed=0){
  const g=new THREE.Group();
  if(real){ const b=new THREE.Mesh(new THREE.CylinderGeometry(.075,.085,.2,20),new THREE.MeshStandardMaterial({color:'#4f8a3c',roughness:.15,transparent:true,opacity:.75,emissive:'#24400f'})); g.add(b);
    const n=new THREE.Mesh(new THREE.CylinderGeometry(.03,.07,.08,16),b.material); n.position.y=.13; g.add(n); }
  const f=new THREE.Mesh(new THREE.SphereGeometry(.045,16,12),new THREE.MeshBasicMaterial({color:new THREE.Color('#ffd590').multiplyScalar(2.6)})); f.position.y=.26; g.add(f);
  const s=new THREE.Sprite(new THREE.SpriteMaterial({map:glow(),blending:THREE.AdditiveBlending,depthWrite:false})); s.position.y=.26; g.add(s);
  let l; if(real){ l=new THREE.PointLight('#ffab62',1.5,7,1.5); l.position.set(0,.34,.22); l.castShadow=false; g.add(l); }
  g.userData.tick=t=>{ const k=1+.1*Math.sin(t*17+seed)+.07*Math.sin(t*29+seed*3); f.scale.set(1,2.1*k,1); s.scale.setScalar((real?1.0:.75)*k); if(l)l.intensity=1.5*k; }; g.userData.tick(0); return g;
}
export function sparks(n=70,seed=8){
  const r=rng(seed),a=[...Array(n)].map(()=>[r()*12-6,r()*6,r()*-9+3,r()*6.28,.15+r()*.4]),g=new THREE.BufferGeometry(),p=new Float32Array(n*3); g.setAttribute('position',new THREE.BufferAttribute(p,3));
  const o=new THREE.Points(g,new THREE.PointsMaterial({color:new THREE.Color('#ff8a3a').multiplyScalar(2),size:.03,transparent:true,depthWrite:false})); o.frustumCulled=false;
  o.userData.tick=t=>{ a.forEach((q,i)=>{ p[i*3]=q[0]+Math.sin(t*.8+q[3])*.35; p[i*3+1]=(q[1]+t*q[4])%6; p[i*3+2]=q[2]; }); g.attributes.position.needsUpdate=true; }; o.userData.tick(0); return o;
}
export function lights(m){ const g=new THREE.Group(); g.add(new THREE.HemisphereLight(m.hemi,m.ground,m.hemiI));
  const d=new THREE.DirectionalLight(m.key,m.keyI); d.position.set(-5,8,4); d.castShadow=true; d.shadow.mapSize.set(1024,1024); Object.assign(d.shadow.camera,{left:-8,right:8,top:8,bottom:-8,far:30}); d.shadow.bias=-.0008; d.shadow.normalBias=.03; d.shadow.radius=4; g.add(d); return g; }
export function sun(x=0,y=4,z=-60,r=5,c='#ffdf9e'){ const m=new THREE.Mesh(new THREE.CircleGeometry(r,64),new THREE.MeshBasicMaterial({color:new THREE.Color(c).multiplyScalar(1.7),fog:false})); m.position.set(x,y,z); return m; }

// ---- Sông nước ----
/** Bờ đất: dir=+1 đất nằm phía z>z0, dir=-1 đất nằm phía z<z0 */
export const bankY=(z0,dir)=>(x,z)=>Math.max(-1.2,Math.min(.4,(z-z0)*dir*.32+Math.sin(x*.7)*.12))+(fbm(x*.8+3,z*.8+9)-.47)*.3;
const wood=(c='#8a5830')=>new THREE.MeshStandardMaterial({color:c,roughness:.6,side:THREE.DoubleSide});
export function boat(withLamp=true){
  const g=new THREE.Group(),L=1.9,NU=28,NV=12,p=[],ix=[],rimL=[],rimR=[];
  for(let i=0;i<=NU;i++){ const u=i/NU*2-1,a=Math.abs(u),w=.64*(1-a**2.4)+.0005,top=.36+.4*a**3,bot=-.14+.42*a**3;
    for(let j=0;j<=NV;j++){ const v=j/NV*Math.PI; const x=-Math.cos(v)*w,y=top-(top-bot)*Math.pow(Math.sin(v),.6); p.push(x,y,u*L); if(!j)rimL.push(new THREE.Vector3(x,y,u*L)); if(j===NV)rimR.push(new THREE.Vector3(x,y,u*L)); } }
  for(let i=0;i<NU;i++)for(let j=0;j<NV;j++){ const a=i*(NV+1)+j,b=a+NV+1; ix.push(a,b,a+1,b,b+1,a+1); }
  const geo=new THREE.BufferGeometry(); geo.setAttribute('position',new THREE.Float32BufferAttribute(p,3)); geo.setIndex(ix); geo.computeVertexNormals();
  const h=new THREE.Mesh(geo,wood()); h.castShadow=h.receiveShadow=true; g.add(h);
  for(const r of[rimL,rimR]){ const m=new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(r),50,.035,8),wood('#a06a38')); m.castShadow=true; g.add(m); }
  for(let i=0;i<9;i++){ const b=box(1.12*(1-(Math.abs(i-4)*.29/1.9)**2)-.12-.07*Math.max(0,Math.abs(i-4)-2),.04,.27,new THREE.Color('#80522c').multiplyScalar(.8+.4*h2(i,3))); b.position.set(0,.09,-1.16+i*.29); g.add(b); }
  for(const z of[-1.2,1.2]){ const b=box(.76,.05,.2,'#94602f'); b.position.set(0,.36,z); g.add(b); }
  if(withLamp){ const q=box(.05,1.15,.05,'#4a2c18'); q.position.set(.2,.9,1.2); const a=box(.05,.05,.4,'#4a2c18'); a.position.set(.2,1.45,1.35); const l=lamp(true,3); l.position.set(.2,1.08,1.52); g.add(q,a,l); }
  g.userData.float=(t,k=1)=>{ g.position.y=.05+Math.sin(t*1.7)*.035*k; g.rotation.z=Math.sin(t*1.3)*.03*k; g.rotation.x=Math.sin(t*1.9+1)*.02*k; }; return g;
}
export function rope(r=.035,knots=0,color='#b08a52'){
  const g=new THREE.Group(),mat=new THREE.MeshStandardMaterial({color,roughness:.95}),m=new THREE.Mesh(new THREE.BufferGeometry(),mat); m.castShadow=true; m.frustumCulled=false; g.add(m); const ks=[...Array(knots)].map(()=>{ const k=new THREE.Mesh(new THREE.SphereGeometry(r*2.3,14,10),mat); g.add(k); return k; });
  g.userData.set=pts=>{ const c=new THREE.CatmullRomCurve3(pts.map(q=>new THREE.Vector3(...q))); m.geometry.dispose(); m.geometry=new THREE.TubeGeometry(c,70,r,8); ks.forEach((k,i)=>c.getPoint((i+1)/(knots+1),k.position)); }; return g;
}
export function palm(seed=1,h=4.5){
  const g=new THREE.Group(),r=rng(seed),b=(r()-.5)*1.6,c=new THREE.CatmullRomCurve3([[0,0,0],[b*.2,h*.4,0],[b*.6,h*.75,0],[b,h,0]].map(q=>new THREE.Vector3(...q)));
  g.add(new THREE.Mesh(new THREE.TubeGeometry(c,20,.1,8),wood('#4b3524'))); const lm=new THREE.MeshStandardMaterial({color:'#2c5a34',roughness:.8,side:THREE.DoubleSide});
  for(let i=0;i<11;i++){ const a=i/11*6.283+r()*.3,P=[],I=[],S=9,len=1.6+r()*.5; for(let k=0;k<=S;k++){ const u=k/S,d=u*len,y=.45*u-1.25*u*u,w=.24*Math.sin(Math.PI*Math.min(1,u*.9+.1))*(k%2?1:.55); P.push(d,y,-w,d,y+.05,0,d,y,w); if(k<S){ const q=k*3; I.push(q,q+3,q+1,q+3,q+4,q+1,q+1,q+4,q+2,q+4,q+5,q+2); } }
    const e=new THREE.BufferGeometry(); e.setAttribute('position',new THREE.Float32BufferAttribute(P,3)); e.setIndex(I); e.computeVertexNormals(); const l=new THREE.Mesh(e,lm); l.position.set(b,h,0); l.rotation.y=a; g.add(l); } return g;
}
export function reeds(n,area,yfn,seed=5){ const r=rng(seed),geo=new THREE.ConeGeometry(.022,1,4); geo.translate(0,.5,0); const m=new THREE.InstancedMesh(geo,new THREE.MeshStandardMaterial({color:'#4c6a3a',roughness:.9}),n),o=new THREE.Object3D();
  for(let i=0;i<n;i++){ const x=area[0]+r()*(area[1]-area[0]),z=area[2]+r()*(area[3]-area[2]); o.position.set(x,Math.max(-.05,yfn(x,z)-.05),z); o.rotation.set((r()-.5)*.4,r()*6,(r()-.5)*.4); o.scale.set(1,.5+r()*1.1,1); o.updateMatrix(); m.setMatrixAt(i,o.matrix); } m.frustumCulled=false; return m; }
let mistTex; export function mist(n=10,color='#7fa6cf',op=.16,area=[-7,7,-14,1],seed=6){ if(!mistTex){ const c=document.createElement('canvas'); c.width=c.height=128; const x=c.getContext('2d'),g=x.createRadialGradient(64,64,0,64,64,64); g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.5,'rgba(255,255,255,.35)');g.addColorStop(1,'rgba(255,255,255,0)'); x.fillStyle=g;x.fillRect(0,0,128,128); mistTex=new THREE.CanvasTexture(c); }
  const G=new THREE.Group(),r=rng(seed),a=[...Array(n)].map(()=>{ const s=new THREE.Sprite(new THREE.SpriteMaterial({map:mistTex,color,opacity:op,depthWrite:false,fog:false})); s.scale.set(5+r()*4,1.1+r()*1.1,1); const x=area[0]+r()*(area[1]-area[0]); s.position.set(x,.35+r()*.5,area[2]+r()*(area[3]-area[2])); G.add(s); return [s,x,r()*6]; });
  G.userData.tick=t=>a.forEach(([s,x,q])=>{ s.position.x=x+Math.sin(t*.25+q)*1.2; }); return G; }

/** Nước bắn từ mũi đò: giọt kéo dài theo hướng bay + bụi nước mềm + vòng gợn lan. set(t,z) với z = vị trí mũi đò */
export function splash(n=260,seed=2){
  const g=new THREE.Group(),r=rng(seed),up=new THREE.Vector3(0,1,0),v=new THREE.Vector3(),o=new THREE.Object3D();
  const dm=new THREE.InstancedMesh(new THREE.SphereGeometry(1,10,8),new THREE.ShaderMaterial({transparent:true,depthWrite:false, // giọt trong: tâm gần như trong suốt, viền sáng (fresnel) + đốm phản chiếu
    vertexShader:'varying vec3 n,e;void main(){mat4 m=modelViewMatrix*instanceMatrix;vec4 p=m*vec4(position,1.);n=normalize(mat3(m)*normal);e=normalize(-p.xyz);gl_Position=projectionMatrix*p;}',
    fragmentShader:'varying vec3 n,e;void main(){vec3 N=normalize(n);float f=pow(1.-max(dot(N,e),0.),2.);float s=pow(max(dot(N,normalize(vec3(-.45,.75,.6))),0.),40.);vec3 c=mix(vec3(.10,.26,.46),vec3(.50,.72,.95),f)+s*1.2;gl_FragColor=vec4(c,clamp(.16+f*.6+s,0.,1.));}'}),n); dm.frustumCulled=false; g.add(dm);
  const D=[...Array(n)].map(()=>{ const s=r()<.5?-1:1,p=r(); return {x:s*(.25+r()*.25),vx:s*(.35+r()*1.9),vy:.9+p*p*3.4,vz:.2+r()*1.1,z:-r()*.9,d:r(),s:.006+r()**3*.026}; });
  mist(0); const S=[...Array(26)].map((_,i)=>{ const s=new THREE.Sprite(new THREE.SpriteMaterial({map:mistTex,color:'#cfe6ff',transparent:true,depthWrite:false})),k=i%2?1:-1; g.add(s); return {s,k,d:r(),vx:.5+r()*1.1,vy:.5+r()*.9,z:-r()*.8}; });
  const R=[...Array(5)].map((_,i)=>{ const m=new THREE.Mesh(new THREE.RingGeometry(.982,1,96),new THREE.MeshBasicMaterial({color:'#a9cdf0',transparent:true,depthWrite:false,side:THREE.DoubleSide})); m.rotation.x=-Math.PI/2; g.add(m); return {m,d:i/5}; });
  g.userData.set=(t,z)=>{ D.forEach((q,i)=>{ const L=(q.vy*2)/6.5+.05,a=((t+q.d*L)%L),vy=q.vy-6.5*a; v.set(q.vx,vy,q.vz); const sp=v.length(); o.position.set(q.x+q.vx*a,.04+q.vy*a-3.25*a*a,z+q.z+q.vz*a); o.quaternion.setFromUnitVectors(up,v.normalize()); const s=q.s*(1-.4*a/L); o.scale.set(s,s*(1+sp*.28),s); o.updateMatrix(); dm.setMatrixAt(i,o.matrix); }); dm.instanceMatrix.needsUpdate=true;
    S.forEach(q=>{ const L=.75,a=(t+q.d*L)%L,k=a/L; q.s.position.set(q.k*(.3+q.vx*a),.08+q.vy*a-1.1*a*a,z+q.z+.3*a); q.s.scale.setScalar(.3+k*.8); q.s.material.opacity=.15*(1-k)*Math.min(1,k*8); });
    R.forEach(q=>{ const k=(t*.8+q.d)%1; q.m.position.set(0,.03,z-.7); q.m.scale.set(.5+k*2,.7+k*2.2,1); q.m.material.opacity=.3*(1-k)**1.5*Math.min(1,k*6); }); }; g.userData.set(0,0); return g;
}
