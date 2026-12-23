import * as THREE from 'three';
import {V,cl,mix,ss,NOISE} from './util.js';
const prof=s=>{const k=[[0,0],[.03,.42],[.1,.72],[.22,.95],[.36,1],[.5,.86],[.65,.58],[.8,.3],[.92,.13],[1,.05]];for(let i=1;i<k.length;i++)if(s<=k[i][0])return mix(k[i-1][1],k[i][1],i<3?(s-k[i-1][0])/(k[i][0]-k[i-1][0]):ss(k[i-1][0],k[i][0],s)*.5+.5*(s-k[i-1][0])/(k[i][0]-k[i-1][0]));return .05};
const R=.15,MS=.34;const mouthY=s=>-.02-.05*ss(.0,MS,s);
export const LEN=70;
export class Whale{constructor(){this.g=new THREE.Group();const U=this.U={uT:{value:0},uLit:{value:0},uAmp:{value:1},uFog:{value:new THREE.Color(.1,.08,.25)},uFd:{value:.0035},uK:{value:V(-.4,.6,-.5).normalize()},uDay:{value:0},uGlow:{value:0}};
 this.m=new THREE.ShaderMaterial({uniforms:U,side:2,vertexShader:`attribute float inn;uniform float uT,uAmp;varying vec3 n,w,o;varying float i;void main(){vec3 p=position;o=p;i=inn;vec4 l=modelMatrix*vec4(p,1.);w=l.xyz;n=mat3(modelMatrix)*normal;gl_Position=projectionMatrix*viewMatrix*l;}`,
 fragmentShader:NOISE+`uniform float uT,uLit,uFd,uDay,uGlow;uniform vec3 uFog,uK;varying vec3 n,w,o;varying float i;void main(){vec3 N=normalize(n),E=normalize(cameraPosition-w);if(!gl_FrontFacing)N=-N;float f=pow(1.-max(dot(N,E),0.),2.8),l=max(dot(N,uK),0.);
  vec2 q=vec2(o.z*14.,(o.y+abs(o.x)*.8)*15.);float s=fbm(q*1.6+vec2(uT*.35,0.));float belly=smoothstep(.0,-.07,o.y);float gr=belly*smoothstep(-.1,.1,o.z)*(.5+.5*sin(o.x*240.));
  vec3 dk=vec3(.018,.012,.05)+vec3(.07,.04,.17)*l*.6+f*vec3(.42,.08,.44)*(.3+.8*s)+vec3(.32,.05,.4)*smoothstep(.56,.75,s)*.35-gr*.012;
  vec3 lt=mix(vec3(.09,.36,.56),vec3(.72,.86,.84),belly*(1.-.5*gr));lt*=.34+.75*l+.25*uDay;lt+=f*vec3(.35,.95,.95)*.7;vec2 g=q*2.6;vec2 id=floor(g);float h=h21(id);vec2 c=fract(g)-.5-(vec2(h21(id+2.),h21(id+4.))-.5)*.5;lt+=step(.55,h)*exp(-dot(c,c)*70.)*vec3(1.,.82,.45)*(1.2+.8*sin(uT*2.+h*40.));lt+=vec3(.4,1.,.85)*exp(-pow((s-.5)*22.,2.))*.35;
  vec3 k=mix(dk,lt,uLit);float cr=exp(-pow((s-.48)*30.,2.));k+=uGlow*cr*vec3(1.3,1.,.65)*2.;
  float dep=clamp(i>1.2?o.z/.34:(o.z-.16)/.34,0.,1.);float rg=.55+.45*sin(o.x*260.);k=mix(k,mix(vec3(.5,.05,.42),vec3(.95,.5,.45),uLit)*(pow(dep,1.6)*rg*.8+.02),smoothstep(.3,.7,i));
  float d=length(w-cameraPosition);k=mix(uFog,k,exp(-d*uFd));gl_FragColor=vec4(k,1.);}`});
 const mk=(fn,A,B)=>{const P=[],N=[],I=[];for(let j=0;j<=A;j++)for(let i=0;i<=B;i++){const r=fn(j/A,i/B);P.push(r[0],r[1],r[2]);N.push(r[3]||0);if(j<A&&i<B){const q=j*(B+1)+i;I.push(q,q+1,q+B+1,q+1,q+B+2,q+B+1)}}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('inn',new THREE.Float32BufferAttribute(N,1));g.setIndex(I);g.computeVertexNormals();return g};
 this.bodyG=mk((s,a)=>{s=Math.pow(s,1.25);const r=prof(s)*R,th=a*6.2832;let x=Math.sin(th)*r*1.08,y=Math.cos(th)*r*.88+ .02*ss(.5,1,s),inn=0;if(s<MS){const m=mouthY(s);if(y<m){inn=1;y=m+.035*(1-Math.pow(x/(r*1.08+1e-4),2))*ss(0,.06,s)}}return[x,y,.5-s,inn]},130,150);this.base=this.bodyG.attributes.position.array.slice();
 this.g.add(this.body=new THREE.Mesh(this.bodyG,this.m));
 this.jaw=new THREE.Group();this.jaw.position.set(0,mouthY(MS),.5-MS);this.g.add(this.jaw);
 const jg=mk((s,a)=>{const S=s*(MS+.03),r=prof(S)*R*.985,th=a*6.2832;let x=Math.sin(th)*r*1.08,y=Math.cos(th)*r*.92,inn=0;const m=mouthY(S);if(y>m){inn=2;y=m-.03*(1-Math.pow(x/(r*1.08+1e-4),2))*ss(0,.06,S)}return[x,y-mouthY(MS),MS-S,inn]},40,120);this.jaw.add(new THREE.Mesh(jg,this.m));
 const fin=(L,W)=>mk((s,a)=>{const th=a*6.2832,w=W*Math.sin(Math.pow(s,.6)*3.0)*.5+.003;return[s*L,Math.sin(th)*w*.16-(s*s)*.03,Math.cos(th)*w-s*s*L*.55]},20,16);
 this.fins=[-1,1].map(q=>{const p=new THREE.Group();p.position.set(.13*q,-.075,.1);const m=new THREE.Mesh(fin(.26,.1),this.m);m.scale.x=q;p.add(m);this.g.add(p);return p});
 this.tail=new THREE.Group();this.g.add(this.tail);for(const q of[-1,1]){const m=new THREE.Mesh(fin(.17,.1),this.m);m.scale.x=q;this.tail.add(m)}
 this.eyeM=new THREE.MeshBasicMaterial({color:'#ff4fd0'});this.pupM=new THREE.MeshBasicMaterial({color:'#160a24'});this.eyes=[-1,1].map(q=>{const e=new THREE.Group();e.position.set(.146*q,.014,.292);e.rotation.y=q*1.15;e.scale.setScalar(1.35);const a=new THREE.Mesh(new THREE.SphereGeometry(.0165,20,14).scale(1.15,1,.6),this.eyeM),b=new THREE.Mesh(new THREE.SphereGeometry(.0085,14,10).scale(1,1,.5),this.pupM);b.position.set(q*-.004,0,.0085);const c=new THREE.Mesh(new THREE.SphereGeometry(.0028,8,6),new THREE.MeshBasicMaterial({color:'#fff'}));c.position.set(.002,.005,.0125);e.add(a,b,c);this.g.add(e);return e});
 this.g.scale.setScalar(LEN);this.g.traverse(o=>o.frustumCulled=false)}
 wave(z,t){const s=.5-z;return .045*this.amp*Math.pow(cl((s-.25)/.75),1.5)*Math.sin(s*5-t*1.7)}
 set({pos,dir=null,yaw=0,pitch=0,roll=0,t,jaw=0,lit=0,amp=1,scale=1,glow=0,lid=0}){this.amp=amp;if(dir){yaw=Math.atan2(dir.x,dir.z);pitch=-Math.atan2(dir.y,Math.hypot(dir.x,dir.z))}
  this.g.position.copy(pos);this.g.rotation.set(pitch,yaw,roll,'YXZ');this.g.scale.setScalar(LEN*scale);this.U.uT.value=t;this.U.uLit.value=lit;this.U.uGlow.value=glow;
  const a=this.bodyG.attributes.position;for(let i=0;i<a.count;i++)a.array[i*3+1]=this.base[i*3+1]+this.wave(this.base[i*3+2],t);a.needsUpdate=true;
  this.jaw.rotation.x=jaw*.6+.02;this.fins.forEach((f,i)=>{f.rotation.z=(i?1:-1)*(-.25+.32*Math.sin(t*1.7+.5)*amp)});this.tail.position.set(0,.02+this.wave(-.48,t),-.47);this.tail.rotation.x=-.35*Math.cos(5-t*1.7)*amp;
  this.eyeM.color.set('#ff4fd0').multiplyScalar(2.2).lerp(new THREE.Color('#ffe6a8').multiplyScalar(1.3),lit);this.eyes.forEach(e=>e.scale.y=1.35*mix(mix(.62,1,lit),.12,lid));this.g.updateMatrixWorld(true)}
 at(x,y,z){return this.g.localToWorld(V(x,y,z))}}
