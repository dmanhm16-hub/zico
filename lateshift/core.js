// LATE SHIFT HEROES - original 2D slapstick short. Stateless: draw(t) paints any moment.
const W=1920,H=1080,DUR=41,K='#2a1538';let c;
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,k)=>a+(b-a)*k,sg=(t,a,b)=>cl((t-a)/(b-a)),ss=x=>x*x*(3-2*x),eo=x=>1-(1-x)**3,ei=x=>x*x*x;
const S=Math.sin,C=Math.cos,PI=Math.PI,back=x=>{x=cl(x);return 1+2.7*(x-1)**3+1.7*(x-1)**2},spr=(t,f=3,d=5)=>t<=0?0:1-Math.exp(-d*t)*C(f*2*PI*t);
const h=n=>{const x=S(n*127.1+3.7)*43758.5;return x-Math.floor(x)};
function P(f,fill,lw=6){c.beginPath();f();if(fill){c.fillStyle=fill;c.fill()}if(lw){c.lineWidth=lw;c.strokeStyle=K;c.stroke()}}
const E=(x,y,a,b=a,r=0)=>c.ellipse(x,y,Math.abs(a),Math.abs(b),r,0,7),R=(x,y,w,hh,r=0)=>c.roundRect(x,y,w,hh,r),L=(...p)=>{c.moveTo(p[0],p[1]);for(let i=2;i<p.length;i+=2)c.lineTo(p[i],p[i+1])};
const G=(x,y,r,s,f)=>{c.save();c.translate(x,y);c.rotate(r);c.scale(...(Array.isArray(s)?s:[s,s]));f();c.restore()};
function tube(p,w,col,o=6){const d=()=>{c.beginPath();c.moveTo(p[0],p[1]);if(p.length==6)c.quadraticCurveTo(p[2],p[3],p[4],p[5]);else if(p.length==8)c.bezierCurveTo(...p.slice(2));else for(let i=2;i<p.length;i+=2)c.lineTo(p[i],p[i+1]);c.stroke()};c.lineWidth=w+o*2;c.strokeStyle=K;d();c.lineWidth=w;c.strokeStyle=col;d()}
const inside=(f,g)=>{c.save();c.beginPath();f();c.clip();g();c.restore()};


// ---------- layers: every object is drawn off-screen, then cel-shaded, rim-lit and outlined as one silhouette ----------
const cv=(w=W,hh=H)=>{const k=document.createElement('canvas');k.width=w;k.height=hh;return k.getContext('2d')};
const A0=cv(),A1=cv(),A2=cv(),ID=q=>{q.setTransform(1,0,0,1,0,0);q.globalAlpha=1;q.globalCompositeOperation='source-over';q.filter='none'};
const LT={s:-1,shade:'rgba(48,14,104,.42)',rim:'rgba(255,226,160,.95)',under:null};
function lay(f,o={}){const m=c.getTransform(),z=Math.hypot(m.a,m.b),main=c,s=o.s??LT.s;ID(A0);A0.clearRect(0,0,W,H);A0.save();A0.setTransform(m);A0.lineCap=A0.lineJoin='round';c=A0;f();c=main;A0.restore();ID(A0);
 const edge=(dx,dy,col)=>{ID(A1);A1.clearRect(0,0,W,H);A1.drawImage(A0.canvas,0,0);A1.globalCompositeOperation='destination-out';if(Math.abs(dx)>12)A1.filter='blur(2px)';A1.drawImage(A0.canvas,dx,dy);A1.filter='none';A1.globalCompositeOperation='source-in';A1.fillStyle=col;A1.fillRect(0,0,W,H);A0.globalCompositeOperation='source-atop';A0.drawImage(A1.canvas,0,0);A0.globalCompositeOperation='source-over'};
 const q=(o.sh??20)*z;if(q)edge(s*q,-q*.7,o.shade??LT.shade);
 if(o.under??LT.under){const[y0,y1,col]=o.under??LT.under,g=A0.createLinearGradient(0,m.d*y0+m.f,0,m.d*y1+m.f);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,col);A0.globalCompositeOperation='source-atop';A0.fillStyle=g;A0.fillRect(0,0,W,H);A0.globalCompositeOperation='source-over'}
 const r=Math.min(6,(o.rw??4)*z);if(r)edge(-s*r,r*.6,o.rim??LT.rim);
 const ol=Math.min(13,(o.ol??5)*z);if(ol){ID(A2);A2.clearRect(0,0,W,H);for(let i=0;i<14;i++)A2.drawImage(A0.canvas,C(i*PI/7)*ol,S(i*PI/7)*ol);A2.globalCompositeOperation='source-in';A2.fillStyle=o.olc??K;A2.fillRect(0,0,W,H)}
 main.save();main.setTransform(1,0,0,1,0,0);main.globalAlpha=o.a??1;if(ol)main.drawImage(A2.canvas,0,0);main.drawImage(A0.canvas,0,0);main.restore()}
function glow(x,y,r,rgb,a=.5,sy=1){c.save();c.globalCompositeOperation='screen';c.translate(x,y);c.scale(1,sy);const g=c.createRadialGradient(0,0,0,0,0,r);g.addColorStop(0,`rgba(${rgb},${a})`);g.addColorStop(.35,`rgba(${rgb},${a*.42})`);g.addColorStop(1,`rgba(${rgb},0)`);c.fillStyle=g;c.fillRect(-r,-r,r*2,r*2);c.restore()}
const lin=(x0,y0,x1,y1,...st)=>{const g=c.createLinearGradient(x0,y0,x1,y1);st.forEach((q,i)=>g.addColorStop(i/(st.length-1),q));return g};
