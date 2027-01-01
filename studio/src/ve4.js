// ĐỒ HOẠ v4 (từ tập 13): bóng đổ mềm không hạt, da có ánh máu, vải có sợi có nếp, tóc có dải bóng, viền cùng tông màu.
import * as THREE from 'three';
/** công tắc chung: scene đặt V4.on=1 ở đầu file TRƯỚC khi dựng nhân vật. Phim cũ không đổi. */
export const V4={on:0};
const NOI4=`float h4(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);} float n4(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h4(i),h4(i+vec2(1,0)),f.x),mix(h4(i+vec2(0,1)),h4(i+vec2(1,1)),f.x),f.y);} float f4(vec2 p){return .55*n4(p)+.28*n4(p*2.07+17.)+.17*n4(p*4.3+31.);}`;
/** viền cùng tông: tối và đậm hơn màu vật, không còn đen kịt */
export const vien4=c=>{ const q=new THREE.Color(c),h={}; q.getHSL(h); return new THREE.Color().setHSL(h.h,Math.min(.75,h.s*1.05),Math.min(.075,.018+h.l*.12)); };
export const the4=(m,k)=>{ if(V4.on){ m.defines={...(m.defines||{}),[k]:''}; } return m; };
/** bóng đổ: 20 mẫu cố định thay cho 5 mẫu xoay ngẫu nhiên → hết lấm tấm */
export const bong4=()=>{ const C=THREE.ShaderChunk; if(C._v4)return; C._v4=1; const s=C.shadowmap_pars_fragment,a=s.indexOf('float phi = interleavedGradientNoise( gl_FragCoord.xy ) * PI2;'),b=s.indexOf(') * 0.2;',a); if(a<0||b<0)throw new Error('khong thay doan bong do'); C.shadowmap_pars_fragment=s.slice(0,a)+`shadow=0.; for(int i4=0;i4<20;i4++){ float r4=sqrt((float(i4)+.5)/20.),a4=float(i4)*2.399963; shadow+=texture(shadowMap,vec3(shadowCoord.xy+vec2(cos(a4),sin(a4))*r4*radius,shadowCoord.z)); } shadow*=.05;`+s.slice(b+') * 0.2;'.length); };
/** vá chất liệu chuẩn. troi = màu trời hắt lên mép vật */
export const sang4=({troi='#bfe0ff',vien=.34}={})=>{ V4.on=1; bong4(); const c=new THREE.Color(troi);
  for(const k of['standard','physical']){ const L=THREE.ShaderLib[k]; if(L._v4)continue; L._v4=1;
    L.vertexShader=L.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vO4;\n#ifdef GOC5\nattribute vec3 goc5;\n#endif').replace('#include <begin_vertex>','#include <begin_vertex>\n#ifdef GOC5\nvO4=goc5;\n#else\nvO4=position;\n#endif');
    L.fragmentShader=L.fragmentShader.replace('#include <common>',`#include <common>\nvarying vec3 vO4;\n${NOI4}`)
    .replace('#include <color_fragment>',`#include <color_fragment>
#ifdef VAI4
 { float g4=n4(vec2(vO4.x*150.+vO4.z*60.,vO4.y*46.))*.5+n4(vec2(vO4.x*46.-vO4.z*30.,vO4.y*150.))*.5; diffuseColor.rgb*=.90+.20*g4;  }
#endif
#ifdef TOC4
 float s4=n4(vec2(atan(vO4.x,vO4.z+.35)*34.,vO4.y*2.6))*.6+n4(vec2(atan(vO4.x,vO4.z+.35)*88.,vO4.y*4.+9.))*.4; diffuseColor.rgb*=.62+.76*s4;
#endif
#ifdef GO4
 { float u=vO4.x+vO4.z+diffuseColor.r*37.,y=vO4.y,w=u+.050*n4(vec2(u*2.6,y*.9))+.018*n4(vec2(u*9.,y*3.)); float g=.5+.5*sin(w*92.),s=n4(vec2(u*70.,y*2.2))*.6+n4(vec2(u*150.,y*5.))*.4; float mat=smoothstep(.93,.985,n4(vec2(u*4.1+7.,y*1.55))); float e=abs(fract((vO4.x+vO4.z)/.30+.5)-.5)*.30; diffuseColor.rgb*=(.70+.24*g*n4(vec2(u*5.,y*.7))+.36*s)*(1.-.45*mat)*mix(.42,1.,smoothstep(.150,.128,e)); diffuseColor.rgb*=mix(.62,1.,smoothstep(-1.02,-.55,y)); }
#endif
#ifdef DA4
 diffuseColor.rgb*=.975+.05*f4(vO4.xy*9.+vO4.z*7.); diffuseColor.rgb=mix(diffuseColor.rgb,diffuseColor.rgb*vec3(1.06,.90,.86),smoothstep(.10,-.45,vO4.y)*.35);
#endif`)
    .replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
#if defined(DAT4)||defined(GO4)
 {
#ifdef DAT4
 vec2 q5=vO4.xy; float h=.030*f4(q5*2.6)+.011*n4(q5*13.)+.0045*n4(q5*41.);
#else
 float u5=vO4.x+vO4.z,h=.0035*n4(vec2(u5*60.,vO4.y*2.2))-.010*smoothstep(.128,.150,abs(fract(u5/.30+.5)-.5)*.30);
#endif
 vec3 p5=-vViewPosition,sx=dFdx(p5),sy=dFdy(p5),r1=cross(sy,normal),r2=cross(normal,sx); float d5=dot(sx,r1)*faceDirection; vec3 g5=sign(d5)*(dFdx(h)*r1+dFdy(h)*r2); normal=normalize(abs(d5)*normal-g5*clamp(1.6-length(p5)*.07,0.,1.)); }
#endif
#ifdef VAI4
 { float x4=vO4.x,y4=vO4.y,q4=x4*1.0+vO4.z*.55; float e4=smoothstep(.62,.10,y4),v4=smoothstep(.58,.86,y4); float h=.0085*sin(q4*24.+3.0*n4(vec2(q4*3.,y4*2.)))*e4+.0065*n4(vec2(q4*6.+y4*4.,y4*7.-q4*3.))+.007*sin((abs(x4)*1.4+y4)*34.+3.*n4(vec2(q4*5.,y4*5.)))*v4*smoothstep(.06,.22,abs(x4));
   vec3 p4=-vViewPosition,sx=dFdx(p4),sy=dFdy(p4),r1=cross(sy,normal),r2=cross(normal,sx); float d4=dot(sx,r1)*faceDirection; vec3 g=sign(d4)*(dFdx(h)*r1+dFdy(h)*r2); normal=normalize(abs(d4)*normal-g); }
#endif`)
    .replace('#include <opaque_fragment>',`{ vec3 vd4=normalize(vViewPosition),up4=normalize((viewMatrix*vec4(0.,1.,0.,0.)).xyz); float nv4=clamp(dot(normal,vd4),0.,1.),u4=dot(normal,up4); vec3 L4=up4,K4=vec3(0.);
#if NUM_DIR_LIGHTS > 0
 L4=directionalLights[0].direction; K4=directionalLights[0].color;
#endif
 float nl4=dot(normal,L4),r4=pow(1.-nv4,3.)*(1.-smoothstep(.975,.998,u4))*(.40+.60*clamp(u4*.8+.45,0.,1.)); outgoingLight+=mix(vec3(${c.r.toFixed(3)},${c.g.toFixed(3)},${c.b.toFixed(3)}),K4*.30,clamp(nl4*.7+.45,0.,1.))*r4*${vien.toFixed(3)}*(diffuseColor.rgb*.8+.2);
#ifdef DA4
 { float s=exp(-pow((nl4-.04)/.30,2.)); outgoingLight+=diffuseColor.rgb*vec3(1.,.30,.17)*K4*s*.040; outgoingLight+=diffuseColor.rgb*vec3(1.,.42,.28)*K4*pow(1.-nv4,2.)*.022; float h=pow(clamp(dot(normal,normalize(L4+vd4)),0.,1.),26.); outgoingLight+=K4*h*.014; }
#endif
#ifdef VAI4
 outgoingLight+=diffuseColor.rgb*pow(1.-nv4,2.)*.20*(K4*.25+.3);
#endif
#ifdef TOC4
 { float q=dot(normal,normalize(up4*1.1+L4*.55+vd4*.35))+(s4-.5)*.09; float b=smoothstep(.80,.875,q)*(1.-smoothstep(.915,.975,q)); outgoingLight+=vec3(.50,.56,.72)*b*(.35+.65*s4)*.42; }
#endif
}\n#include <opaque_fragment>`); } };
// ---- kết cấu mắt
const cv=(w,h,f)=>{ const c=document.createElement('canvas'); c.width=w; c.height=h; f(c.getContext('2d'),w,h); const t=new THREE.CanvasTexture(c); t.colorSpace=THREE.SRGBColorSpace; t.anisotropy=8; return t; };
let TR,TN; const T=n=>n==='tr'?(TR??=cv(256,256,(x,w)=>{ x.fillStyle='#fffdf8'; x.fillRect(0,0,w,w); const g=x.createLinearGradient(0,0,0,w); g.addColorStop(0,'rgba(116,120,160,.85)'); g.addColorStop(.26,'rgba(170,176,208,.42)'); g.addColorStop(.52,'rgba(255,255,255,0)'); x.fillStyle=g; x.fillRect(0,0,w,w); const r=x.createRadialGradient(w/2,w/2,w*.36,w/2,w/2,w*.5); r.addColorStop(0,'rgba(120,90,110,0)'); r.addColorStop(1,'rgba(120,80,100,.34)'); x.fillStyle=r; x.fillRect(0,0,w,w); }))
 :(TN??=cv(256,256,(x,w)=>{ x.fillStyle='#0d0605'; x.fillRect(0,0,w,w); let g=x.createRadialGradient(w/2,w*.60,w*.05,w/2,w*.56,w*.43); g.addColorStop(0,'#c07a34'); g.addColorStop(.45,'#7c4419'); g.addColorStop(.85,'#3a1c0c'); g.addColorStop(1,'#0d0605'); x.fillStyle=g; x.beginPath(); x.arc(w/2,w/2,w*.43,0,7); x.fill(); x.save(); x.translate(w/2,w/2); for(let i=0;i<46;i++){ x.rotate(6.2832/46); x.strokeStyle=i%2?'rgba(255,196,110,.20)':'rgba(20,8,4,.30)'; x.lineWidth=3; x.beginPath(); x.moveTo(0,w*.17); x.lineTo(0,w*.40); x.stroke(); } x.restore(); g=x.createLinearGradient(0,0,0,w); g.addColorStop(0,'rgba(8,3,3,.92)'); g.addColorStop(.42,'rgba(8,3,3,.45)'); g.addColorStop(.72,'rgba(8,3,3,0)'); x.fillStyle=g; x.fillRect(0,0,w,w); x.fillStyle='#070303'; x.beginPath(); x.arc(w/2,w*.49,w*.235,0,7); x.fill(); x.fillStyle='rgba(255,236,206,.88)'; x.beginPath(); x.ellipse(w*.66,w*.70,w*.070,w*.055,-.6,0,7); x.fill(); }));
