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
    shader:{ uniforms:{ color:{value:null},tDiffuse:{value:null},textureMatrix:{value:null},t:{value:0},fc:{value:new THREE.Color(m.fog)},fd:{value:m.fogD},tint:{value:new THREE.Color(m.mid)} },
    vertexShader:'uniform mat4 textureMatrix;varying vec4 u;varying vec3 w;varying float z;void main(){u=textureMatrix*vec4(position,1.);w=(modelMatrix*vec4(position,1.)).xyz;vec4 q=modelViewMatrix*vec4(position,1.);z=-q.z;gl_Position=projectionMatrix*q;}',
    fragmentShader:`uniform sampler2D tDiffuse;uniform vec3 fc,tint;uniform float t,fd;varying vec4 u;varying vec3 w;varying float z;${NOISE}
    void main(){vec4 q=u;vec2 k=vec2(n(w.xz*2.+t*.6),n(w.xz*vec2(2.,5.)-t*.5))-.5;q.xy+=k*.035*q.w;
    vec3 c=texture2DProj(tDiffuse,q).rgb*.72+tint*.05;float f=1.-exp(-fd*fd*z*z);gl_FragColor=vec4(mix(c,fc,f),1.);}` }});
  r.rotation.x=-Math.PI/2; r.userData.tick=t=>{ r.material.uniforms.t.value=t; }; return r;
}
// Bùn: nhấp nhô quanh mực nước 0 => tự tạo vũng; roughness thấp => lấp lánh ánh đèn
export const mudY=(x,z)=>(fbm(x*.55+3,z*.55+9)-.5)*1.1+Math.max(0,.13-Math.abs(x)*.1);
export function mud(){
  const g=new THREE.PlaneGeometry(44,60,260,340); g.rotateX(-Math.PI/2); const p=g.attributes.position;
  for(let i=0;i<p.count;i++){ const x=p.getX(i),z=p.getZ(i); p.setY(i,mudY(x,z)+(fbm(x*5,z*5,3)-.44)*.09); }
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
let glowTex; const glow=()=>{ if(glowTex)return glowTex; const c=document.createElement('canvas'); c.width=c.height=128; const x=c.getContext('2d'),g=x.createRadialGradient(64,64,0,64,64,64);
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
