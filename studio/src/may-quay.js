// MÁY QUAY v2: đường bay cong, lia vút có nhoè, dolly-zoom, đóng băng thời gian, máy gắn người, rung tay nhiều tầng.
import * as THREE from 'three';
const V=(x=0,y=0,z=0)=>new THREE.Vector3(x,y,z), cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), ez=k=>{ k=cl(k); return k*k*(3-2*k); };
/** ồn mượt nhiều tầng (run tay người cầm máy), -1..1 */
export const on=(t,s=0)=>Math.sin(t*1.31+s*7.1)*.42+Math.sin(t*2.77+s*3.3)*.28+Math.sin(t*5.13+s*1.7)*.18+Math.sin(t*9.7+s*5.9)*.08;
// nội suy Hermite theo mốc thời gian. bay=1: Catmull-Rom (lượn liền mạch qua mốc); bay=0: PCHIP (dừng gọn ở mốc, không vọt lố)
const kenh=(T,Y,bay,dau,cuoi)=>{ const n=T.length,d=[],m=Array(n).fill(0); for(let i=0;i<n-1;i++)d.push((Y[i+1]-Y[i])/(T[i+1]-T[i]));
  for(let i=1;i<n-1;i++){ const a=d[i-1],b=d[i]; if(bay)m[i]=(Y[i+1]-Y[i-1])/(T[i+1]-T[i-1]); else if(a*b>0){ const h0=T[i]-T[i-1],h1=T[i+1]-T[i],w1=2*h1+h0,w2=h1+2*h0; m[i]=(w1+w2)/(w1/a+w2/b); } }
  if(n>1){ m[0]=dau?d[0]*(dau===1?1:dau):0; m[n-1]=cuoi?d[n-2]*(cuoi===1?1:cuoi):0; }
  return t=>{ if(n<2||t<=T[0])return Y[0]; if(t>=T[n-1])return Y[n-1]; let i=0; while(t>T[i+1])i++; const h=T[i+1]-T[i],u=(t-T[i])/h,u2=u*u,u3=u2*u; return (2*u3-3*u2+1)*Y[i]+(u3-2*u2+u)*h*m[i]+(-2*u3+3*u2)*Y[i+1]+(u3-u2)*h*m[i+1]; }; };
/** đặt máy: p vị trí, l điểm nhìn; o: fov, xoay (rad, nghiêng khung), net (điểm lấy nét), mo (xoá phông), tay (rung tay), rung [[mốc, biên độ, tắt dần]] */
export const datMay=(c,t,p,l,o={})=>{ const h=o.tay??.012; let dx=0,dy=0,dr=0; for(const [a,b,g] of o.rung||[]){ const q=t-a; if(q>0&&q<2){ const e=b*Math.exp(-q*(g||7)); dx+=e*Math.sin(q*61+a); dy+=e*Math.cos(q*73+a*2); dr+=e*.35*Math.sin(q*47); } }
  if(o.fov&&Math.abs(c.fov-o.fov)>1e-4){ c.fov=o.fov; c.updateProjectionMatrix(); } const D=Math.hypot(l[0]-p[0],l[1]-p[1],l[2]-p[2]);
  c.position.set(p[0]+on(t,1)*h+dx*.5,p[1]+on(t,2)*h*.8+dy*.5,p[2]+on(t,3)*h*.5); c.up.set(0,1,0); c.lookAt(l[0]+on(t,4)*h*.35*D+dx*.25*D,l[1]+on(t,5)*h*.35*D+dy*.25*D,l[2]); c.rotateZ((o.xoay||0)+on(t,6)*h*.35+dr);
  const n=o.net||l; c.userData.net=Math.max(.16,V(...n).sub(c.position).dot(c.getWorldDirection(V()))); c.userData.mo=o.mo??.6; };
/** đường máy theo mốc. K=[[giây,[vị trí],[điểm nhìn],{f,r,n,mo}],...] ; o: bay, dau/cuoi=1 giữ nguyên tốc độ ở đầu/cuối (để nối lia), tay, rung.
 *  trả về (t,{dp:[x,y,z] cộng thêm khi bám theo người, ...}) */