export const mat4=(n,e)=>new THREE.MeshStandardMaterial({map:T(n),roughness:.35,emissive:'#fff',emissiveMap:T(n),emissiveIntensity:e});
// ---- lọn tóc: ống dẹt thuôn nhọn, viền mờ dần ở gốc nên mọc liền khỏi chỏm tóc
export const hullToc=(w,c)=>{ const m=new THREE.MeshBasicMaterial({color:c,side:THREE.BackSide}); m.onBeforeCompile=s=>{ s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nattribute float vi4;').replace('#include <begin_vertex>',`vec3 transformed=position+normalize(normal)*(${w.toFixed(4)}*vi4-.004*(1.-vi4));`); }; m.customProgramCacheKey=()=>'ht4'+w; return m; };
export const lonToc=(L)=>{ const P=[],I=[],K=[]; const nv=20,nu=14; for(const {p,r,d=.62,mu=1.05,om=0} of L){ const cu=new THREE.CatmullRomCurve3(p.map(q=>new THREE.Vector3(...q))),F=cu.computeFrenetFrames(nv,false),b0=P.length/3; for(let j=0;j<=nv;j++){ const v=j/nv,c=cu.getPointAt(v),R=r*(.80+.42*Math.sin(Math.PI*Math.min(1,v*.62+.10)))*Math.pow(Math.max(0,1-v),mu)+.0015; const T_=F.tangents[j],Z=om?c.clone().multiply(new THREE.Vector3(1.1,1,1.6)).normalize():new THREE.Vector3(0,0,1),A=new THREE.Vector3().crossVectors(T_,Z).normalize(),B=new THREE.Vector3().crossVectors(A,T_).normalize(); for(let i=0;i<=nu;i++){ const a=i/nu*6.2832,q=1+.10*Math.cos(a*3+1)*Math.min(1,v*3); P.push(c.x+(A.x*Math.cos(a)+B.x*Math.sin(a)*d)*R*q,c.y+(A.y*Math.cos(a)+B.y*Math.sin(a)*d)*R*q,c.z+(A.z*Math.cos(a)+B.z*Math.sin(a)*d)*R*q); const e=Math.min(1,Math.max(0,(v-.10)/.30)); K.push(e*e*(3-2*e)); if(j<nv&&i<nu){ const o=b0+j*(nu+1)+i; I.push(o,o+nu+1,o+1,o+1,o+nu+1,o+nu+2); } } } } const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.Float32BufferAttribute(P,3)); g.setAttribute('vi4',new THREE.Float32BufferAttribute(K,1)); g.setIndex(I); g.computeVertexNormals(); return g; };
