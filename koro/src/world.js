import * as THREE from 'three';
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';
import {V,cl,mix,ss,rng,n1,hash,mat,NOISE} from './util.js';
export const HILL=V(70,6,-30), LAMP=V(8,0,13);
const LU={uSweep:{value:-1e4},uRel:{value:-1},uAll:{value:1},uT:{value:0}};
const LON=`uniform float uSweep,uRel,uAll,uT;float lon(vec3 p){float h=fract(sin(dot(floor(p.xz*2.),vec2(12.9,78.2)))*43758.5);
 float a=smoothstep(-3.,3.,p.x+h*5.-uSweep);a=max(a,smoothstep(0.,5.,uRel-length(p.xz)-h*5.));return a*uAll*(.86+.14*sin(uT*(2.+h*5.)+h*40.));}`;
export const lon=x=>Math.max(ss(-3,3,x+2-LU.uSweep.value),LU.uRel.value>25?1:0)*LU.uAll.value;
const col=(g,c)=>{g=g.index?g.toNonIndexed():g;g.deleteAttribute('uv');const n=g.attributes.position.count,a=new Float32Array(n*3),k=new THREE.Color(c);for(let i=0;i<n;i++)a.set([k.r,k.g,k.b],i*3);g.setAttribute('color',new THREE.BufferAttribute(a,3));return g};
const at=(g,x,y,z,ry=0,rx=0,rz=0)=>{g.applyMatrix4(new THREE.Matrix4().makeRotationFromEuler(new THREE.Euler(rx,ry,rz)).setPosition(x,y,z));return g};
function islandGeo(R,D,seed,hill=0){const A=56,top=7,bot=11,P=[],C=[],I=[];const g1=new THREE.Color('#3f7f78'),g2=new THREE.Color('#5fa383'),r1=new THREE.Color('#6a5a8c'),r2=new THREE.Color('#33295c');
 for(let j=0;j<=top+bot;j++)for(let i=0;i<A;i++){const a=i/A*Math.PI*2,w=1+.1*n1(seed+3+Math.cos(a)*2+5)+.09*n1(seed+Math.sin(a)*3+9);let r,y,c;
  if(j<=top){const u=j/top;r=R*u*w;y=hill*Math.pow(Math.cos(Math.min(1,u)*1.57),2)-(u>.95?.5:0);c=g1.clone().lerp(g2,hash(i*7+j*31+seed))}
  else{const u=(j-top)/bot;r=R*w*Math.pow(1-u,.75)*(1+.28*n1(seed+i*.9+j*3.1))*(j===top+1?1.02:1);y=-.6-D*Math.pow(u,1.25)*(1+.18*n1(i*.7+seed+j));c=r1.clone().lerp(r2,u*.9+.1*hash(i+j*9))}
  P.push(Math.cos(a)*r,y,Math.sin(a)*r);C.push(c.r,c.g,c.b);
  if(j<top+bot){const q=j*A+i,b=j*A+(i+1)%A;I.push(q,b,q+A,b,b+A,q+A)}}
 let g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('color',new THREE.Float32BufferAttribute(C,3));g.setIndex(I);g=g.toNonIndexed();g.computeVertexNormals();return g}
const ROOF=['#2f6f8f','#7a4a94','#b5567c','#3b5aa8','#4d8f7a','#94557a'],WALL=['#cdb8d6','#b9b7de','#d8c3c0','#a9b9d4'];
function house(S,W,x,y,z,ry,s,r){const w=1.5*s,h=(2.2+r()*1.6)*s,M=new THREE.Matrix4().makeRotationY(ry).setPosition(x,y,z),p=[];
 p.push(col(at(new THREE.CylinderGeometry(w*1.18,w*.95,h,4,1),0,h/2,0,Math.PI/4),WALL[r()*4|0]));
 const rh=(1.8+r()*1.5)*s;let rg=new THREE.CylinderGeometry(.04,w*1.62,rh,4,6);rg=at(rg,0,h+rh/2-.05,0,Math.PI/4);const a=rg.attributes.position,b=(r()-.5)*.9*s;for(let i=0;i<a.count;i++){const u=cl((a.getY(i)-h)/rh);a.setX(i,a.getX(i)+b*u*u);const sc=1-.35*Math.sin(u*3.14);a.setX(i,a.getX(i)*sc);a.setZ(i,a.getZ(i)*sc)}rg.computeVertexNormals();p.push(col(rg,ROOF[r()*6|0]));
 p.push(col(at(new THREE.BoxGeometry(.35*s,1.1*s,.35*s),w*.6,h+.7*s,-w*.3),'#7d6c97'));
 p.push(col(at(new THREE.CapsuleGeometry(.32*s,.6*s,3,8),0,.55*s,w*.72),'#4a3566'));
 for(const g of p){g.applyMatrix4(M);S.push(g)}
 for(let f=0;f<4;f++)for(const sx of [-.42,.42]){if(r()<.18)continue;const wy=h*.66,off=w*.79+.03;const g=at(new THREE.CapsuleGeometry(.17*s,.24*s,3,8).scale(1,1,.35),sx*w,wy,off);g.applyMatrix4(new THREE.Matrix4().makeRotationY(f*Math.PI/2));g.applyMatrix4(M);W.push(col(g,r()<.75?'#ffc36b':'#ff9f7a'))}}
