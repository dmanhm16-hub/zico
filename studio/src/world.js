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
    g.add(new THREE.Points(b,new THREE.PointsMaterial({color:'#dfe9ff',size:3.2,sizeAttenuation:false,fog:false,depthWrite:false}))); g.children.at(-1).layers.set(1); /* lớp 1: chỉ máy quay thấy, nước không phản chiếu thành mảng vụn */ }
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
  r.rotation.x=-Math.PI/2; r.userData.tick=t=>{ r.material.uniforms.t.value=t; }; const goc=r.onBeforeRender; r.onBeforeRender=(R,S,c)=>{ c.layers.disable(1); goc.call(r,R,S,c); c.layers.enable(1); }; return r;
}
let BUN;
// Bùn: nhấp nhô quanh mực nước 0 => tự tạo vũng; roughness thấp => lấp lánh ánh đèn
export const mudY=(x,z)=>(fbm(x*.55+3,z*.55+9)-.5)*1.1+Math.max(0,.13-Math.abs(x)*.1);
export function mud(yfn=mudY){
  const g=new THREE.PlaneGeometry(44,60,260,340); g.rotateX(-Math.PI/2); const p=g.attributes.position;
  for(let i=0;i<p.count;i++){ const x=p.getX(i),z=p.getZ(i); p.setY(i,yfn(x,z)+(yfn===mudY?(fbm(x*5,z*5,3)-.44)*.09:-fbm(x*5,z*5,3)*.02)); } // gợn nhỏ chỉ được trũng xuống, không cao hơn chỗ đặt chân
  g.computeVertexNormals();
  const N=512,d=BUN||new Uint8Array(N*N*4),H=(i,j)=>{ let a=.5,v=0,p=8; const x=((i%N)+N)%N/N,y=((j%N)+N)%N/N; for(let o=0;o<5;o++){ const X=x*p,Y=y*p,I=Math.floor(X),J=Math.floor(Y); let u=X-I,w=Y-J; u=u*u*(3-2*u); w=w*w*(3-2*w); const q=(m,n)=>h2(m%p+o*57,n%p+o*31); v+=a*((q(I,J)*(1-u)+q(I+1,J)*u)*(1-w)+(q(I,J+1)*(1-u)+q(I+1,J+1)*u)*w); a*=.5; p*=2; } return v; };
  if(!BUN)for(let j=0;j<N;j++)for(let i=0;i<N;i++){ const e=H(i,j),n=new THREE.Vector3((e-H(i+1,j))*13,(e-H(i,j+1))*13,1).normalize(),k=(j*N+i)*4; d[k]=n.x*127+128;d[k+1]=n.y*127+128;d[k+2]=n.z*127+128;d[k+3]=255; }
  BUN=d; const nt=new THREE.DataTexture(d,N,N); nt.anisotropy=8; nt.wrapS=nt.wrapT=THREE.RepeatWrapping; nt.repeat.set(11,15); nt.magFilter=THREE.LinearFilter; nt.minFilter=THREE.LinearMipmapLinearFilter; nt.generateMipmaps=true; nt.needsUpdate=true;
  const m=new THREE.Mesh(g,new THREE.MeshStandardMaterial({color:'#4a2c1c',roughness:.46,metalness:.02,normalMap:nt,normalScale:new THREE.Vector2(1,1)}));
  m.receiveShadow=true; m.userData.dat=true; return m;
}
const box=(w,h,d,c,r=.8)=>{ const m=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),new THREE.MeshStandardMaterial({color:c,roughness:r})); m.castShadow=m.receiveShadow=true; return m; };
export function hut(seed=1,roof='#8a6a35'){
  const g=new THREE.Group(),r=rng(seed);
  for(let i=0;i<13;i++){ if(i>4&&i<8)continue; const b=box(.29,2,.08,new THREE.Color('#7a4a22').multiplyScalar(.75+r()*.5)); b.position.set(-1.8+i*.3,1,1.4); g.add(b); }
  const w=box(3.8,2,.08,'#8a5626'); w.position.set(0,1,-1.2); g.add(w);
  for(const s of[-1,1]){ const q=box(.08,2,2.6,'#6b4020'); q.position.set(1.85*s,1,.1); g.add(q);
    }
  // mái tranh bốn mái: nhiều lớp chồng, mỗi lớp có tua rơm rủ ở mép
  const cv=document.createElement('canvas'); cv.width=256; cv.height=128; const x=cv.getContext('2d'); x.fillStyle='#fff'; x.fillRect(0,0,256,128); for(let i=0;i<900;i++){ const q=r(); x.strokeStyle=q>.5?`rgba(60,38,14,${.08+r()*.22})`:`rgba(255,240,190,${r()*.25})`; x.lineWidth=.6+r()*1.6; const X=r()*256,Y=r()*128; x.beginPath(); x.moveTo(X,Y); x.lineTo(X+(r()-.5)*7,Y+20+r()*50); x.stroke(); } const tx=new THREE.CanvasTexture(cv); tx.wrapS=tx.wrapT=THREE.RepeatWrapping; tx.colorSpace=THREE.SRGBColorSpace;
  const K=7,sz=k=>[2.55-k*.20,1.98-k*.27,1.72+k*.235],tua=new THREE.InstancedMesh(new THREE.ConeGeometry(.017,1,4),new THREE.MeshStandardMaterial({color:roof,roughness:1}),K*230),o=new THREE.Object3D(); let q=0;
  for(let k=0;k<K;k++){ const [a,b,y]=sz(k),[A,B]=k<K-1?sz(k+1):[a-.22,.02],Y=y+.36,P=[],U=[],I=[]; [[[-a,b],[a,b],[A,B],[-A,B]],[[a,b],[a,-b],[A,-B],[A,B]],[[a,-b],[-a,-b],[-A,-B],[A,-B]],[[-a,-b],[-a,b],[-A,B],[-A,-B]]].forEach((f,n)=>{ const l=n%2?b*2:a*2; f.forEach(([X,Z],m)=>{ P.push(X,m<2?y:Y,Z); U.push((m===0||m===3?0:l)*.9+k*.3,m<2?0:.8); }); const e=n*4; I.push(e,e+1,e+2,e,e+2,e+3); });
    const e=new THREE.BufferGeometry(); e.setAttribute('position',new THREE.Float32BufferAttribute(P,3)); e.setAttribute('uv',new THREE.Float32BufferAttribute(U,2)); e.setIndex(I); e.computeVertexNormals(); const m=new THREE.Mesh(e,new THREE.MeshStandardMaterial({map:tx,color:new THREE.Color(roof).multiplyScalar(.85+r()*.3),roughness:1,side:THREE.DoubleSide})); m.position.z=.1; m.castShadow=true; g.add(m);
    for(let i=0;i<230;i++){ const c=i<150?0:i<190?1:2,X=c===0?(r()*2-1)*a:(c===1?a:-a),Z=c===0?b:(r()*2-1)*b,h=.16+r()*.16; o.position.set(X,y-h*.32,Z+.1+(c?0:.01)); o.rotation.set(c?0:-.25-r()*.2+Math.PI,0,(r()-.5)*.35); o.scale.set(1,h,1); o.updateMatrix(); tua.setMatrixAt(q++,o.matrix); } } g.add(tua);
  const l=new THREE.PointLight('#ff9a3c',5,6,1.8); l.position.set(0,1.3,.3); g.add(l); return g;
}
export function planks(n=26,z0=3,step=-.62,seed=3){
  const g=new THREE.Group(),r=rng(seed);
  for(let i=0;i<n;i++){ const b=box(2.5+r()*.6,.07,.44,new THREE.Color('#7b5234').multiplyScalar(.7+r()*.6),.55); b.position.set((r()-.5)*.3,.24+r()*.05,z0+i*step); b.rotation.set((r()-.5)*.05,(r()-.5)*.22,(r()-.5)*.05); g.add(b); } return g;
}
let glowTex; export const glow=()=>{ if(glowTex)return glowTex; const c=document.createElement('canvas'); c.width=c.height=128; const x=c.getContext('2d'),g=x.createRadialGradient(64,64,0,64,64,64);
  g.addColorStop(0,'rgba(255,190,100,.6)');g.addColorStop(.18,'rgba(255,130,40,.22)');g.addColorStop(.5,'rgba(255,110,25,.05)');g.addColorStop(1,'rgba(255,90,10,0)'); x.fillStyle=g;x.fillRect(0,0,128,128); return glowTex=new THREE.CanvasTexture(c); };
