import * as THREE from 'three';
import { EffectComposer } from 'three/examples/jsm/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/examples/jsm/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/examples/jsm/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/examples/jsm/postprocessing/OutputPass.js';
import { ShaderPass } from 'three/examples/jsm/postprocessing/ShaderPass.js';
import { film } from 'film';
// Xoá phông: gom 22 điểm quanh mỗi pixel, điểm nào mờ đủ rộng mới lan tới. cam.userData.net = khoảng cách nét, .mo = độ mở ống kính
class Mo extends ShaderPass{ constructor(cam){ super({ uniforms:{tDiffuse:{value:null},dz:{value:null},net:{value:5},mo:{value:1},n:{value:.12},f:{value:200},px:{value:new THREE.Vector2(1/W,1/H)},R:{value:W/720*13}},
  vertexShader:'varying vec2 v;void main(){v=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader:`uniform sampler2D tDiffuse,dz;uniform float net,mo,n,f,R;uniform vec2 px;varying vec2 v;
  vec3 A(vec2 u){vec3 c=texture2D(tDiffuse,u).rgb;return vec3(c.r>=0.?min(c.r,12.):0.,c.g>=0.?min(c.g,12.):0.,c.b>=0.?min(c.b,12.):0.);} // chặn điểm loé vô hạn / NaN, nếu không bloom phóng thành mảng trắng
  float Z(vec2 u){float d=texture2D(dz,u).r;return n*f/(f-d*(f-n));} float C(float z){float c=abs(1./net-1./z)*net;return z>95.?0.:clamp((c-.10)*1.25,0.,1.)*mo*(z<net?1.25:1.);}
  void main(){float z=Z(v),c0=C(z);vec3 s=A(v);float mx=c0;for(int i=0;i<8;i++){float a=float(i)*.7854;mx=max(mx,C(Z(v+vec2(cos(a),sin(a))*(i%2==0?.95:.5)*R*px)));}if(mx<.04){gl_FragColor=vec4(s,1.);return;}float w=1.;for(int i=0;i<22;i++){float r=sqrt((float(i)+.5)/22.),a=float(i)*2.39996;vec2 u=v+vec2(cos(a),sin(a))*r*R*px;float zi=Z(u),ci=C(zi);if(zi>z*1.02)ci=min(ci,c0);float k=smoothstep(r-.12,r+.04,ci);s+=min(A(u),vec3(3.))*k;w+=k;}gl_FragColor=vec4(s/w,1.);}` }); this.cam=cam; }
  render(r,w,b,...a){ const u=this.uniforms,q=this.cam.userData; u.dz.value=b.depthTexture; u.net.value=q.net||6; u.mo.value=q.mo??1; super.render(r,w,b,...a); } }
import cvi from '@fontsource/barlow-condensed/files/barlow-condensed-vietnamese-800-italic.woff2';
import cla from '@fontsource/barlow-condensed/files/barlow-condensed-latin-800-italic.woff2';
import cle from '@fontsource/barlow-condensed/files/barlow-condensed-latin-ext-800-italic.woff2';
import tvi from '@fontsource/be-vietnam-pro/files/be-vietnam-pro-vietnamese-800-normal.woff2';
import tla from '@fontsource/be-vietnam-pro/files/be-vietnam-pro-latin-800-normal.woff2';
import hvi from '@fontsource/patrick-hand/files/patrick-hand-vietnamese-400-normal.woff2';
import hla from '@fontsource/patrick-hand/files/patrick-hand-latin-400-normal.woff2';
const FPS=30; let W,H,R,out,ctx,cur=-1,S;
const shots=[]; { let a=0; for(const s of film.shots){ shots.push({...s,t0:a}); if(s.cap&&s.at){ if(s.at.length!==s.cap.length)throw new Error('lệch số dòng phụ đề: '+s.cap[0]); (film.captions??=[]).push(...s.cap.map((c,i)=>[a+s.at[i][0],a+s.at[i][1],c])); } else if(s.cap){ film.captions??=[]; const L=s.cap.map(c=>c.length+5),S=L.reduce((x,y)=>x+y),D=s.dur-(s.hold||0)-.08; let q=a+.04; s.cap.forEach((c,i)=>{ const d=D*L[i]/S; film.captions.push([q,q+d-.04,c]); q+=d; }); } if(s.card)(film.cards??=[]).push({at:a+.25+(s.card.tre||0),dur:s.dur-.3-(s.card.tre||0),...s.card}); a+=s.dur; } film.dur=a; }
// Phụ đề: hiện trong 3 khung, phóng 1.08 -> 1, tâm ở 66% chiều cao
function text(s,y,size,font,fill,a,k=1){ ctx.save(); ctx.globalAlpha=a; ctx.translate(W/2,y); ctx.scale(k,k); ctx.font=`800 ${size}px ${font}`; ctx.textAlign='center'; ctx.textBaseline='middle'; ctx.lineJoin='round'; ctx.shadowColor='rgba(0,0,0,.85)'; ctx.shadowBlur=5*W/720; ctx.shadowOffsetY=3*W/720; ctx.strokeStyle='#000'; ctx.lineWidth=size*.2; ctx.strokeText(s,0,0); ctx.shadowColor='transparent'; ctx.fillStyle=fill; ctx.fillText(s,0,0); ctx.restore(); }
// Phụ đề theo độ to: '^…' = la/hét (to, vàng, rung, tự xuống dòng), '~…' = thầm (nhỏ, mờ), '*…' = không hiện (cảnh tự vẽ chữ khổng lồ)
function capTo(s,t,a){ const u=W/720,q=t-a,k=Math.min(1,(q+1/FPS)/.12); const T=s.slice(1).toUpperCase(); let L=[T],size=78; ctx.font=`800 ${size*u}px "Cap"`; if(T.length>17){ const w=T.split(' '); let b=1e9,j=1; for(let i=1;i<w.length;i++){ const d=Math.abs(w.slice(0,i).join(' ').length-w.slice(i).join(' ').length); if(d<b){ b=d; j=i; } } L=[w.slice(0,j).join(' '),w.slice(j).join(' ')]; }
  size=Math.min(size,size*650*u/Math.max(...L.map(x=>ctx.measureText(x).width))); const e=Math.exp(-q*3.2),f=Math.floor(t*FPS); ctx.save(); ctx.translate(e*5*u*Math.sin(f*2.7),e*5*u*Math.cos(f*3.9)); L.forEach((x,i)=>text(x,H*.662+(i-(L.length-1)/2)*size*1.02*u,size*u,'"Cap"','#ffe02e',k,1+.55*(1-k)+.05*e*Math.sin(f*1.9))); ctx.restore(); }
function overlay(t){ const u=W/720;
  for(const [a,b,s] of film.captions||[]) if(t>=a&&t<b){ if(s[0]==='*')continue; if(s[0]==='^'){ capTo(s,t,a); continue; } const k=Math.min(1,(t-a+1/FPS)/.1); if(s[0]==='~'){ text(s.slice(1).toLowerCase(),H*.662,34*u,'"Cap"','#d8ecff',k*.92,1); continue; } text(s.toUpperCase(),H*.662,36*u,'"Cap"','#fff',k,1.08-.08*k); }
  for(const c of film.cards||[]) if(t>=c.at&&t<c.at+c.dur){ const k=Math.min(1,(t-c.at)/.25,(c.at+c.dur-t)/.2); text(c.title,H*.175,54*u,'"Ttl"','#fff3d9',k,.96+.04*k); text(c.sub,H*.231,27*u,'"Ttl"','#ffc98a',k); } }
window.init=async(w,h)=>{ W=w;H=h; const f=(n,u,style)=>new FontFace(n,`url(${u})`,{weight:'800',style:'normal'}).load().then(x=>document.fonts.add(x));
  // mỗi subset cần tên riêng rồi gộp qua unicode-range
  const rg={vi:'U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB',la:'U+0000-00FF,U+2000-206F',le:'U+0100-0101,U+0104-010F,U+0112-0127'};
  for(const [n,u,r] of [['Cap',cvi,rg.vi],['Cap',cla,rg.la],['Cap',cle,rg.le],['Ttl',tvi,rg.vi],['Ttl',tla,rg.la],['Tay',hvi,rg.vi],['Tay',hla,rg.la]]){ const x=new FontFace(n,`url(${u})`,{weight:n==='Tay'?'400':'800',unicodeRange:r}); await x.load(); document.fonts.add(x); }
  R=new THREE.WebGLRenderer({antialias:false,preserveDrawingBuffer:true}); R.setSize(W,H,false); R.shadowMap.enabled=true; R.shadowMap.type=THREE.PCFShadowMap; R.toneMapping=THREE.ACESFilmicToneMapping; R.toneMappingExposure=1.15;
  out=document.createElement('canvas'); out.width=W; out.height=H; ctx=out.getContext('2d'); return {dur:film.dur,fps:FPS,cuts:shots.map(s=>s.t0)}; };
/** đo khung hình trôi bao nhiêu điểm ảnh trong một lần mở màn trập → số lát nhoè (lia vút thì nhiều, đứng yên thì 1) */
const tuNhoe=(sh,lt,M)=>{ const c=S.cam,do_=q=>{ q=Math.max(0,q); S.up(q,q/sh.dur,M); c.updateMatrixWorld(true); }; do_(lt-.28/FPS); const n=c.userData.net||4,P=[]; for(const k of[.7,1])for(const [x,y] of[[0,0],[.7,.7],[-.7,-.7]]){ const f=n*k,h=f*Math.tan(c.fov*Math.PI/360); P.push(new THREE.Vector3(x*h*c.aspect,y*h,-f).applyMatrix4(c.matrixWorld)); } const A=P.map(p=>p.clone().project(c)); do_(lt+.28/FPS); let d=0; P.forEach((p,i)=>{ const q=p.clone().project(c); d=Math.max(d,Math.hypot((q.x-A[i].x)*W/2,(q.y-A[i].y)*H/2)); }); d*=720/W; if(d>620)return 1; return Math.max(sh.nhoe?.(lt)||1,d<9||d>620?1:Math.min(16,Math.ceil(d/6.5))); };
window.frame=(i)=>{ const t=i/FPS; let k=shots.findIndex(s=>t<s.t0+s.dur-1e-6); if(k<0)k=shots.length-1; const sh=shots[k];
  if(k!==cur){ cur=k; if(S){ S.scene.traverse(o=>{ o.geometry?.dispose(); if(o.isReflector)o.dispose(); else if(o.material)[].concat(o.material).forEach(m=>m.dispose()); if(o.isLight)o.dispose?.(); }); S.c.passes.forEach(p=>p.dispose?.()); S.c.dispose(); } const scene=new THREE.Scene(),cam=new THREE.PerspectiveCamera(sh.fov||38,W/H,.12,200); cam.layers.enable(1); S={scene,cam,up:sh.build(scene,cam)}; const rt=new THREE.WebGLRenderTarget(W,H,{samples:4,type:THREE.HalfFloatType}); if(sh.net) rt.depthTexture=new THREE.DepthTexture(W,H); S.c=new EffectComposer(R,rt); S.c.addPass(new RenderPass(scene,cam)); if(sh.net) S.c.addPass(new Mo(cam)); S.c.addPass(new UnrealBloomPass(new THREE.Vector2(W/2,H/2),sh.bloom??.32,.5,1.0)); S.c.addPass(new OutputPass()); }
  film.T0=sh.t0; const lt=t-sh.t0,M=sh.at?.map(q=>q[0])??[],n=film.nhoe==='auto'?tuNhoe(sh,lt,M):sh.nhoe?.(lt)||1;   // nhoe: nhiều lát trong nửa khung hình (màn trập 200°) rồi lấy trung bình
  ctx.filter=sh.loc||'none'; for(let j=0;j<n;j++){ const q=n>1?Math.max(0,lt+((j+.5)/n-.5)*.56/FPS):lt; S.up(q,q/sh.dur,M); S.scene.traverse(o=>{ if(o.userData.tick)o.userData.tick(sh.t0+q); }); S.c.render(); ctx.globalAlpha=1/(j+1); ctx.drawImage(R.domElement,0,0); } ctx.globalAlpha=1; ctx.filter='none'; const g=ctx.createRadialGradient(W/2,H*.5,H*.3,W/2,H*.5,H*.66); g.addColorStop(0,'rgba(5,0,15,0)'); g.addColorStop(1,`rgba(5,0,15,${film.vignette??.5})`); ctx.fillStyle=g; ctx.fillRect(0,0,W,H);
  if(sh.ve){ ctx.save(); sh.ve(ctx,{W,H,u:W/720,t:lt,k:lt/sh.dur,m:sh.at?.map(q=>q[0])??[],T:t,cam:S.cam}); ctx.restore(); } // lớp đồ hoạ 2D riêng của cảnh, nằm dưới phụ đề
  overlay(t); return out.toDataURL('image/jpeg',.95).slice(23); };