function lampPost(S,L,x,y,z){S.push(col(at(new THREE.CylinderGeometry(.06,.1,3,8),x,y+1.5,z),'#3c3460'));S.push(col(at(new THREE.CylinderGeometry(.2,.26,.25,8),x,y+.12,z),'#3c3460'));S.push(col(at(new THREE.ConeGeometry(.34,.3,8),x,y+3.62,z),'#3c3460'));S.push(col(at(new THREE.CylinderGeometry(.2,.14,.08,8),x,y+3.02,z),'#3c3460'));L.push([x,y+3.25,z])}
function tree(S,x,y,z,s,r){S.push(col(at(new THREE.CylinderGeometry(.1*s,.2*s,1.6*s,6),x,y+.8*s,z,0,0,(r()-.5)*.2),'#5b4470'));for(let i=0;i<4;i++){const g=new THREE.IcosahedronGeometry((.95-.13*i)*s,1);S.push(col(at(g,x+(r()-.5)*.8*s,y+(1.7+i*.55)*s,z+(r()-.5)*.8*s),['#3a8f8a','#4aa58f','#357a86','#6bb893'][i]))}}
export const bridge=u=>{const a=V(22.3,0,-9.6),b=V(61.5,6,-26.4),p=a.lerp(b,u);p.y-=Math.sin(u*Math.PI)*3;return p};
export function buildWorld(scene,tex){const G=new THREE.Group();scene.add(G);const S=[],W=[],L=[],r=rng(7);
 S.push(islandGeo(25,30,1));const placed=[];
 for(let n=0,tr=0;n<19&&tr<4000;tr++){const a=r()*6.283,d=7+r()*14,x=Math.cos(a)*d,z=Math.sin(a)*d;if(Math.hypot(x-LAMP.x,z-LAMP.z)<7||(x>7&&Math.abs(z+x*.43)<6.2)||placed.some(q=>Math.hypot(q[0]-x,q[1]-z)<4.7))continue;placed.push([x,z]);house(S,W,x,0,z,Math.round(a/(Math.PI/6))*(Math.PI/6)+r()*.2,.95+r()*.4,r);n++}
 for(const [x,z] of [[0,0],[-6,3],[4,-5],[20,-6.5],[13,20],[-3,18],[-18,8]])lampPost(S,L,x,0,z);
 lampPost(S,[],LAMP.x,0,LAMP.z);
 for(const [x,z,s] of [[17,15,1.1],[2,20.5,1.2],[21,3,1],[-20,-6,1.2],[13.5,7.5,.7]])tree(S,x,0,z,s,r);
 for(let i=0;i<60;i++){const a=r()*6.283,d=Math.sqrt(r())*23;S.push(col(at(new THREE.IcosahedronGeometry(.12+r()*.2,0),Math.cos(a)*d,.03,Math.sin(a)*d),['#7ec0a0','#8a7fb5','#d58aa8'][r()*3|0]))}
 // hill island
 S.push(at(islandGeo(10,15,33,0),HILL.x,HILL.y,HILL.z));tree(S,HILL.x+4.5,HILL.y,HILL.z-5,1.6,r);tree(S,HILL.x-4,HILL.y,HILL.z-6.5,1.1,r);
 for(let i=0;i<16;i++){const a=i/16*6.283;S.push(col(at(new THREE.IcosahedronGeometry(.18+r()*.2,0),HILL.x+Math.cos(a)*2.1,HILL.y+.03,HILL.z+Math.sin(a)*2.1),'#5a4a7c'))}
 for(let i=0;i<=70;i++){const p=bridge(i/70);S.push(col(at(new THREE.BoxGeometry(.42,.08,1.7),p.x,p.y,p.z,.405),i%2?'#8d6f86':'#7a5f7c'));for(const s of[-1,1]){const ox=.34*s*.9,oz=.8*s;if(i%5==0)S.push(col(at(new THREE.CylinderGeometry(.045,.045,1,5),p.x+ox,p.y+.5,p.z+oz),'#5b4470'));S.push(col(at(new THREE.BoxGeometry(.62,.05,.05),p.x+ox,p.y+.95-.12*Math.sin((i%5)/5*3.14),p.z+oz,.405),'#c79a8a'))}}
 // satellites
 const sats=[[-52,5,-28,11],[-38,-4,40,9],[38,-7,46,10],[-10,9,-62,12],[34,12,-72,8],[-85,-2,14,13],[-70,14,-70,10],[92,-5,22,11],[10,-8,88,9],[110,10,-70,13],[-120,8,-40,15],[-40,18,-120,14]];
 sats.forEach(([x,y,z,R],k)=>{S.push(at(islandGeo(R,R*1.4,50+k*9),x,y,z));for(let i=0;i<4+(R>10?2:0);i++){const a=i*1.15+k,d=R*(.3+.4*r());house(S,W,x+Math.cos(a)*d,y,z+Math.sin(a)*d,a,.9+r()*.35,r)}lampPost(S,L,x,y,z);tree(S,x+R*.7,y,z+R*.2,1.2,r)});
 const m=new THREE.Mesh(mergeGeometries(S.map(g=>{g=g.index?g.toNonIndexed():g;if(g.attributes.uv)g.deleteAttribute('uv');return g})),mat({vertexColors:true,flatShading:true,rim:.35}));m.castShadow=m.receiveShadow=true;G.add(m);
 const wm=new THREE.ShaderMaterial({uniforms:LU,vertexColors:true,vertexShader:`varying vec3 c;varying vec3 wp;void main(){c=color;wp=(modelMatrix*vec4(position,1.)).xyz;gl_Position=projectionMatrix*viewMatrix*vec4(wp,1.);}`,fragmentShader:LON+`varying vec3 c;varying vec3 wp;void main(){gl_FragColor=vec4(mix(vec3(.02,.025,.07),c*1.9,lon(wp)),1.);}`});
 G.add(new THREE.Mesh(mergeGeometries(W),wm));
 // lamp globes + halos
 const lg=new THREE.BufferGeometry();lg.setAttribute('position',new THREE.Float32BufferAttribute(L.flat(),3));
 const lm=new THREE.ShaderMaterial({uniforms:{...LU,map:{value:tex.glow},uH:{value:1080}},transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,vertexShader:LON+`varying float o;uniform float uH;void main(){vec4 m=viewMatrix*vec4(position,1.);o=lon(position);gl_Position=projectionMatrix*m;gl_PointSize=min(700.,projectionMatrix[1][1]*uH*.5*5./-m.z);}`,fragmentShader:`uniform sampler2D map;varying float o;void main(){float a=texture2D(map,gl_PointCoord).r;gl_FragColor=vec4(vec3(1.,.66,.3)*(a*.9+pow(a,8.)*3.)*o,1.);}`});
 const lp=new THREE.Points(lg,lm);lp.frustumCulled=false;G.add(lp);
 const lampGlass=new THREE.Mesh(new THREE.SphereGeometry(.2,16,12),new THREE.MeshBasicMaterial());lampGlass.position.set(LAMP.x,3.25,LAMP.z);G.add(lampGlass);
 return{G,LU,lampGlass}}
