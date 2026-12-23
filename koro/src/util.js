import * as THREE from 'three';
export const V=(x=0,y=0,z=0)=>new THREE.Vector3(x,y,z);
export const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
export const mix=(a,b,t)=>a+(b-a)*t;
export const ss=(a,b,x)=>{const t=cl((x-a)/(b-a));return t*t*(3-2*t)};
export const outBack=t=>{t=cl(t)-1;return 1+2.7*t*t*t+1.7*t*t};
export const vmix=(a,b,t)=>a.clone().lerp(b,t);
export function rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
export const hash=n=>{const s=Math.sin(n*127.1+11.7)*43758.5453;return s-Math.floor(s)};
export const n1=x=>{const i=Math.floor(x),f=x-i,u=f*f*(3-2*f);return mix(hash(i),hash(i+1),u)*2-1};
// keyframes: [[t,v],...] smoothstep between; v is a number or Vector3
export function kf(t,k){if(t<=k[0][0])return k[0][1]?.clone?.()??k[0][1];for(let i=1;i<k.length;i++)if(t<=k[i][0]){const u=ss(k[i-1][0],k[i][0],t),a=k[i-1][1],b=k[i][1];return typeof a==='number'?mix(a,b,u):vmix(a,b,u)}const e=k[k.length-1][1];return e?.clone?.()??e}
export const spline=(pts,u)=>new THREE.CatmullRomCurve3(pts).getPoint(cl(u));
export const NOISE=`
float h21(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*vn(p);p=p*2.03+17.;a*=.5;}return s;}`;
export const rimU={uRim:{value:new THREE.Color(.35,.4,.9)},uT:{value:0}};
const DETAIL=`
float h31(vec3 p){p=fract(p*vec3(.1031,.11369,.13787));p+=dot(p,p.yzx+19.19);return fract((p.x+p.y)*p.z);}
float n3(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h31(i),h31(i+vec3(1,0,0)),f.x),mix(h31(i+vec3(0,1,0)),h31(i+vec3(1,1,0)),f.x),f.y),mix(mix(h31(i+vec3(0,0,1)),h31(i+vec3(1,0,1)),f.x),mix(h31(i+vec3(0,1,1)),h31(i+vec3(1,1,1)),f.x),f.y),f.z);}`;
const DH={
 knit:`vec2 k=p.xy;float r=floor(k.y);vec2 c=fract(k)-.5;float d=abs(abs(c.x)-.25+c.y*.22);return (1.-smoothstep(.06,.26,d))*(1.-.6*pow(abs(c.y)*2.,4.));`,
 weave:`return .5+.25*sin(p.x*6.283)*step(.5,fract(p.y*.5+.25*floor(p.x)))+.25*sin(p.y*6.283)+.2*n3(p*.15);`,
 wood:`return n3(vec3(p.x*6.,p.y*.7,p.z*6.))*.7+.3*n3(p*vec3(14.,2.,14.));`,
 skin:`return n3(p*1.)*.6+n3(p*.13)*.4;`,
 noise:`return n3(p)*.55+n3(p*2.3)*.3+n3(p*5.1)*.15;`,
 world:`if(vDuv.x>1.5)return .5*n3(vOP*1.7)+.5*n3(vOP*6.);if(vDuv.x>.5){float r=floor(vDuv.z);vec2 c=vec2(fract(vDuv.y+.5*mod(r,2.)),fract(vDuv.z));float e=length((c-vec2(.5,.62))*vec2(1.,.9));return (1.-c.y)*.75*smoothstep(.62,.5,e)+.2*h31(vec3(floor(vDuv.y+.5*mod(r,2.)),r,3.));}return n3(vOP*2.6)*.5+n3(vOP*vec3(7.,3.,7.))*.5;`};
// PBR surface with procedural bump + coloured rim. detail: key of DH, ds: scale, db: bump depth, dc: albedo contrast, duv: use 'duv' attribute
export function mat(o={}){const {rim=1,detail=null,ds=1,db=.01,dc=.25,duv=false,sss=0,wind=0,...r}=o;const m=new THREE.MeshStandardMaterial({roughness:.82,metalness:0,...r});
 m.onBeforeCompile=s=>{s.uniforms.uRim=rimU.uRim;s.uniforms.uT=rimU.uT;const F=x=>Number(x).toFixed(5),W=detail==='world';
  s.vertexShader=s.vertexShader.replace('#include <common>',`#include <common>\nvarying vec3 vOP;uniform float uT;${duv?'attribute vec2 duv;':''}${W?'attribute vec3 duv;varying vec3 vDuv;':''}`).replace('#include <begin_vertex>',`#include <begin_vertex>\nvOP=${duv?'vec3(duv,0.)':'position'};${W?'vDuv=duv;':''}${wind?`vec3 iw=(modelMatrix*instanceMatrix*vec4(0.,0.,0.,1.)).xyz;float bn=position.y*position.y*${F(wind)};transformed.x+=bn*(sin(uT*1.9+iw.x*.5+iw.z*.3)+.5*sin(uT*4.3+iw.z*1.7));transformed.z+=bn*.6*sin(uT*2.3+iw.x*.8);`:''}`);
  let f=s.fragmentShader.replace('#include <common>',`#include <common>\nuniform vec3 uRim;varying vec3 vOP;${W?'varying vec3 vDuv;':''}${detail?DETAIL+`float dh(vec3 p){${DH[detail]}}`:''}`);
  if(detail)f=f.replace('#include <color_fragment>',`#include <color_fragment>\nvec3 dq=vOP*${F(ds)};float dfa=1.-smoothstep(.25,.9,max(length(fwidth(dq)),${W?'length(fwidth(vDuv.yz))':'0.'}));float dhv=dh(dq);diffuseColor.rgb*=1.+${F(dc)}*(dhv-.5)*(.25+.75*dfa);`).replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>\n{vec3 sx=dFdx(vViewPosition),sy=dFdy(vViewPosition);vec3 r1=cross(sy,normal),r2=cross(normal,sx);float dt=dot(sx,r1);vec3 g=sign(dt)*(dFdx(dhv)*r1+dFdy(dhv)*r2);normal=normalize(abs(dt)*normal+${F(db)}*dfa*g);}`);
  f=f.replace('#include <opaque_fragment>',`float rf=pow(1.-clamp(dot(normalize(normal),normalize(vViewPosition)),0.,1.),3.);outgoingLight+=uRim*rf*${F(rim)};${sss?`outgoingLight+=diffuseColor.rgb*vec3(1.,.32,.18)*${F(sss)}*(.25+rf)*(.3+dot(reflectedLight.directDiffuse,vec3(.4)));`:''}\n#include <opaque_fragment>`);s.fragmentShader=f};
 m.customProgramCacheKey=()=>['k',rim,detail,ds,db,dc,duv,sss,wind].join();return m}
