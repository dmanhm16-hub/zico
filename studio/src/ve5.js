// MÁY DỰNG v5: công tắc chung, đồng hồ cho lò xo, ánh sáng môi trường theo trời. Phim cũ không bật nên không đổi.
import * as THREE from 'three';
import { sang4 } from './ve4.js';
/** on: bật nhân vật v5. khung: số khung đang dựng (main.js đặt). phu=1: đang tính khung phụ để nhoè, lò xo đứng yên */
export const V5={on:0,khung:-1,phu:0};
export const sang5=(o={})=>{ V5.on=1; sang4({vien:.30,...o}); };
/** LÒ XO: trả về giá trị đuổi theo đích có trớn. w = độ nhanh (rad/giây), z = độ hãm (<1 thì nảy qua rồi về).
 *  Mỗi khung chỉ bước một lần; nhảy cóc khung thì về đúng đích (main.js đã chạy mồi từ đầu cảnh nên không lộ). */
export const loxo=(st,dich,w=14,z=.7)=>{ const n=dich.length; if(V5.khung<0)return dich.slice();
  if(st.n!==V5.khung&&!V5.phu){ if(st.n===V5.khung-1){ st.px=st.x; st.pv=st.v; } else { st.px=dich.slice(); st.pv=new Array(n).fill(0); } st.n=V5.khung; }
  if(st.px===undefined)return dich.slice();
  if(!V5.phu){ const x=st.px.slice(),v=st.pv.slice(),h=1/120; for(let k=0;k<4;k++)for(let i=0;i<n;i++){ v[i]+=(w*w*(dich[i]-x[i])-2*z*w*v[i])*h; x[i]+=v[i]*h; } st.x=x; st.v=v; st.d=dich.slice(); return x.slice(); }
  return st.x.map((a,i)=>a+(dich[i]-st.d[i])); };
/** QUÁN TÍNH HOÁ: bám đích tuyệt đối, chỉ khi đích nhảy đột ngột (đổi tư thế) mới lướt qua trong khoảng 0,2 giây */
export const quan=(st,dich,nguong=.10,k=15)=>{ const n=dich.length; if(V5.khung<0)return dich.slice();
  if(st.n!==V5.khung&&!V5.phu){ if(st.n===V5.khung-1){ st.pr=st.r; st.pd=st.d; } else { st.pr=new Array(n).fill(0); st.pd=dich.slice(); } st.n=V5.khung; }
  if(!st.pr)return dich.slice();
  if(!V5.phu){ let d=0; for(let i=0;i<n;i++)d=Math.max(d,Math.abs(dich[i]-st.pd[i])); const f=Math.exp(-k/30); st.r=st.pr.map((r,i)=>(r+(d>nguong?st.pd[i]-dich[i]:0))*f); st.d=dich.slice(); }
  return dich.map((a,i)=>a+st.r[i]); };
/** giá trị của khung trước (đo vận tốc) */
export const truoc=(st,x)=>{ if(V5.khung<0)return x; if(st.n!==V5.khung&&!V5.phu){ st.p=st.n===V5.khung-1?st.x:x.slice(); st.n=V5.khung; } if(!V5.phu)st.x=x.slice(); return st.p||x; };
export const bam5=x=>{ const s=Math.sin(x*127.1+11.7)*43758.5453; return s-Math.floor(s); };
/** ÁNH SÁNG MÔI TRƯỜNG: bầu trời của chính cảnh đó hắt màu lên mọi vật (thay cho một phần đèn bán cầu phẳng) */
let PM; export const moiTruong=(R,scene,k=.42)=>{ const h=scene.children.find(o=>o.isHemisphereLight),d=scene.children.find(o=>o.isDirectionalLight); if(!h)return null; PM??=new THREE.PMREMGenerator(R);
  const s=new THREE.Scene(),C=(c,i)=>new THREE.Color(c).multiplyScalar(i),n=d?d.position.clone().normalize():new THREE.Vector3(0,1,0); const m=new THREE.ShaderMaterial({side:THREE.BackSide,uniforms:{a:{value:C(h.color,h.intensity*.95)},b:{value:C(h.groundColor,h.intensity*.75)},m:{value:C(scene.fog?scene.fog.color:h.color,h.intensity*.85)},L:{value:n},K:{value:d?C(d.color,d.intensity*.9):C('#000',0)}},vertexShader:'varying vec3 p;void main(){p=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'uniform vec3 a,b,m,L,K;varying vec3 p;void main(){vec3 d=normalize(p);vec3 c=d.y>0.?mix(m,a,pow(d.y,.55)):mix(m*.8,b,pow(-d.y,.4));float s=max(0.,dot(d,L));c+=K*(pow(s,14.)*.55+pow(s,90.)*3.);gl_FragColor=vec4(c,1.);}'});
  const q=new THREE.Mesh(new THREE.SphereGeometry(10,32,20),m); s.add(q); const rt=PM.fromScene(s,0,.1,20); q.geometry.dispose(); m.dispose(); scene.environment=rt.texture; scene.environmentIntensity=k; h.intensity*=1-.62*k; return rt; };