export function buildSky(scene){const U={uDay:{value:0},uT:{value:0},uMoon:{value:V(-.45,.5,-.75).normalize()},uGloom:{value:0}};
 const COL=`uniform float uDay,uT,uGloom;uniform vec3 uMoon;vec3 skyc(float y){vec3 n=mix(vec3(.115,.085,.28),vec3(.04,.055,.22),smoothstep(-.02,.28,y));n=mix(n,vec3(.012,.018,.09),smoothstep(.2,.9,y));vec3 d=mix(vec3(1.,.5,.22),vec3(.72,.27,.4),smoothstep(-.02,.2,y));d=mix(d,vec3(.13,.2,.52),smoothstep(.12,.75,y));return mix(n*(1.-.55*uGloom),d,uDay);}`;
 const sky=new THREE.Mesh(new THREE.SphereGeometry(900,48,32),new THREE.ShaderMaterial({uniforms:U,side:THREE.BackSide,depthWrite:false,vertexShader:`varying vec3 d;void main(){d=position;vec4 p=projectionMatrix*mat4(mat3(viewMatrix))*vec4(position,1.);gl_Position=p.xyww;}`,fragmentShader:NOISE+COL+`varying vec3 d;void main(){vec3 n=normalize(d);vec3 c=skyc(n.y);vec2 q=vec2(atan(n.x,n.z)*3.,n.y*6.);
  float neb=fbm(n.xz*3.2+n.y*2.+3.);c+=(1.-uDay)*(1.-uGloom*.7)*vec3(.25,.1,.36)*pow(neb,2.5)*smoothstep(.0,.35,n.y)*1.2;
  float au=exp(-pow((n.y-.3-.1*sin(atan(n.x,n.z)*4.+uT*.12)-.05*sin(atan(n.x,n.z)*9.-uT*.2))*9.,2.));c+=(1.-uDay)*(1.-uGloom)*au*vec3(.05,.3,.27)*(.4+.6*fbm(n.xz*11.+uT*.12));
  for(int k=0;k<2;k++){vec2 g=vec2(atan(n.x,n.z)*(40.+30.*float(k)),asin(n.y)*(40.+30.*float(k)));vec2 id=floor(g);float h=h21(id+float(k)*7.);vec2 o=fract(g)-.5-(vec2(h21(id+3.),h21(id+5.))-.5)*.7;if(h>.8)c+=(1.-uDay)*(1.-.6*uGloom)*smoothstep(.0,.15,n.y)*exp(-dot(o,o)*190.)*(.6+.4*sin(uT*2.+h*90.))*vec3(.8,.9,1.)*(h-.75)*8.;}
  float m=dot(n,uMoon);vec3 mc=mix(vec3(.85,.9,1.),vec3(1.,.75,.45),uDay);c+=mc*(smoothstep(.9958,.9964,m)*(1.1+.3*vn(n.xy*60.))+pow(max(m,0.),300.)*.35+pow(max(m,0.),14.)*(.07+.35*uDay));gl_FragColor=vec4(c,1.);}`}));sky.frustumCulled=false;sky.renderOrder=-10;scene.add(sky);
 const sea=new THREE.Mesh(new THREE.PlaneGeometry(1400,1400,280,280).rotateX(-Math.PI/2),new THREE.ShaderMaterial({uniforms:U,vertexShader:NOISE+`uniform float uT;varying vec3 w;varying float h;float H(vec2 p){float a=1.-abs(vn(p*.022+uT*.012)*2.-1.),b=1.-abs(vn(p*.055-uT*.016+9.)*2.-1.);return a*13.+b*6.;}varying vec3 nn;void main(){w=(modelMatrix*vec4(position,1.)).xyz;h=H(w.xz);float e=3.;nn=normalize(vec3(h-H(w.xz+vec2(e,0)),e,h-H(w.xz+vec2(0,e))));w.y+=h;gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);}`,fragmentShader:NOISE+COL+`varying vec3 w;varying float h;varying vec3 nn;void main(){vec3 n=normalize(nn);float l=max(dot(n,normalize(uMoon+vec3(0,.25,0))),0.);float d=length(w-cameraPosition);float f=fbm(w.xz*.09+uT*.02);
  vec3 nt=mix(vec3(.035,.035,.13),vec3(.26,.27,.6),l*.75+h/40.+f*.2-.1)*(1.-.5*uGloom),dy=mix(vec3(.5,.3,.5),vec3(.95,.55,.42),l*.7+h/30.+f*.15);vec3 c=mix(nt,dy,uDay);vec3 vd=normalize(w-cameraPosition);c=mix(c,skyc(0.),1.-exp(-d*d*.0000085));gl_FragColor=vec4(c,1.);}`}));sea.position.y=-52;sea.frustumCulled=false;scene.add(sea);
 return{U,sky,sea}}