// ---- ĐÈN BÃO: bầu dầu, cổ đèn đồng + núm vặn bấc, bóng thuỷ tinh phình, khung dây thép, hai ống gió, chụp thoát khói, quai xách.
const LB=s=>{ const g=new THREE.LatheGeometry(new THREE.SplineCurve(s.map(p=>new THREE.Vector2(...p))).getPoints(s.length*6).map(p=>new THREE.Vector2(Math.max(0,p.x),p.y)),32); g.computeVertexNormals(); return g; }, LT=s=>new THREE.LatheGeometry(s.map(p=>new THREE.Vector2(...p)),32);
let KINH; const kinh=()=>KINH??=new THREE.ShaderMaterial({ transparent:true, depthWrite:false, side:THREE.DoubleSide, blending:THREE.AdditiveBlending, uniforms:{}, // thuỷ tinh: gần như trong, sáng ở rìa, có vệt phản chiếu dọc
  vertexShader:'varying vec3 n,e;varying vec2 q;varying float z;void main(){vec4 p=modelViewMatrix*vec4(position,1.);n=normalize(normalMatrix*normal);e=normalize(-p.xyz);q=uv;z=-p.z;gl_Position=projectionMatrix*p;}',
  fragmentShader:'varying vec3 n,e;varying vec2 q;varying float z;void main(){vec3 N=normalize(n);float d=abs(dot(N,normalize(e))),f=pow(1.-d,2.6);float s=smoothstep(.06,.0,abs(N.x+.55))*smoothstep(.1,.3,q.y)*smoothstep(.95,.7,q.y);float r=smoothstep(.03,.0,abs(N.x-.70))*.5;vec3 c=vec3(1.,.66,.34)*(.012+f*.34)+vec3(.9,.95,1.)*(s*.22+r*.16);gl_FragColor=vec4(c*exp(-z*z*.0012),1.);}' });
