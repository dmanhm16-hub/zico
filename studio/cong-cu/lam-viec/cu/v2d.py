exec(open('/home/user/zico/studio/cong-cu/lam-viec/cu/tgsua1.py').read().split("sua('src")[0])
sua('src/thuyen-giay.js',[
("export const thac=(sc,H=3.2,w=2.8,z=-2)=>","export const thac=(sc,H=3.2,w=2.8,z=-2,mu=1)=>"),
("H*(1-d*d*.25-d*.75)+.02-.14*d,.95*Math.sqrt(d)+.10*Math.sin(x*5+1)*d);","H*(1-d*d*.25-d*.75)+.02-.14*d+(d<.001?.03:0),d<.001?-.75:.95*Math.sqrt(d)+.10*Math.sin(x*5+1)*d);"),
("s.scale.setScalar(.55+1.35*k); s.material.opacity=.85*(1-k)*Math.min(1,k*7);","s.scale.setScalar((.55+1.35*k)*(.55+.45*mu)); s.material.opacity=.85*mu*(1-k)*Math.min(1,k*7);"),
("/** cột bọt trắng dựng lên","""/** vương miện nước: vành nước hắt lên quanh chỗ vật rơi, mép trên xé thành tia, dâng nhanh rồi đổ xuống */
export const vuongMien=(sc,seed=0)=>{ const m=new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:THREE.DoubleSide,uniforms:{q:{value:0},s:{value:seed}},vertexShader:'varying vec2 v;varying vec3 N,E;void main(){v=uv;vec4 p=modelViewMatrix*vec4(position,1.);E=-p.xyz;N=normalMatrix*normal;gl_Position=projectionMatrix*p;}',fragmentShader:`uniform float q,s;varying vec2 v;varying vec3 N,E;${GL}void main(){float a=v.x*6.28318,x=cos(a)*2.4+s,y=sin(a)*2.4;float r=.50+.30*n_(vec2(x*1.6,y*1.6))+.34*n_(vec2(x*5.,y*5.)+9.);float h=v.y/r;if(h>1.)discard;float l=n_(vec2(x*7.+4.,y*7.)+vec2(0.,v.y*3.-q*6.));float f=pow(1.-abs(dot(normalize(N),normalize(E))),2.);vec3 c=mix(vec3(.10,.46,.56),vec3(.62,.90,.95),l*.75+.35*f);float w=smoothstep(.62,.95,h+.30*(l-.5))+smoothstep(.22,.0,v.y)*.8;c=mix(c,vec3(.98,1.,1.),clamp(w,0.,1.));float tan_=smoothstep(.55,1.,q);if(l<tan_*1.05)discard;gl_FragColor=vec4(c,(.80+.2*w)*(1.-tan_*.6));}`}); const g=new THREE.CylinderGeometry(1,.62,1,96,20,true); g.translate(0,.5,0); const o=new THREE.Mesh(g,m); o.frustumCulled=false; o.renderOrder=6; o.userData.khongSoi=1; o.visible=false; sc.add(o); return (t,x,y,z,t0,k=1,d=.75)=>{ const q=(t-t0)/d; o.visible=q>0&&q<1; if(!o.visible)return; m.uniforms.q.value=q; o.position.set(x,y-.03,z); const R=(.22+.75*Math.sqrt(q))*k; o.scale.set(R,Math.max(.01,1.55*k*Math.sin(PI*Math.pow(q,.62))),R); }; };
/** cột bọt trắng dựng lên"""),
])
sua('scenes/thuyen-giay.js',[
("const f=D.thac(sc,TH,2.9,-2.05);","const f=D.thac(sc,TH,2.9,-2.05,m.mu??1);"),
("{troi:m.low,suong:m.fog,nang:m.nang,k:.30,bot:.36}","{troi:'#5fb0c4',suong:'#8fcbd8',nang:m.nang,k:.24,bot:.40}"),
("hemiI:(MUA_.hemiI||1.4)*1.05})","hemiI:(MUA_.hemiI||1.4)*1.05,mu:.38})"),
("W=D.vongGon(sc,5),r=muaSong(sc,500)","W=D.vongGon(sc,5),vm=D.vuongMien(sc),vm2=D.vuongMien(sc,5),r=muaSong(sc,500)"),
("[.65,[2.2,2.45,2.5],[.05,3.05,-1.3],{f:44,r:.10}],[1.45,[1.7,1.05,3.7],[.05,.95,-.4],{f:47,r:-.05}],[2.4,[1.2,1.0,4.1],[0,.80,-.2],{f:45,r:.02}]],{tay:.014,","[.74,[2.15,2.50,2.35],[.05,3.22,-1.5],{f:43,r:.09}],[1.0,[2.05,2.05,2.6],[.05,2.62,-1.15],{f:44,r:.08}],[1.25,[1.95,1.45,2.95],[.05,1.68,-.8],{f:45,r:.03}],[1.46,[1.85,1.10,3.2],[.05,.80,-.45],{f:45,r:-.04}],[2.4,[1.55,1.10,3.6],[0,.72,-.35],{f:45,r:.02}]],{bay:1,tay:.012,"),
("b1(t,.05,TH,-1.9,.42,.6);","b1(t,.05,TH,-1.9,.42,.6); vm(t,0,0,z,1.49,1.0,.72); vm2(t,0,0,z,1.60,.62,.62);"),
])
