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
export const rimU={uRim:{value:new THREE.Color(.35,.4,.9)}};
export function mat(o={}){const {rim=1,...r}=o;const m=new THREE.MeshLambertMaterial(r);
 m.onBeforeCompile=s=>{s.uniforms.uRim=rimU.uRim;s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nuniform vec3 uRim;').replace('#include <opaque_fragment>',`float rf=pow(1.-clamp(dot(normalize(normal),normalize(vViewPosition)),0.,1.),3.);outgoingLight+=uRim*rf*${rim.toFixed(2)};\n#include <opaque_fragment>`)};
 m.customProgramCacheKey=()=>'rim'+rim;return m}