// kim loại nằm sát nguồn sáng: nén phần quá sáng để còn thấy màu sơn và chi tiết
const nenSang=m=>{ m.onBeforeCompile=s=>{ s.fragmentShader=s.fragmentShader.replace('#include <opaque_fragment>','float mS=max(outgoingLight.r,max(outgoingLight.g,outgoingLight.b)); outgoingLight*=mS>.26?(.26+(1.-exp(-(mS-.26)*.55))*.42)/mS:1.;\n#include <opaque_fragment>'); }; m.customProgramCacheKey=()=>'nen'; return m; };
function lua(seed=0,k=1){ // ngọn lửa bấc dẹt: chân xanh, thân cam, lõi vàng trắng
  const g=new THREE.Group(),pf=[[0,0],[.017,.012],[.0215,.034],[.0165,.062],[.0095,.086],[.0045,.102],[.0018,.112],[0,.118]],mk=(sx,sy,fn,o={})=>{ const e=LB(pf); e.scale(sx,sy,sx*.72); const p=e.attributes.position,c=[]; for(let i=0;i<p.count;i++){ const u=Math.min(1,Math.max(0,p.getY(i)/(.118*sy))),q=fn(u); c.push(...q); } e.setAttribute('color',new THREE.Float32BufferAttribute(c,3)); return new THREE.Mesh(e,new THREE.MeshBasicMaterial({vertexColors:true,...o})); }, mx=(a,b,t)=>a.map((v,i)=>v+(b[i]-v)*Math.min(1,Math.max(0,t)));
  const vo=mk(1.25,1.12,u=>u<.22?mx([.03,.09,.40],[.45,.16,.02],u/.22):mx([.55,.21,.03],[.6,.18,.02],(u-.22)/.78),{transparent:true,blending:THREE.AdditiveBlending,depthWrite:false}), loi=mk(.82,.86,u=>u<.18?mx([.12,.22,.8],[1.35,.70,.16],u/.18):mx([1.75,1.12,.42],[1.5,.66,.12],(u-.18)/.82)); loi.position.y=.006; g.add(loi,vo); g.scale.setScalar(k);
  g.userData.lay=t=>{ const a=Math.sin(t*9.1+seed)*.5+Math.sin(t*17.3+seed*2.1)*.3+Math.sin(t*31+seed*3.3)*.2; g.scale.set(k*(1-.05*a),k*(1+.11*a),k*(1-.05*a)); g.rotation.z=(Math.sin(t*3.7+seed)*.6+Math.sin(t*7.9+seed)*.4)*.07; return 1+.09*a; }; return g; }