export const quay=(c,K,o={})=>{ const T=K.map(k=>k[0]); let f=c.fov,r=0,mo=o.mo??.6; const A=K.map(k=>{ const q=k[3]||{}; f=q.f??f; r=q.r??r; mo=q.mo??mo; return [...k[1],...k[2],f,r,mo,...(q.n||k[2])]; }); const H=A[0].map((_,j)=>kenh(T,A.map(a=>a[j]),o.bay&&j<6,o.dau,o.cuoi));
  return (t,x={})=>{ const v=H.map(h=>h(t)),d=x.dp||[0,0,0]; datMay(c,t,[v[0]+d[0],v[1]+d[1],v[2]+d[2]],[v[3]+d[0],v[4]+d[1],v[5]+d[2]],{fov:v[6],xoay:v[7],mo:v[8],net:x.net||[v[9]+d[0],v[10]+d[1],v[11]+d[2]],tay:o.tay,rung:o.rung,...x}); }; };
/** bay vòng quanh tâm: G=[[giây, góc(rad), bán kính, cao, {f,r}]] góc 0 = phía trước (+z) */
export const vongQuanh=(c,tam,G,o={})=>quay(c,G.flatMap((g,i)=>{ const q=[[g[0],g]]; const s=G[i+1]; if(s){ const n=Math.max(1,Math.ceil(Math.abs(s[1]-g[1])/.35)); for(let j=1;j<n;j++){ const u=j/n; q.push([g[0]+(s[0]-g[0])*u,g.map((v,k)=>k<4?v+(s[k]-v)*u:undefined)]); } } return q.map(([t,a])=>[t,[tam[0]+Math.sin(a[1])*a[2],a[3],tam[2]+Math.cos(a[1])*a[2]],tam,a[4]||{}]); }),{bay:1,...o});
/** dolly-zoom: chủ thể giữ nguyên cỡ, phông nền phình ra / co lại. cao = bề cao khung tại chủ thể */
export const vertigo=(c,t,{tam,huong=[0,0,1],cao=1.6,f0=16,f1=75,t0=0,d=1,...o})=>{ const f=f0+(f1-f0)*ez((t-t0)/d),D=cao/2/Math.tan(f*Math.PI/360); datMay(c,t,tam.map((v,i)=>v+huong[i]*D),tam,{fov:f,...o}); };
/** đứng một chỗ xoay máy: K=[[giây, góc ngang, góc dọc, fov]] ; góc 0 nhìn về -z, dương = quay sang phải */
export const xoayCho=(c,p,K,o={})=>{ const T=K.map(k=>k[0]),H=[1,2,3].map(j=>kenh(T,K.map(k=>k[j]),0)); return (t,x={})=>{ const [a,b,f]=H.map(h=>h(t)),R=o.xa||3; datMay(c,t,p,[p[0]+Math.sin(a)*Math.cos(b)*R,p[1]+Math.sin(b)*R,p[2]-Math.cos(a)*Math.cos(b)*R],{fov:f,tay:o.tay,rung:o.rung,mo:o.mo,...x}); }; };
/** số lát nhoè chuyển động: chỉ bật quanh các mốc cần (đỡ tốn). L=[[từ,đến,số lát]] */
export const nhoe=(...L)=>t=>{ for(const [a,b,n] of L)if(t>=a&&t<=b)return n||6; return 1; };
/** thời gian bẻ cong: mốc [[giây thật, giây trong cảnh]] nối tuyến tính mượt → chậm, đứng hình, nhanh */
export const beGio=K=>{ const f=kenh(K.map(k=>k[0]),K.map(k=>k[1]),0,1,1); return t=>f(t); };
/** nắng đi theo nhân vật khi chạy đường dài (bóng đổ không bị mất) */
export const nangTheo=(sc)=>{ let d; sc.traverse(o=>{ if(o.isDirectionalLight)d=o; }); if(!d)return ()=>{}; sc.add(d.target); const p=d.position.clone(); return (x,z)=>{ d.target.position.set(x,0,z); d.position.set(p.x+x,p.y,p.z+z); }; };