export const CAO_DEN=.50; // từ đáy tới đỉnh quai
/** đèn bão đứng trên mặt phẳng (gốc = đáy). real=true mới có nguồn sáng thật. */
export function lamp(real=true,seed=0,{quai=false,mau='#2f7a68',sang=1}={}){
  const g=new THREE.Group(),me=(c,o={})=>nenSang(new THREE.MeshStandardMaterial({color:c,roughness:.42,metalness:.25,emissive:c,emissiveIntensity:.13,...o})),SON=me(mau),DONG=me('#c9963f',{roughness:.3,emissiveIntensity:.24}),TON=me('#a39a86',{roughness:.5}),add=(e,m,x=0,y=0,z=0)=>{ const q=new THREE.Mesh(e,m); q.position.set(x,y,z); g.add(q); return q; };
  add(LT([[0,0],[.098,0],[.108,.006],[.110,.014],[.104,.020]]),TON); add(LB([[.102,.018],[.112,.034],[.110,.056],[.088,.074],[.052,.083],[.040,.086]]),SON); add(new THREE.TorusGeometry(.1125,.0035,8,40),DONG,0,.040).rotation.x=1.5708;           // đế + bầu dầu + gờ
  add(new THREE.CylinderGeometry(.015,.017,.016,16),DONG,.066,.084,.034).rotation.x=.35;                                                                                                                               // nắp châm dầu
  add(LT([[.040,.084],[.046,.090],[.046,.100],[.038,.104],[.038,.112],[.058,.117],[.060,.123],[.030,.127],[.020,.137],[.0,.137]]),DONG); add(new THREE.CylinderGeometry(.003,.003,.07,8),TON,.072,.100).rotation.z=1.5708; add(new THREE.CylinderGeometry(.013,.013,.007,14),DONG,.108,.100).rotation.z=1.5708;   // cổ đèn, trục + núm vặn bấc
  add(new THREE.BoxGeometry(.020,.016,.006),new THREE.MeshStandardMaterial({color:'#3a2a20',emissive:'#ff7a20',emissiveIntensity:.8}),0,.142);                                                                             // bấc
  const bong=add(LB([[.050,.122],[.066,.150],[.080,.190],[.078,.225],[.062,.262],[.050,.288]]),kinh()); bong.renderOrder=3;                                                                                                // bóng kính
  for(const [y,R] of[[.166,.080],[.226,.086]]) add(new THREE.TorusGeometry(R,.0030,6,40),TON,0,y).rotation.x=1.5708;                                                                                                   // khung dây
  for(let i=0;i<4;i++){ const a=i*1.5708+.7854,x=Math.cos(a),z=Math.sin(a); add(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([[.060,.121],[.080,.166],[.088,.200],[.080,.244],[.058,.290]].map(([R,y])=>new THREE.Vector3(x*R,y,z*R))),18,.0028,5),TON); }
  for(const e of[-1,1]) add(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([[.088,.050],[.124,.075],[.137,.120],[.135,.210],[.124,.285],[.092,.322],[.050,.330]].map(([x,y])=>new THREE.Vector3(x*e,y,0))),40,.0115,10),SON);  // hai ống gió
  add(LT([[.050,.286],[.060,.290],[.060,.297],[.050,.301],[.050,.345],[.072,.350],[.074,.357],[.046,.378],[.020,.388],[.0,.390]]),SON); for(let i=0;i<8;i++){ const a=i/8*6.283; const q=add(new THREE.BoxGeometry(.014,.022,.004),new THREE.MeshBasicMaterial({color:'#ff9a48'}),Math.cos(a)*.0505,.323,Math.sin(a)*.0505); q.rotation.y=1.5708-a; } add(new THREE.TorusGeometry(.012,.003,6,16),TON,0,.398);            // chụp + khe thoát khói
  const Q=new THREE.Group(); Q.position.y=.262; Q.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([[-.137,0],[-.142,.08],[-.105,.185],[-.04,.236],[.04,.236],[.105,.185],[.142,.08],[.137,0]].map(p=>new THREE.Vector3(...p,0))),50,.0050,8),TON),new THREE.Mesh(new THREE.CylinderGeometry(.011,.011,.066,12),me('#7a4a26',{metalness:0}))); Q.children[1].rotation.z=1.5708; Q.children[1].position.y=.236; Q.rotation.x=quai?0:-1.95; g.add(Q); // quai xách: treo thì dựng lên, đặt xuống thì gập
  for(const e of[-1,1]) add(new THREE.SphereGeometry(.013,12,10),DONG,.137*e,.262);
  const f=lua(seed,1.0); f.position.y=.146; g.add(f);
  const s=new THREE.Sprite(new THREE.SpriteMaterial({map:glow(),blending:THREE.AdditiveBlending,depthWrite:false})); s.material.opacity=.42; s.position.y=.205; g.add(s); let l; if(real){ l=new THREE.PointLight('#ffab62',1,7,1.5); l.position.set(0,.205,0); g.add(l); }
  g.userData.tick=t=>{ const k=f.userData.lay(t); const B=g.userData.bat; f.visible=B>.02; f.scale.multiplyScalar(Math.max(.05,B)); s.scale.setScalar(Math.max(.01,1.15*k*B)); if(l)l.intensity=1.7*k*sang*B; }; g.userData.bat=1; g.userData.tick(0); return g;
}
/** đèn bão để treo/xách: gốc = tay nắm của quai */
export function denTreo(real=true,seed=0,o={}){ const g=new THREE.Group(),l=lamp(real,seed,{...o,quai:true}); l.position.y=-CAO_DEN; g.add(l); g.userData.den=l; return g; }
/** ĐÈN DẦU HOA KỲ để bàn: chân + bầu thuỷ tinh có dầu, cổ đồng, ống khói thuỷ tinh cao */
export function denBan(real=true,seed=1){ const g=new THREE.Group(),DONG=nenSang(new THREE.MeshStandardMaterial({color:'#c9963f',roughness:.3,metalness:.25,emissive:'#c9963f',emissiveIntensity:.2})),add=(e,m,x=0,y=0,z=0)=>{ const q=new THREE.Mesh(e,m); q.position.set(x,y,z); g.add(q); return q; };
  const TT=nenSang(new THREE.MeshStandardMaterial({color:'#3f8f6c',roughness:.12,transparent:true,opacity:.55,emissive:'#1f4a35',emissiveIntensity:.35,side:THREE.DoubleSide})); add(LB([[0,.0],[.092,.002],[.094,.014],[.05,.03],[.026,.048],[.03,.062],[.078,.088],[.096,.12],[.086,.152],[.046,.168]]),TT); add(LB([[0,.07],[.07,.092],[.086,.115],[.084,.126],[0,.126]]),nenSang(new THREE.MeshStandardMaterial({color:'#c98a34',roughness:.2,emissive:'#7a4a10',emissiveIntensity:.4})));
  add(LT([[.046,.166],[.052,.172],[.052,.186],[.040,.190],[.040,.198],[.066,.204],[.066,.212],[.024,.218],[.018,.228],[0,.228]]),DONG); add(new THREE.CylinderGeometry(.0035,.0035,.05,8),DONG,.066,.181).rotation.z=1.5708; add(new THREE.CylinderGeometry(.016,.016,.008,14),DONG,.094,.181).rotation.z=1.5708; for(let i=0;i<8;i++){ const a=i/8*6.283; add(new THREE.BoxGeometry(.012,.034,.003),DONG,Math.cos(a)*.062,.226,Math.sin(a)*.062).rotation.y=1.5708-a; }
  const b=add(LB([[.050,.208],[.060,.232],[.072,.268],[.064,.306],[.046,.342],[.040,.40],[.039,.470],[.042,.482]]),kinh()); b.renderOrder=3; const f=lua(seed,1.05); f.position.y=.234; g.add(f);
  const s=new THREE.Sprite(new THREE.SpriteMaterial({map:glow(),blending:THREE.AdditiveBlending,depthWrite:false})); s.material.opacity=.42; s.position.y=.29; g.add(s); let l; if(real){ l=new THREE.PointLight('#ffab62',1,8,1.4); l.position.y=.30; g.add(l); } g.userData.tick=t=>{ const k=f.userData.lay(t); s.scale.setScalar(1.05*k); if(l)l.intensity=2.2*k; }; g.userData.tick(0); return g; }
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
export const bankY=(z0,dir)=>(x,z)=>Math.max(-1.2,Math.min(.4,(z-z0)*dir*.32+Math.sin(x*.7)*.12))+(fbm(x*.8+3,z*.8+9)-.47)*.08; // gợn nhẹ: gò cao quá thì chân nhân vật bị che khi máy đặt thấp
const wood=(c='#8a5830')=>new THREE.MeshStandardMaterial({color:c,roughness:.6,side:THREE.DoubleSide});
let VG; const vanGo=()=>{ if(VG)return VG; const cv=document.createElement('canvas'); cv.width=512; cv.height=128; const x=cv.getContext('2d'),r=rng(12); x.fillStyle='#fff'; x.fillRect(0,0,512,128); for(let i=0;i<420;i++){ const y=r()*128,X=r()*512,l=60+r()*260; x.strokeStyle=`rgba(${60+r()*50|0},${34+r()*30|0},${18+r()*18|0},${.05+r()*.13})`; x.lineWidth=.6+r()*1.6; const a1=(r()-.5)*7,a2=(r()-.5)*7,a3=(r()-.5)*3; for(const o of[0,-512]){ x.beginPath(); x.moveTo(X+o,y); x.bezierCurveTo(X+o+l*.3,y+a1,X+o+l*.7,y+a2,X+o+l,y+a3); x.stroke(); } } for(let i=0;i<7;i++){ const X=r()*512,y=r()*128; for(let k=5;k>0;k--){ x.strokeStyle=`rgba(70,38,18,${.12})`; x.beginPath(); x.ellipse(X,y,k*3.4,k*1.6,0,0,6.3); x.stroke(); } } VG=new THREE.CanvasTexture(cv); VG.wrapS=VG.wrapT=THREE.RepeatWrapping; VG.colorSpace=THREE.SRGBColorSpace; return VG; };
export function boat(withLamp=true){
  const g=new THREE.Group(),L=1.95,NU=44,hull=(u,v,off)=>{ const a=Math.abs(u),w=Math.max(0,.65*(1-a**2.5)+.012-off),top=.36+.42*a**3,bot=-.15+.46*a**3+off,q=Math.sin(v); return [-Math.cos(v)*w,top-(top-bot)*Math.pow(q,.62),u*(L-off*.6)]; };
  // vỏ ngoài: 5 lá ván mỗi bên chồng mí, vỏ trong lùi vào 3.5cm cho có bề dày
  const vo=(off,mat,ST,mi)=>{ const P=[],U=[],C=[],I=[],r=rng(off?5:9); for(let k=0;k<ST;k++){ const sh=.80+.28*r(),b=P.length/3,NV=4; for(let i=0;i<=NU;i++)for(let j=0;j<=NV;j++){ const u=i/NU*2-1,f=j/NV,v=(k+f)/ST*Math.PI,s=v<Math.PI/2?f:1-f,[x,y,z]=hull(u,v,off-(mi?.012*s*(1-Math.abs(u)**6):0)); P.push(x,y,z); U.push(z*.55+k*.37,(k+f)*.5); const e=mi&&(s<.02)?.55:1; C.push(sh*e,sh*e,sh*e); if(i<NU&&j<NV){ const a=b+i*(NV+1)+j; off>.02?I.push(a,a+1,a+NV+1,a+1,a+NV+2,a+NV+1):I.push(a,a+NV+1,a+1,a+1,a+NV+1,a+NV+2); } } }
    const e=new THREE.BufferGeometry(); e.setAttribute('position',new THREE.Float32BufferAttribute(P,3)); e.setAttribute('uv',new THREE.Float32BufferAttribute(U,2)); e.setAttribute('color',new THREE.Float32BufferAttribute(C,3)); e.setIndex(I); e.computeVertexNormals(); const m=new THREE.Mesh(e,mat); m.receiveShadow=true; g.add(m); return m; };
  const trongDo=(z,y)=>{ const a=z/L,w=.65*(1-a**2.5)+.012-.035,top=.36+.42*a**3,bot=-.115+.46*a**3,q=Math.min(1,Math.max(0,(top-y)/(top-bot)))**(1/.62); return w*Math.sqrt(1-q*q); }; // nửa bề ngang lòng đò ở cao độ y
  const go=c=>new THREE.MeshStandardMaterial({color:c,roughness:.62,map:vanGo(),vertexColors:true,side:THREE.DoubleSide}); vo(0,go('#a8683a'),10,true).castShadow=true; vo(.035,go('#9a6238'),10,false);
  const be=wood('#b27a44'); for(const s of[0,Math.PI]){ const pt=[...Array(41)].map((_,i)=>new THREE.Vector3(...hull(i/20-1,s,.012))),m=new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pt),70,.036,10),be); m.castShadow=true; g.add(m); }
  for(const e of[-1,1]){ const c=new THREE.CatmullRomCurve3([[0,.92,2.06],[0,.80,1.995],[0,.56,1.955],[0,.32,1.93],[0,.20,1.79],[0,.095,1.60],[0,.005,1.38],[0,-.030,1.16],[0,-.010,.98]].map(([x,y,z])=>new THREE.Vector3(x,y,z*e))),m=new THREE.Mesh(new THREE.TubeGeometry(c,24,.052,12),be),d=new THREE.Mesh(new THREE.SphereGeometry(.060,16,12),be); d.position.set(0,.92,2.06*e); m.castShadow=true; g.add(m,d); }   // sống mũi, sống lái
  for(const z of[-.95,-.32,.32,.95]){ const m=new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([...Array(17)].map((_,i)=>new THREE.Vector3(...hull(z/L,.10+i/16*(Math.PI-.2),.045)))),40,.021,8),wood('#7c4c28')); g.add(m); }      // cong đò
  const van=(w,h,d,c)=>{ const m=box(w,h,d,c); m.material.map=vanGo(); return m; };
  for(let i=0;i<9;i++){ const z=-1.16+i*.29,b=van(2*trongDo(Math.abs(z)+.14,.075)-.03,.035,.272,new THREE.Color('#9a6636').multiplyScalar(.8+.4*h2(i,3))); b.position.set(0,.09,z); g.add(b); }
  for(const z of[-1.22,1.22]){ const b=van(2*trongDo(1.34,.335)-.01,.05,.24,'#a8703c'); b.position.set(0,.36,z); g.add(b); }
  let D; if(withLamp){ const cot=new THREE.MeshStandardMaterial({color:'#6b4224',roughness:.75}),c=new THREE.CatmullRomCurve3([[.2,.34,1.2],[.2,1.0,1.2],[.2,1.45,1.21],[.2,1.60,1.27],[.2,1.645,1.40],[.2,1.60,1.52],[.2,1.565,1.53]].map(p=>new THREE.Vector3(...p))),m=new THREE.Mesh(new THREE.TubeGeometry(c,60,.026,10),cot); m.castShadow=true; const n=new THREE.Mesh(new THREE.SphereGeometry(.03,10,8),cot); n.position.set(.2,1.565,1.53); D=denTreo(true,3); D.position.set(.2,1.55,1.53); D.scale.setScalar(1.12); g.add(m,n,D); }   // cọc tre uốn cong, đèn bão treo ở đầu
  g.userData.den=D; g.userData.float=(t,k=1)=>{ g.position.y=.05+Math.sin(t*1.7)*.035*k; g.rotation.z=Math.sin(t*1.3)*.03*k; g.rotation.x=Math.sin(t*1.9+1)*.02*k; if(D)D.rotation.set(-g.rotation.x+Math.sin(t*2.3)*.05,0,-g.rotation.z+Math.sin(t*2.05+.6)*.09); }; return g;
}
export function rope(r=.035,knots=0,color='#c39a5e'){
  const g=new THREE.Group(),n=420,m=15,geo=new THREE.BufferGeometry(),P=new Float32Array((n+1)*(m+1)*3),C=new Float32Array(P.length),I=[]; for(let i=0;i<n;i++)for(let k=0;k<m;k++){ const a=i*(m+1)+k; I.push(a,a+1,a+m+1,a+1,a+m+2,a+m+1); } geo.setIndex(I); geo.setAttribute('position',new THREE.BufferAttribute(P,3)); geo.setAttribute('color',new THREE.BufferAttribute(C,3));
  const mat=new THREE.MeshStandardMaterial({color,roughness:.95,vertexColors:true,side:THREE.DoubleSide}),M=new THREE.Mesh(geo,mat); M.castShadow=true; M.frustumCulled=false; g.add(M); const km=new THREE.MeshStandardMaterial({color,roughness:.95}),ks=[...Array(knots)].map(()=>{ const k=new THREE.Group(); for(const [z,q,t] of[[-.95,1.05,.12],[0,1.3,-.14],[.95,1.05,.12]]){ const w=new THREE.Mesh(new THREE.TorusGeometry(r*q,r*.62,8,20),km); w.position.z=z*r; w.rotation.y=t; w.castShadow=true; k.add(w); } g.add(k); return k; });
  const T=new THREE.Vector3(),A=new THREE.Vector3(),B=new THREE.Vector3(),Y=new THREE.Vector3(0,1,0),Z=new THREE.Vector3(0,0,1);
  g.userData.set=pts=>{ const c=new THREE.CatmullRomCurve3(pts.map(q=>new THREE.Vector3(...q)),false,'centripetal'); c.arcLengthDivisions=300; const len=c.getLength(); let q=0; g.userData.curve=c; for(let i=0;i<=n;i++){ const u=i/n,p=c.getPointAt(u); c.getTangentAt(u,T); A.crossVectors(T,Y).normalize(); B.crossVectors(A,T); const tw=u*len/(r*7.5)*6.2832/3; for(let k=0;k<=m;k++){ const a=k/m*6.2832,lo=Math.abs(Math.cos(1.5*(a-tw))),R=r*(.80+.26*lo),x=Math.cos(a)*R,y=Math.sin(a)*R; P[q]=p.x+A.x*x+B.x*y; P[q+1]=p.y+A.y*x+B.y*y; P[q+2]=p.z+A.z*x+B.z*y; C[q]=C[q+1]=C[q+2]=.42+.68*lo; q+=3; } }
    geo.attributes.position.needsUpdate=geo.attributes.color.needsUpdate=true; geo.computeVertexNormals(); ks.forEach((k,i)=>{ const u=(i+1)/(knots+1); c.getPointAt(u,k.position); k.quaternion.setFromUnitVectors(Z,c.getTangentAt(u,T)); }); }; return g;
}
export function palm(seed=1,h=4.5){
  const g=new THREE.Group(),r=rng(seed),b=(r()-.5)*1.6,c=new THREE.CatmullRomCurve3([[0,0,0],[b*.2,h*.4,0],[b*.6,h*.75,0],[b,h,0]].map(q=>new THREE.Vector3(...q)));
  g.add(new THREE.Mesh(new THREE.TubeGeometry(c,20,.1,8),wood('#4b3524'))); const lm=new THREE.MeshStandardMaterial({color:'#2c5a34',roughness:.8,side:THREE.DoubleSide});
  for(let i=0;i<13;i++){ const a=i/13*6.283+r()*.35,P=[],I=[],len=1.7+r()*.5,up=.35+r()*.5,at=u=>[u*len,up*u-1.35*u*u,0],put=(...v)=>{ const k=P.length/3; P.push(...v.flat()); return k; };
    for(let k=0;k<10;k++){ const p=at(k/10),q=at((k+1)/10),w=.022*(1-k/11),b=put([p[0],p[1],-w],[p[0],p[1],w],[q[0],q[1],-w],[q[0],q[1],w]); I.push(b,b+1,b+2,b+1,b+3,b+2); }
    for(let k=1;k<26;k++)for(const e of[-1,1]){ const u=k/26,p=at(u),l=.50*Math.sin(Math.PI*Math.min(1,u*.82+.16))*(.85+r()*.3),x=p[0]+l*.45,d=l*(.35+.35*r()),b=put([p[0]-.022,p[1],0],[p[0]+.022,p[1],0],[x,p[1]-d*.35,e*l*.55],[x+.05,p[1]-d,e*l*.86]); I.push(b,b+1,b+2,b+2,b+1,b+3); }
    const e=new THREE.BufferGeometry(); e.setAttribute('position',new THREE.Float32BufferAttribute(P,3)); e.setIndex(I); e.computeVertexNormals(); const l=new THREE.Mesh(e,lm); l.position.set(b,h,0); l.rotation.y=a; g.add(l); }
  for(let i=0;i<5;i++){ const q=new THREE.Mesh(new THREE.SphereGeometry(.12,14,10),new THREE.MeshStandardMaterial({color:'#5d6f2c',roughness:.6})); q.position.set(b+Math.cos(i*1.26)*.16,h-.14-(i%2)*.07,Math.sin(i*1.26)*.16); g.add(q); } return g;
}
/** cỏ thấp mọc theo bụi trên bờ đất */
export function co(n,area,yfn,seed=11){ const r=rng(seed),geo=new THREE.ConeGeometry(.011,1,3); geo.translate(0,.5,0); const m=new THREE.InstancedMesh(geo,new THREE.MeshStandardMaterial({color:'#5a7a3c',roughness:.95}),n),o=new THREE.Object3D(); let cx=0,cz=0; for(let i=0;i<n;i++){ if(i%9===0){ cx=area[0]+r()*(area[1]-area[0]); cz=area[2]+r()*(area[3]-area[2]); } const x=cx+(r()-.5)*.22,z=cz+(r()-.5)*.22,y=yfn(x,z); o.position.set(x,y>.03?y-.02:-5,z); o.rotation.set((r()-.5)*1.1,r()*6,(r()-.5)*1.1); o.scale.set(1,.09+r()*.17,1); o.updateMatrix(); m.setMatrixAt(i,o.matrix); } m.frustumCulled=false; return m; }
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
