// node render.js still <t> <out.png> | node render.js seg <from> <to> <out.mp4>   (frame numbers)
const {createCanvas,GlobalFonts}=require('@napi-rs/canvas');const fs=require('fs'),{spawn}=require('child_process'),{once}=require('events');
process.chdir(__dirname);
GlobalFonts.registerFromPath('assets/Baloo2.ttf','Baloo');GlobalFonts.registerFromPath('assets/PatrickHand-Regular.ttf','Hand');
const V=process.env.VERTICAL==='1',v=(h,x)=>V?x:h; // VERTICAL=1: 1080x1920; the view shows x 420..1500, y -300..1620 of the same scene space
const EP=process.env.EP||'.',TL=JSON.parse(fs.readFileSync(EP+'/timeline.json')) /* EP=tap2: episode folder */,W=1920,H=1080,FPS=30,VX=v(0,420),VY=v(0,-300),VW=v(W,1080),VH=v(H,1920),Y0=v(0,-500),YH=v(H,2300);
const cv=createCanvas(VW,VH);let c=cv.getContext('2d');
const INK='#22223b',P2=Math.PI*2;let now=0;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lerp=(a,b,t)=>a+(b-a)*t;
const ease=t=>1-Math.pow(1-cl(t),3),io=t=>{t=cl(t);return t*t*(3-2*t)};
const pop=t=>{t=cl(t);return t<=0?0:1+2.2*Math.pow(t-1,3)+1.2*Math.pow(t-1,2)};
const rnd=n=>{const x=Math.sin(n*127.1+311.7)*43758.5453;return x-Math.floor(x)};
const boil=(n,a=2.2)=>(rnd(n+Math.floor(now*8)*17.3)-.5)*2*a;   // hand-drawn line wobble, 8 redraws/s
function at(x,y,s,r,f){c.save();c.translate(x,y);if(r)c.rotate(r);if(Array.isArray(s))c.scale(s[0],s[1]);else c.scale(s,s);if(s!==0)f();c.restore()}
function fs_(fill,lw=9,stroke=INK){c.lineJoin=c.lineCap='round';if(fill){c.fillStyle=fill;c.fill()}if(lw){c.lineWidth=lw;c.strokeStyle=stroke;c.stroke()}}
function blob(x,y,rx,ry,fill,lw=9,seed=1,a=2.2){const n=14,p=[];for(let i=0;i<n;i++){const g=i/n*P2;p.push([x+Math.cos(g)*(rx+boil(seed+i,a)),y+Math.sin(g)*(ry+boil(seed+i+50,a))])}
 c.beginPath();for(let i=0;i<=n;i++){const q=p[i%n],r=p[(i+1)%n],m=[(q[0]+r[0])/2,(q[1]+r[1])/2];i?c.quadraticCurveTo(q[0],q[1],m[0],m[1]):c.moveTo(m[0],m[1])}c.closePath();fs_(fill,lw)}
function box(x,y,w,h,r,fill,lw=9,seed=3){c.beginPath();c.roundRect(x+boil(seed,1.5),y+boil(seed+1,1.5),w+boil(seed+2,1.5),h+boil(seed+3,1.5),r);fs_(fill,lw)}
function line(pts,col=INK,lw=9){c.beginPath();pts.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));fs_(null,lw,col)}
function limb(a,m,b,col,w=26){for(const[k,l]of[[INK,w+16],[col,w]]){c.beginPath();c.moveTo(...a);c.quadraticCurveTo(...m,...b);fs_(null,l,k)}}
function txt(s,x,y,size,col='#fff',o={}){c.font=`${o.hand?'':'800 '}${size}px ${o.hand?'Hand':'Baloo'}`;c.textAlign=o.align||'center';c.textBaseline='middle';c.lineJoin='round';
 if(o.st!==0){c.lineWidth=o.st||size*.2;c.strokeStyle=o.sc||INK;c.strokeText(s,x,y)}c.fillStyle=col;c.fillText(s,x,y)}
const ptxt=(s,x,y,size,t,col,o={})=>{const k=pop(t/.35);if(k>0)at(x,y,k,o.rot||0,()=>txt(s,0,0,size,col,o))};
function bubble(s,x,y,w,h,tx,ty,t,o={}){const k=pop(t/.3);if(k<=0)return;at(x,y,k,0,()=>{c.beginPath();c.moveTo(-32,h/2-14);c.lineTo(tx,ty);c.lineTo(32,h/2-14);fs_(o.bg||'#fff');box(-w/2,-h/2,w,h,45,o.bg||'#fff');
 c.beginPath();c.moveTo(-26,h/2-14);c.lineTo(26,h/2-14);fs_(null,14,o.bg||'#fff');txt(s,0,6,o.size||64,o.col||INK,{st:0,hand:1})})}
const bg=col=>{c.fillStyle=col;c.fillRect(-300,-900,W+600,H+1900)};
function rays(cx,cy,a,b,rot,n=16){bg(a);c.fillStyle=b;for(let i=0;i<n;i++){const g=rot+i/n*P2;c.beginPath();c.moveTo(cx,cy);c.arc(cx,cy,2200,g,g+P2/n/2);c.fill()}}
function shadow(x,y,rx){c.fillStyle='rgba(20,20,50,.18)';c.beginPath();c.ellipse(x,y,rx,rx*.16,0,0,P2);c.fill()}
const SKIN='#ffe3c4';
// ---- face, centred on 0,0; radius ~150
function face(o={}){const {eyes='open',mouth='smile',bags=0,lx=0,ly=0,hair='ti',skin=SKIN,brow=0,seed=5}=o;
 blob(-148,12,26,32,skin,9,seed+90);blob(148,12,26,32,skin,9,seed+120);blob(0,0,150,142,skin,10,seed);
 c.beginPath();if(hair==='ti'){c.moveTo(-149,-20);c.quadraticCurveTo(-165,-150,-40,-162);c.lineTo(-52,-222+boil(1,4));c.lineTo(8,-172);c.lineTo(38,-232+boil(2,4));c.lineTo(58,-164);c.quadraticCurveTo(165,-140,149,-20);c.quadraticCurveTo(110,-60,95,-88);c.lineTo(48,-56);c.lineTo(20,-92);c.lineTo(-30,-54);c.lineTo(-62,-92);c.quadraticCurveTo(-105,-70,-149,-20);fs_('#3a2e4f',10)}
 else{c.moveTo(-150,-14);c.quadraticCurveTo(-170,-175,10,-170);c.quadraticCurveTo(180,-165,150,-14);c.quadraticCurveTo(130,-80,60,-86);c.quadraticCurveTo(-60,-70,-90,-100);c.quadraticCurveTo(-130,-70,-150,-14);fs_(o.hairCol||'#e8a33d',10)}
 const blink=o.noblink?0:(now%3.1<.12);
 for(const s of[-1,1]){const x=s*56+lx*.5,y=4+ly*.5;
  if(bags>0){c.globalAlpha=bags;c.beginPath();c.ellipse(x,y+26,34,20,0,0,Math.PI);c.fillStyle='#b48ab8';c.fill();c.globalAlpha=1}
  let e=blink&&(eyes==='open'||eyes==='wide')?'closed':eyes;
  if(e==='closed'){c.beginPath();c.arc(x,y-6,28,.25,Math.PI-.25);fs_(null,9)}
  else if(e==='dizzy'){c.beginPath();for(let i=0;i<40;i++){const g=i*.38+now*5*s,r=i*.85;c[i?'lineTo':'moveTo'](x+Math.cos(g)*r,y+Math.sin(g)*r)}fs_(null,6)}
  else{const R=e==='wide'?42:33;c.beginPath();c.ellipse(x,y,R*.9,R,0,0,P2);fs_('#fff',8);c.beginPath();c.arc(x+lx*.4,y+ly*.4,e==='wide'?10:15,0,P2);fs_(INK,0);
   if(e==='half'){c.beginPath();c.ellipse(x,y,R*.9,R,0,Math.PI,P2);c.closePath();fs_(skin,8)}}
  if(brow){line([[x-32,y-52-(s*brow*14)],[x+32,y-52+(s*brow*14)]].map(p=>[p[0],p[1]]),INK,10)}}
 c.beginPath();if(mouth==='smile'){c.arc(lx*.4,48,42,.35,Math.PI-.35);fs_(null,9)}
 else if(mouth==='grin'){c.moveTo(-52,58);c.quadraticCurveTo(0,66,52,58);c.quadraticCurveTo(44,118,0,118);c.quadraticCurveTo(-44,118,-52,58);fs_('#8a2846',9);c.beginPath();c.ellipse(0,106,24,10,0,0,P2);fs_('#ff7d8e',0)}
 else if(mouth==='flat'){c.moveTo(-32,76);c.lineTo(32,74);fs_(null,9)}
 else if(mouth==='frown'){c.arc(0,110,42,Math.PI+.4,-.4);fs_(null,9)}
 else if(mouth==='o'){c.ellipse(0,80,20,26,0,0,P2);fs_('#8a2846',9)}
 else if(mouth==='wave'){for(let i=0;i<=20;i++)c[i?'lineTo':'moveTo'](-50+i*5,78+Math.sin(i*.9+now*6)*9);fs_(null,9)}
 else if(mouth==='sleep'){c.ellipse(0,80,13+4*Math.sin(now*2.4),15+4*Math.sin(now*2.4),0,0,P2);fs_('#8a2846',8)}}
// ---- full body. origin = neck base; hands given relative to it
function man(x,y,s,o={}){const {lh=[-150,190],rh=[150,190],shirt='#2ec4b6',pants='#33658a',tilt=0,sit=0,skin=SKIN}=o;at(x,y,s,o.rot||0,()=>{
 if(!sit){limb([-42,215],[-48,300],[-52,378],pants,38);limb([42,215],[48,300],[52,378],pants,38);blob(-66,392,42,20,'#fff',9,30);blob(66,392,42,20,'#fff',9,31)}
 c.beginPath();c.moveTo(-70,0);c.quadraticCurveTo(-104,130,-88,238);c.quadraticCurveTo(0,258,88,238);c.quadraticCurveTo(104,130,70,0);c.closePath();fs_(shirt,10);
 at(0,-118+(o.bob||0),1,tilt,()=>face(o));
 const arm=(sx,h,d)=>{limb([sx,42],[sx+d*70,(42+h[1])/2+40],h,shirt,34);blob(h[0],h[1],27,27,skin,9,40+d)};
 arm(-74,lh,-1);arm(74,rh,1);if(o.headTop)at(0,-118+(o.bob||0),1,tilt,()=>face(o));if(o.front)o.front()})}
function mini(x,y,s,o={}){at(x,y,s,o.rot||0,()=>{blob(0,0,52,46,o.col||'#9b5de5',8,o.seed||1,3);for(const d of[-1,1]){c.beginPath();c.arc(d*17,-6,7,0,P2);fs_(INK,0);line([[d*28,-22],[d*9,-15]],INK,6)}
 c.beginPath();if(o.shout)c.ellipse(0,18,13,8+7*Math.abs(Math.sin(now*11+(o.seed||0))),0,0,P2),fs_('#4a1259',5);else{c.moveTo(-11,18);c.lineTo(11,18);fs_(null,6)}})}
function brainShape(s,fill='#ff9eb5'){at(0,0,s,0,()=>{const l=[[-150,-20,95],[-90,-95,90],[0,-125,90],[95,-95,90],[155,-15,92],[95,60,85],[0,75,95],[-95,62,85]];
 for(const p of l)blob(p[0],p[1],p[2]+9,p[2]+9,INK,0,p[2]+p[0]);for(const p of l)blob(p[0],p[1],p[2],p[2],fill,0,p[2]+p[0]);c.fillStyle=fill;c.fillRect(-130,-100,260,170)})}
function folds(col='#e0708d'){for(const p of[[-150,-60,40],[-60,-130,44],[60,-125,42],[150,-60,40]]){c.beginPath();c.arc(p[0],p[1],p[2],.3,2.6);fs_(null,9,col)}line([[0,-205],[boil(3)+4,-150]],col,9)}
function zzz(x,y,s=1,col='#fff'){for(let i=0;i<3;i++){const p=(now*.45+i/3)%1;c.globalAlpha=Math.sin(p*Math.PI);txt('Z',x+p*150*s+Math.sin(p*7)*14,y-p*210*s,(50+p*60)*s,col);c.globalAlpha=1}}
function hud(s,t,col){const k=ease(t/.4);at(lerp(-400,v(250,640),k),v(130,-190),1,-.03,()=>{box(-185,-70,370,140,34,col);txt(s,0,8,84,'#fff')})}
function clock(x,y,s,h,m){at(x,y,s,0,()=>{blob(0,0,95,95,'#fff',11,70);for(let i=0;i<12;i++){const g=i/12*P2;line([[Math.cos(g)*74,Math.sin(g)*74],[Math.cos(g)*80,Math.sin(g)*80]],INK,6)}
 let g=h/12*P2-P2/4;line([[0,0],[Math.cos(g)*42,Math.sin(g)*42]],INK,11);g=m/60*P2-P2/4;line([[0,0],[Math.cos(g)*64,Math.sin(g)*64]],INK,7)})}
function phone(x,y,s,r=0){at(x,y,s,r,()=>{box(-62,-105,124,210,22,'#2b2d42',9);blob(0,-60,11,11,'#8d99ae',0)})}
// ---- bedroom used by the opening and the ending
const NX=v(0,-110),room=f=>V?at(960,700,.84,0,()=>at(-960,-700,1,0,f)):f();
function bedroom(o){bg(o.light?'#4a5fa5':'#252a5a');c.fillStyle=o.light?'#3b4c8a':'#1b1f47';c.fillRect(-300,860,W+600,1700);
 at(v(0,170),v(0,-480),1,0,()=>{box(210,150,380,400,20,'#0d1137',12);for(let i=0;i<14;i++){c.globalAlpha=.4+.6*Math.abs(Math.sin(now*1.5+i));c.beginPath();c.arc(240+rnd(i)*320,180+rnd(i+40)*340,4+rnd(i+9)*3,0,P2);fs_('#fff',0);c.globalAlpha=1}
 blob(480,265,58,58,'#ffe66d',0,8,1);c.beginPath();c.arc(455,250,50,0,P2);fs_('#0d1137',0);line([[400,155],[400,545]],INK,12);line([[215,350],[585,350]],INK,12)});
 clock(v(1440,1400),v(270,-180),1.15,3,o.min||0);
 at(NX,0,1,0,()=>{box(1420,690,300,300,18,'#7a4a34',10);line([[1425,790],[1715,790]]);blob(1570,850,14,14,'#ffe66d',7);
 line([[1610,690],[1610,590]],INK,20);if(o.light){const g=c.createRadialGradient(1610,540,30,1610,540,620);g.addColorStop(0,'rgba(255,225,120,.55)');g.addColorStop(1,'rgba(255,225,120,0)');c.fillStyle=g;c.fillRect(900,-100,1400,1300)}
 c.beginPath();c.moveTo(1560,470);c.lineTo(1660,470);c.lineTo(1705,595);c.lineTo(1515,595);c.closePath();fs_(o.light?'#ffe66d':'#8f8a5c',10);
 if(o.phoneDown)at(1510,682,1,0,()=>{box(-60,-16,120,18,8,'#2b2d42',7)})});
 box(560,430,800,v(520,1600),60,'#a4623f',12);blob(960,600,310,140,'#f4f4fb',10,60)}
function blanket(col='#5e7ce2'){c.beginPath();c.moveTo(500,830);c.quadraticCurveTo(720,770+boil(4),960,790);c.quadraticCurveTo(1200,770+boil(5),1420,830);c.lineTo(1450,v(1120,2000));c.lineTo(470,v(1120,2000));c.closePath();fs_(col,12);
 for(const p of[[640,900],[830,960],[1010,890],[1200,970],[1330,890],[700,1030],[1050,1040]])blob(p[0],p[1],20,20,'#ffe66d',0,p[0],1.5)}
function dark(a){c.fillStyle=`rgba(8,10,40,${a})`;c.fillRect(-300,-900,W+600,H+1900)}
function bowl(x,y,s){at(x,y,s,0,()=>{blob(0,0,190,40,'#f6c667',10,80);for(let i=0;i<5;i++){c.beginPath();c.arc(-90+i*45,2,24,Math.PI,0);fs_(null,7,'#fff8e1')}for(let i=0;i<7;i++){c.fillStyle='#52b788';c.fillRect(-130+i*40,-12+rnd(i)*22,18,8)}
 c.beginPath();c.moveTo(-192,4);c.quadraticCurveTo(-160,150,-70,160);c.lineTo(70,160);c.quadraticCurveTo(160,150,192,4);c.quadraticCurveTo(0,82,-192,4);fs_('#fff',10);line([[-140,84],[-60,112],[60,112],[140,84]],'#3a86ff',10)})}
// ---- scenes: t = local seconds, k = local [start,dur] per narration line
const SC={
phone(t,T,k){room(()=>{const u=t-k[1][0];at(960,540,1+t*.012,0,()=>at(-960,-540,1,0,()=>{bedroom({min:Math.floor(t*2)});dark(.25);
 at(960,650,1.05,Math.sin(t)*.02,()=>face({eyes:'half',mouth:'flat',bags:1,ly:26,lx:Math.sin(t*2)*5}));
 const g=c.createRadialGradient(960,810,20,960,760,430);g.addColorStop(0,'rgba(150,220,255,.75)');g.addColorStop(1,'rgba(150,220,255,0)');c.fillStyle=g;c.fillRect(400,300,1120,900);
 blanket();limb([800,900],[790,880],[882,860],'#2ec4b6',36);limb([1120,900],[1130,880],[1038,860],'#2ec4b6',36);phone(960,850+Math.sin(t*3)*4,1.05);blob(890,858,27,27,SKIN,9,3);blob(1030,858-(t*2%1<.2?16:0),27,27,SKIN,9,4)}));
 ptxt('3:00 SÁNG',v(1745,1400),v(275,-35),58,t-.7,'#ffe66d');
 bubble('1 video nữa thôi…',v(1290,1260),560,480,140,-190,130,u-.3,{size:62});
 if(u>.1){const n=47+Math.floor(cl(u/.5,0,4));ptxt('Video thứ '+n,v(400,620),v(680,260),76,u-.1,'#ff8fa3',{rot:-.05})}})},
title(t,T,k){rays(960,620,'#ffca3a','#ffd866',t*.12);const s=k[0][0];
 at(960,v(1010,1400)+Math.sin(t*2)*8,v(1.75,2.4)*pop((t-.1)/.4),Math.sin(t*3)*.03,()=>face({eyes:'wide',mouth:'o',bags:.8}));
 ptxt('ĐIỀU GÌ XẢY RA',960,v(170,-60),v(140,125),t-s-.3,'#fff');ptxt('NẾU BẠN',960,v(330,95),v(140,125),t-s-.85,'#fff');if(V){ptxt('KHÔNG NGỦ',960,300,172,t-s-1.4,'#ff595e',{rot:-.03});ptxt('NỮA?',960,500,190,t-s-1.7,'#ff595e',{rot:-.03})}else ptxt('KHÔNG NGỦ NỮA?',960,520,190,t-s-1.4,'#ff595e',{rot:-.03})},
meet(t,T,k){bg('#b8e6c1');c.fillStyle='#8fd19e';c.fillRect(-300,850,W+600,1700);const u=t-k[1][0],d=k[1][1],h=ease((u-d*.1)/.3),j=pop(t/.45);
 const x=lerp(960,v(560,690),io(u/.5));shadow(x,1030,170);
 man(x,665,[1.0*(2-j||1),j],{mouth:u>0?'grin':'smile',brow:u>0?-.7:0,rh:[lerp(200,150,h),lerp(-60+Math.sin(t*12)*28*(u<0),-300,h)],bob:Math.sin(t*4)*4,front:()=>{if(h>0)at(150,-330,h,Math.sin(t*5)*.05,()=>{line([[0,30],[0,-70]],INK,16);box(-250,-230,500,170,20,'#fff');txt('KHÔNG NGỦ!',0,-138,82,'#ff595e',{st:0})})}});
 if(u<0){ptxt('TÍ',1330,430,200,t-k[0][0]-.3,'#ffca3a');if(t>k[0][0]+.5){c.beginPath();c.moveTo(1240,460);c.quadraticCurveTo(1180,540,1130,540);fs_(null,12);line([[1165,512],[1128,540],[1166,565]],INK,12)}}
 const b=pop((u-d*.35)/.35);if(b>0)at(v(1370,1270),v(690,850),b*v(1,.68),0,()=>{box(-300,-190,60,380,16,'#a4623f');box(-270,0,560,120,20,'#fff');box(-120,-30,420,130,40,'#5e7ce2');blob(-185,-20,75,38,'#fff',9,9);box(260,-60,50,250,16,'#a4623f');
  const x1=ease((u-d*.75)/.12),x2=ease((u-d*.82)/.12);if(x1>0)line([[-280,-230],[lerp(-280,300,x1),lerp(-230,230,x1)]],'#ff595e',38);if(x2>0)line([[300,-230],[lerp(300,-280,x2),lerp(-230,230,x2)]],'#ff595e',38)})},
day1(t,T,k){const u=t-k[1][0],dr=io(u/.6);if(u<0){rays(960,600,'#ff9f1c','#ffb347',t*.4)}else{bg('#c9a7eb');for(let i=v(0,-5);i<v(9,14);i++){c.beginPath();for(let x=-50;x<=W+50;x+=40)c[x>-50?'lineTo':'moveTo'](x,80+i*130+Math.sin(x*.006+t*2.4+i)*45);fs_(null,34,'#bb92e3')}}
 const jy=u<0?-Math.abs(Math.sin(t*6))*90:0;shadow(960,1000,190+jy*.5);
 man(960+dr*Math.sin(t*2)*70,625+jy,1,u<0?{eyes:'wide',mouth:'grin',noblink:1,lh:[-210,-110+Math.sin(t*20)*20],rh:[210,-110-Math.sin(t*20)*20]}:{eyes:'dizzy',mouth:'wave',rot:Math.sin(t*2)*.16,tilt:Math.sin(t*2+1)*.2,lh:[-190,60+Math.sin(t*3)*50],rh:[190,100+Math.cos(t*3)*50],bags:.5});
 if(u<0){for(let i=0;i<8;i++){const g=i/8*P2+.2,r=360+20*Math.sin(t*14+i);line([[960+Math.cos(g)*r*1.2,500+Math.sin(g)*r],[960+Math.cos(g)*(r+70)*1.2,500+Math.sin(g)*(r+70)]],'#fff',14)}ptxt('KHỎE RE!',v(1510,960),v(300,20),130,t-k[0][0]-k[0][1]*.45,'#fff',{rot:.08})}
 else{ptxt('≈ SAY RƯỢU',v(1480,960),v(250,-30),130,u-k[1][1]*.65,'#ffca3a',{rot:.05});ptxt('(cồn trong máu cỡ 0,10%)',v(1560,960),v(370,90),62,u-k[1][1]*.65-.3,'#fff',{hand:1,st:14})
  const m=pop((u-.3)/.4);if(m>0)at(v(400,600),v(640,280),m*v(1,.8),Math.sin(t*2.5)*.12,()=>{c.beginPath();c.arc(130,30,75,-1.4,1.4);fs_(null,44);c.beginPath();c.arc(130,30,75,-1.4,1.4);fs_(null,26,'#e8f6ff');box(-120,-120,250,300,24,'#ffc43d');c.fillStyle='#ffe08a';c.fillRect(-80,-60,26,200);c.fillRect(-15,-60,26,200);for(let i=0;i<5;i++)blob(-100+i*52,-125,48,42,'#fff',9,i*9+200)})}
 hud('24 GIỜ',t,'#f3722c')},
adeno(t,T,k){bg('#31326f');for(let i=0;i<30;i++){c.beginPath();c.arc(rnd(i)*W,Y0+rnd(i+60)*YH,8+rnd(i+7)*14,0,P2);fs_('#3c3d85',0)}const u=t-k[1][0],sh=u>k[1][1]*.65;
 at(960+(sh?boil(7,5):0),620,1,0,()=>{blob(-420,60,60,80,SKIN,11,300);blob(420,60,60,80,SKIN,11,330);blob(0,0,425,400,SKIN,12,360,3);
  at(0,-90,1.55,0,()=>{brainShape(1,'#ffc2d1');folds('#f29ab0')});
  for(const s of[-1,1]){c.beginPath();c.ellipse(s*90,275,38,sh?42:34,0,0,P2);fs_('#fff',9);c.beginPath();c.arc(s*90,275-(sh?18:8),13,0,P2);fs_(INK,0)}c.beginPath();c.arc(0,390,34,Math.PI+.4,-.4);fs_(null,10);
  const n=22;for(let i=0;i<n;i++){const t0=.3+i/n*(k[1][0]+k[1][1]*.6-.3),q=(t-t0)/.45;if(q<=0)continue;let row=0,a=i;for(const w of[6,6,5,3,2]){if(a<w){const tx=(a-(w-1)/2)*94+(rnd(i)*16-8),ty=78-row*78;const e=cl(q);mini(tx,lerp(-900,ty,e*e)+(sh?Math.abs(Math.sin(t*9+i))*-14:0),1,{seed:i*11,shout:sh,col:['#9b5de5','#8338ec','#b07bf0'][i%3],rot:rnd(i+3)*.4-.2});break}a-=w;row++}}});
 ptxt('ADENOSINE',960,v(110,-110),150,t-k[0][0]-k[0][1]*.6,'#c8a2ff');
 if(sh){const vv=u-k[1][1]*.65;ptxt('ĐI NGỦ ĐI!',v(300,690),v(360,95),v(120,96),vv,'#ffca3a',{rot:-.15});ptxt('ĐI NGỦ!!',v(1640,1240),v(350,80),v(130,96),vv-.15,'#ff595e',{rot:.12});ptxt('NGỦ!',v(1660,1330),v(720,215),v(110,90),vv-.3,'#ffca3a',{rot:-.1})}},
coffee(t,T,k){const u=t-k[1][0],q=ease((u-k[1][1]*.3)/.25);bg('#f7d9b9');c.fillStyle='#e9bd92';c.fillRect(-300,880,W+600,1700);
 // coffee cup behind Tí, its hands slide over his ears
 const cy=lerp(270,300,q);for(let i=0;i<3;i++){c.beginPath();for(let y=0;y<130;y+=10)c[y?'lineTo':'moveTo'](860+i*90+Math.sin(y*.05+t*4+i)*16,cy-120-y);fs_(null,12,'#fff')}
 at(960,cy+20,pop(t/.4),0,()=>{c.beginPath();c.moveTo(-190,-110);c.lineTo(190,-110);c.lineTo(150,230);c.lineTo(-150,230);c.closePath();fs_('#fff',11);box(-172,10,344,120,10,'#a4623f',9);box(-210,-150,420,60,24,'#6f4e37');for(const s of[-1,1]){c.beginPath();c.arc(s*60,-40,14,0,P2);fs_(INK,0)}c.beginPath();c.arc(0,-22,24,.2,Math.PI-.2);fs_(null,8)});
 shadow(960,1035,180);man(960,690,.95,{eyes:q>.5?'open':'half',mouth:q>.5?'grin':'frown',bags:.8,bob:Math.sin(t*5)*3});
 for(const s of[-1,1]){const hx=960+s*lerp(400,160,q),hy=lerp(330,590,q);limb([960+s*175,cy+20],[960+s*400,cy+90],[hx,hy],'#fff',26);blob(hx,hy,50,56,'#fff',10,s+20)}
 for(let i=0;i<8;i++){const s=i%2?1:-1,r=i>>1;mini(960+s*(v(620,340)+(r%2)*v(150,120)-(r>1?v(70,-60)*(V?r%2?-1:1:1):0)),930-(r>1?95:0),1.25,{seed:i*7,shout:1,col:i%3?'#9b5de5':'#8338ec'})}
 c.globalAlpha=lerp(1,.35,q);const z=lerp(1,.55,q);at(v(330,690),v(600,-120),z*v(1,.8),-.1+boil(3,.02),()=>txt('ĐI NGỦ ĐI!',0,0,112,'#9b5de5',{sc:'#fff'}));at(v(1590,1230),v(600,-40),z*v(1,.8),.1+boil(4,.02),()=>txt('ĐI NGỦ ĐI!',0,0,112,'#9b5de5',{sc:'#fff'}));c.globalAlpha=1;
 ptxt('♪ la la la…'.replace('♪ ',''),v(1360,1310),v(440,150),v(90,76),u-k[1][1]*.6,'#fff',{rot:.08})},
micro(t,T,k){bg('#ffd6ba');c.fillStyle='#f2b591';for(let i=0;i<10;i++)c.fillRect(i*220-40,-900,100,2900);const d0=k[0][1],u1=t-k[1][0],u2=t-k[2][0],fall=cl((u2-k[2][1]*.55)/.22),f=fall*fall;
 const cyc=(t*.8)%1,off=t>k[0][0]+d0*.42&&(u2>0||t<k[1][0]?true:cyc<.55);
 man(960,lerp(560,600,f),1.05,{sit:1,headTop:f>.2,eyes:off||f>0?'closed':'half',mouth:off?'sleep':'flat',bags:1,tilt:f*0+(off?Math.sin(t*2)*.08:0),bob:(off?22:0)+f*215,lh:[-215,260],rh:[215,260]});
 if(off&&f<1)zzz(1130,330,1);
 box(-60,850,W+120,1700,20,'#b5651d',12);bowl(960,800-0,1.15);
 if(f>=1){const q=u2-k[2][1]*.77;for(let i=0;i<16;i++){const g=-Math.PI*(.08+.84*i/15),v=560+rnd(i)*420;const x=960+Math.cos(g)*v*q,y=790+Math.sin(g)*v*q+1300*q*q;if(y<1100)blob(x,y,13+rnd(i+5)*12,13,i%3?'#f6c667':'#fff8e1',6,i)}ptxt('ỤP!',v(1420,1250),v(520,330),190,q,'#ff595e',{rot:.1})}
 if(t<k[1][0]&&off){const q=t-k[0][0]-d0*.42;at(v(1500,1180),v(430,-20),pop(q/.3),0,()=>{box(-230,-150,460,300,26,'#2b2d42');txt('NÃO',0,-70,70,'#8ecae6',{st:0});txt('ĐANG TẮT…',0,15,72,'#fff',{st:0});box(-170,75,340,36,18,'#555',0);box(-170,75,340*cl(q/2.2),36,18,'#ff595e',0)})}
 if(u1>0&&u2<0)bubble(off?'Khò…':'Tôi có ngủ đâu?',v(1460,1230),v(360,70),460,150,v(-260,-150),v(130,170),u1-.2,{size:66});
 hud('48 GIỜ',t,'#4361ee')},
car(t,T,k){const u=t-k[0][0],d=k[0][1],a=cl((u-d*.55)/.2),al=a>0;bg('#8ecae6');blob(v(1500,1330),v(190,-90),85,85,'#ffe66d',10,33);const sp=t*900;
 for(let i=0;i<4;i++){const x=((i*700-sp*.12)%2800+2800)%2800-350;blob(x,200+i%2*90,130,46,'#fff',0,i*8);blob(x+50,170+i%2*90,75,52,'#fff',0,i*8+4)}
 c.fillStyle='#74c69d';c.fillRect(-300,560,W+600,1700);for(let i=0;i<5;i++){const x=((i*560-sp*.5)%2800+2800)%2800-300;line([[x,640],[x,520]],INK,34);line([[x,640],[x,520]],'#a4623f',20);blob(x,440,95,110,'#40916c',10,i*9+70)}
 c.fillStyle='#555b6e';c.fillRect(-300,650,W+600,360);for(let i=0;i<9;i++){const x=((i*320-sp)%2880+2880)%2880-400;c.fillStyle='#fff';c.fillRect(x,815,170,20)}
 const y=700+Math.sin(t*2.6)*70*ease(t/1),r=Math.cos(t*2.6)*.07;at(900+(al?boil(2,7):0),y,1.05,r,()=>{shadow(0,195,420);
  c.beginPath();c.moveTo(-230,-20);c.quadraticCurveTo(-190,-270,-60,-275);c.lineTo(110,-275);c.quadraticCurveTo(220,-260,275,-20);c.closePath();fs_('#ff595e',12);
  c.beginPath();c.moveTo(-165,-25);c.quadraticCurveTo(-140,-230,-50,-232);c.lineTo(100,-232);c.quadraticCurveTo(170,-220,212,-25);c.closePath();fs_('#d8f3ff',10);
  c.save();c.clip();at(30,-90,.72,al?0:.28+Math.sin(t*2)*.06,()=>face({eyes:al?'wide':'closed',mouth:al?'o':'sleep',bags:1,noblink:1}));c.restore();
  box(-400,-30,800,180,60,'#ff595e',12);line([[-20,-20],[-20,140]]);line([[20,30],[80,30]],INK,12);blob(380,50,26,34,'#ffe66d',9,2);box(-425,90,60,40,12,'#ddd',8);
  for(const x of[-240,240])at(x,150,1,t*14,()=>{blob(0,0,84,84,'#2b2d42',10,x);blob(0,0,38,38,'#ddd',8,x+3);line([[-30,0],[30,0]],INK,7);line([[0,-30],[0,30]],INK,7)})});
 if(!al)zzz(1010,y-330,.9);else{c.fillStyle=`rgba(255,40,40,${.18+.14*Math.sin(t*18)})`;c.fillRect(-300,-900,W+600,H+1900);at(v(1530,960),v(360,50),pop(a),Math.sin(t*20)*.04,()=>{c.beginPath();c.moveTo(0,-210);c.lineTo(230,180);c.lineTo(-230,180);c.closePath();fs_('#ffca3a',34,'#ffca3a');c.beginPath();c.moveTo(0,-222);c.lineTo(248,192);c.lineTo(-248,192);c.closePath();fs_(null,12);txt('!',0,50,290,INK,{st:0})})}
 hud('48 GIỜ',1,'#4361ee')},
halluc(t,T,k){const u=t-k[1][0],d=k[1][1],col=['#ff99c8','#fcf6bd','#d0f4de','#a9def9','#e4c1f9'];bg('#e4c1f9');for(let i=14;i>0;i--){const r=i*115+(t*90)%115;c.beginPath();for(let j=0;j<=60;j++){const g=j/60*P2;const q=r+Math.sin(g*6+t*2+i*.5)*22;c.lineTo(960+Math.cos(g)*q*1.2,540+Math.sin(g)*q)}c.fillStyle=col[(i-Math.floor(t*90/115)%5+10)%5];c.fill()}
 const x=lerp(960,v(560,680),io(u/.5)),ck=ease((u-d*.2)/.4);shadow(x,1010,180);man(x,640,1,{eyes:u>d*.25?'wide':'half',mouth:u>d*.25?'o':'wave',bags:1,lx:u>0?24:Math.sin(t*3)*24,noblink:1,tilt:Math.sin(t*2)*.05,lh:u>d*.25?[-120,-30]:[-150,190],rh:u>d*.25?[120,-30]:[150,190]});
 if(u<0){const it=v([['pho',400,430],['eye',1500,400],['fish',1450,800],['eye',380,820]],[['pho',610,210],['eye',1350,190],['fish',1300,960],['eye',570,900]]);it.forEach((p,i)=>{const s=pop((t-k[0][0]-.8-i*.35)/.4);if(s>0)at(p[1]+Math.sin(t*2+i)*30,p[2]+Math.cos(t*1.7+i)*30,s,Math.sin(t+i)*.2,()=>{if(p[0]==='eye'){blob(0,0,90,75,'#fff',10,i);c.beginPath();c.arc(Math.sin(t*3)*30,0,32,0,P2);fs_('#2ec4b6',9);c.beginPath();c.arc(Math.sin(t*3)*30,0,12,0,P2);fs_(INK,0)}else if(p[0]==='pho')bowl(0,-40,.7);else{c.beginPath();c.moveTo(80,0);c.lineTo(170,-70);c.lineTo(170,70);c.closePath();fs_('#f3722c',10);blob(0,0,120,70,'#ff9f1c',10,5);c.beginPath();c.arc(-60,-15,13,0,P2);fs_(INK,0)}})})}
 if(ck>0)at(lerp(2300,v(1330,1240),ck),v(690,790)-Math.abs(Math.sin(t*7))*(ck<1?50:8),v(1.15,.8),Math.sin(t*4)*.03,()=>{ // chicken
  line([[-40,190],[-40,275]],INK,24);line([[50,190],[50,275]],INK,24);for(const q of[-40,50]){line([[q,190],[q,275]],'#ff9f1c',10);line([[q-38,282],[q+20,282]],'#ff9f1c',14)}
  c.beginPath();c.moveTo(150,40);c.lineTo(270,-70);c.lineTo(255,20);c.lineTo(300,40);c.lineTo(190,130);fs_('#e6e6e6',10);blob(20,70,190,140,'#fff',11,90);
  blob(-95,-110,95,98,'#fff',11,100);c.beginPath();c.moveTo(-150,28);c.lineTo(-125,-30);c.lineTo(-60,-30);c.lineTo(-50,28);c.closePath();fs_('#fff',0);
  c.beginPath();c.moveTo(-180,-118);c.lineTo(-262,-88);c.lineTo(-178,-62);c.closePath();fs_('#ff9f1c',10);blob(-172,-28,20,32,'#ff595e',8,12);
  for(const q of[-135,-75]){c.beginPath();c.arc(q,-125,20,0,P2);fs_('#fff',7);c.beginPath();c.arc(q-6,-122,8,0,P2);fs_(INK,0)}line([[-165,-160],[-120,-142]],INK,10);line([[-50,-160],[-90,-142]],INK,10);
  box(-175,-330,160,150,12,'#2b2d42');c.fillStyle='#ff595e';c.fillRect(-170,-225,150,30);box(-225,-200,260,30,14,'#2b2d42');
  limb([60,60],[-40,140],[-150,110],'#fff',40);at(-215,95,1,-.12,()=>{box(-85,-105,170,210,8,'#fffbe6',8);txt('GIẤY NỢ',0,-65,38,'#ff595e',{st:0});txt('500K',0,0,56,INK,{st:0});line([[-55,55],[55,55]],INK,5);line([[-55,75],[20,75]],INK,5)})});
 bubble('Trả tiền đây!',v(1290,1190),v(190,270),470,150,v(-40,0),140,u-d*.65,{size:78});
 hud('72 GIỜ',t,'#d62839')},
record(t,T,k){const u1=t-k[1][0],u2=t-k[2][0],d=k[0][1];bg('#a8dadc');c.fillStyle='#457b9d';c.fillRect(-300,870,W+600,1700);
 const boy=(x,y,s,o)=>man(x,y,s,{hair:'blond',shirt:'#e63946',pants:'#6d597a',seed:44,...o});
 if(u1<0){const n=Math.floor(cl((t-k[0][0]-d*.5)/(d*.04)+1,0,11));shadow(v(560,960),v(1010,1030),180);boy(v(560,960),v(640,660),1,{bags:n/11,eyes:n>7?'half':'open',mouth:n>7?'frown':'smile',bob:Math.sin(t*3)*4});
  at(v(1290,960),v(500,70),pop((t-.2)/.4)*v(1,.76),0,()=>{box(-330,-280,660,600,26,'#fff',12);box(-330,-280,660,150,26,'#e63946',12);for(const s of[-200,200])line([[s,-310],[s,-250]],INK,24);txt('1964',0,-198,110,'#fff',{st:0});if(n>0){txt(''+n,0,40,300,INK,{st:0});txt('ngày không ngủ',0,235,74,'#e63946',{st:0,hand:1})}else{txt('17 tuổi',0,60,130,INK,{st:0,hand:1})}})}
 else if(u2<0){const dd=k[1][1];[['CÁU GẮT','#ff595e'],['HAY QUÊN','#4361ee'],['ẢO GIÁC','#9b5de5']].forEach(([s,col],i)=>{const q=u1-dd*(.05+.33*i),x=v(340+i*620,[690,1230,960][i]);at(x,v(520,[90,90,715][i]),pop(q/.35)*v(1,.87),0,()=>{box(-270,-330,540,680,40,'#fff',12);c.save();c.beginPath();c.roundRect(-262,-322,524,664,34);c.clip();c.fillStyle=col;c.fillRect(-270,190,540,200);c.restore();txt(s,0,272,94,'#fff',{st:0});
   at(0,-15+(i==0?boil(1,4):0),.98,i==1?.12:0,()=>face({hair:'blond',bags:1,seed:44+i,eyes:['half','open','dizzy'][i],mouth:['frown','flat','wave'][i],brow:i==0?-1.5:0,ly:i==1?-28:0,lx:i==1?22:0}));
   if(i==0)for(const s of[-1,1])for(let j=0;j<3;j++)blob(s*(170+j*16),-140-((t*90+j*40)%110),17,17,'#ddd',6,j);if(i==1)txt('?',185,-215+Math.sin(t*4)*10,130,'#4361ee')})})}
 else{const st=(u2-k[2][1]*.6)/.18,sk=st>0&&st<2?boil(4,9):0;at(960+sk,v(540,470),pop(u2/.4)*v(1,.84),0,()=>{box(-620,-400,1240,800,30,'#1d3557',12);box(-570,-360,1140,720,12,'#fdf6e3',8);line([[0,-360],[0,360]],INK,8);
   txt('SÁCH KỶ LỤC',-285,-285,82,INK,{st:0});at(-285,30,1.25,0,()=>{for(const s of[-1,1]){c.beginPath();c.arc(s*100,-70,48,0,P2);fs_(null,30);c.beginPath();c.arc(s*100,-70,48,0,P2);fs_(null,14,'#ffca3a')}c.beginPath();c.moveTo(-105,-140);c.lineTo(105,-140);c.quadraticCurveTo(95,30,0,50);c.quadraticCurveTo(-95,30,-105,-140);fs_('#ffca3a',11);line([[0,50],[0,100]],INK,30);box(-75,100,150,50,10,'#a4623f')});
   txt('Thức lâu nhất',285,-285,76,INK,{st:0,hand:1});for(let i=0;i<5;i++)line([[80,-190+i*95],[490-(i%2)*120,-190+i*95]],'#c9bfa5',14);
   if(st>0)at(0,20,lerp(2.6,1,ease(st)),-.18,()=>{c.globalAlpha=cl(st*2);box(-560,-120,1120,240,24,'rgba(255,255,255,.92)',18);c.beginPath();c.roundRect(-545,-105,1090,210,18);fs_(null,16,'#e63946');txt('NGỪNG GHI NHẬN',0,12,128,'#e63946',{st:0});c.globalAlpha=1})})}},
clean(t,T,k){const u=t-k[1][0],d=k[1][1];bg('#1d2459');for(let i=0;i<50;i++){c.globalAlpha=.3+.7*Math.abs(Math.sin(t*1.4+i));c.beginPath();c.arc(rnd(i)*W,Y0+rnd(i+80)*YH,3+rnd(i+5)*4,0,P2);fs_('#fff',0)}c.globalAlpha=1;c.fillStyle='#2c3680';c.fillRect(-300,820,W+600,1700);
 const sw=Math.sin(t*5);const prog=cl((t-.6)/(k[1][0]+d*.35));for(let i=0;i<9;i++){const x=v(1210,1130)+(i%5)*v(125,82),y=850-(i>4?80:0),q=cl(prog*9-(i>4?i-5:4+i-0));if(q<1)at(x+q*700,y-q*300,1-q*.6,q*6,()=>mini(0,0,1,{seed:i*9}))}
 at(v(860,800),v(560,600)+Math.abs(sw)*-12,v(1.15,.95),sw*.04,()=>{line([[-70,130],[-80,262]],INK,22);line([[70,130],[80,262]],INK,22);blob(-95,266,38,18,'#fff',9,6);blob(95,266,38,18,'#fff',9,7);brainShape(1);folds();
  for(const s of[-1,1]){c.beginPath();c.ellipse(s*55,-20,24,30,0,0,P2);fs_('#fff',8);c.beginPath();c.arc(s*55+8,-16,11,0,P2);fs_(INK,0)}c.beginPath();c.arc(0,24,34,.2,Math.PI-.2);c.closePath();fs_('#8a2846',8);
  const bx=300+sw*70;line([[180,-120],[bx,215]],INK,30);line([[180,-120],[bx,215]],'#c98b4b',14);c.beginPath();c.moveTo(bx-30,205);c.lineTo(bx+40,205);c.lineTo(bx+85,275);c.lineTo(bx-65,275);c.closePath();fs_('#ffca3a',10);
  limb([175,20],[230,60],[205+sw*14,-20],'#ff9eb5',20);limb([-190,40],[-250,60],[-215,-20+sw*20],'#ff9eb5',20)});
 [['DỌN RÁC','#2ec4b6'],['XẾP KÝ ỨC','#ff9f1c'],['HỒI PHỤC','#ff595e']].forEach(([s,col],i)=>{const q=pop((u-d*(.03+.3*i))/.35);if(q>0)at(v(370+i*590,960),v(150,-140+i*165),q,[-.03,.02,-.02][i],()=>{box(-255,-75,510,150,36,col);c.beginPath();c.arc(-180,0,42,0,P2);fs_('#fff',8);line([[-200,2],[-185,18],[-160,-16]],'#2a9d5b',12);txt(s,45,8,66,'#fff',{st:0})})});
 zzz(v(330,500),v(560,380),1.1)},
end(t,T,k){room(()=>{const u=t-k[0][0],d=k[0][1],ph=io((u-d*.3)/.6),off=u>d*.62,sl=u>d*.8;bedroom({light:!off,phoneDown:ph>=1,min:12});
 at(960,650,1.05,sl?.06:0,()=>face({eyes:sl?'closed':'half',mouth:sl?'sleep':'flat',bags:.8,noblink:1,lx:off?0:ph*24}));blanket();
 if(ph<1){const x=lerp(960,1510+NX,ph),y=850-Math.sin(ph*Math.PI)*260-ph*170;limb([1120,900],[1240+NX,940],[x+60,y+10],'#2ec4b6',36);phone(x,y,1.05-.2*ph,ph*1.5);blob(x+60,y+10,27,27,SKIN,9,4)}
 else if(!off){const r=io((u-d*.45)/.3);limb([1120,900],[1300+NX,900],[lerp(1500,1610,r)+NX,lerp(700,600,r)],'#2ec4b6',36);blob(lerp(1500,1610,r)+NX,lerp(700,600,r),27,27,SKIN,9,4)}
 if(off)dark(.42);if(sl)zzz(1080,470,1.1)})},
sub(t,T,k){room(()=>{const u=t-k[0][0],d=k[0][1],ck=d*.85,done=u>ck,sl=u>ck+1.3;bedroom({phoneDown:1,light:false,min:13});blanket;at(960,650,1.05*(1+.08*Math.exp(-cl(u,0,9)*5)),0,()=>face({eyes:sl?'closed':'wide',mouth:sl?'sleep':done?'grin':'o',bags:.6,noblink:1}));blanket();dark(sl?.42:.2);if(sl)zzz(1080,470,1.1);
 const pr=done&&u<ck+.15?.9:1;at(960,250,pop((u-d*.35)/.35)*pr,0,()=>{box(-330,-90,660,180,50,done?'#8d99ae':'#ff1f3d',12);txt(done?'ĐÃ FOLLOW':'FOLLOW',done?-30:0,10,done?86:104,'#fff',{st:0});if(done)line([[245,5],[265,28],[300,-24]],'#fff',15)});
 const m=io((u-d*.5)/(d*.3));if(u>d*.4&&!sl)at(lerp(1700,1130,m),lerp(900,290,m),1.5*pr,0,()=>{c.beginPath();c.moveTo(0,0);c.lineTo(0,80);c.lineTo(20,62);c.lineTo(34,94);c.lineTo(50,86);c.lineTo(36,56);c.lineTo(62,54);c.closePath();fs_('#fff',7)})})}};
// Later episodes bring their own scenes.js, evaluated here so it can use every drawing helper above.
const X=EP==='.'?{}:eval(fs.readFileSync('lib.js','utf8')+';\n'+fs.readFileSync(EP+'/scenes.js','utf8'));Object.assign(SC,X.SC||{});
function scene(i,t){const s=TL.scenes[i],k=s.lines.map(l=>[l[0]-s.start,l[1]]);c.save();c.beginPath();c.rect(VX,VY,VW,VH);c.clip();SC[s.id](t-s.start,s.end-s.start,k);c.restore()}
// burned-in captions (vertical only): each narration line split into short chunks, timed by length
const NUM=X.NUM||[['một nghìn chín trăm sáu mươi tư','1964'],['hai mươi tư giờ','24 giờ'],['bốn mươi tám giờ','48 giờ'],['bảy mươi hai giờ','72 giờ'],['mười bảy tuổi','17 tuổi'],['mười một ngày','11 ngày'],['ba giờ sáng','3 giờ sáng']];
const CAPS=[];if(V){const L=JSON.parse(fs.readFileSync(EP+'/script.json')),tm=TL.scenes.flatMap(s=>s.lines);L.forEach((l,i)=>{if(l.s==='title')return;
 // number words stay glued together; split on punctuation, halve long phrases, merge tiny ones
 let x=l.t;for(const n of NUM)x=x.replace(n[0],n[0].replace(/ /g,'_'));
 let ps=x.match(/[^,.:!?]+[,.:!?]*/g).map(p=>p.trim()).filter(Boolean).flatMap(p=>{const w=p.split(' ');if(w.length<=8)return[p];const h=Math.ceil(w.length/2);return[w.slice(0,h).join(' '),w.slice(h).join(' ')]});
 const cnt=p=>p.split(' ').length;for(let q=0;q<ps.length-1;)if(!(X.hardStops&&/[.!?]$/.test(ps[q]))&&cnt(ps[q])+cnt(ps[q+1])<=8&&Math.min(cnt(ps[q]),cnt(ps[q+1]))<=3)ps.splice(q,2,ps[q]+' '+ps[q+1]);else q++;
 const tot=ps.join('').length;let a=tm[i][0];ps.forEach((p,q)=>{const b=a+tm[i][1]*p.length/tot;let o=p;for(const n of NUM)o=o.replace(n[0].replace(/ /g,'_'),n[1]);
  CAPS.push([a,q===ps.length-1?b+.25:b,o.replace(/[,.:]$/,'')]);a=b})})}
function caption(t){const p=CAPS.find(p=>t>=p[0]&&t<p[1]);if(!p)return;c.font='800 78px Baloo';let ls=[p[2]];if(c.measureText(p[2]).width>880){const w=p[2].split(' ');let best=1e9;for(let i=1;i<w.length;i++){const a=w.slice(0,i).join(' '),b=w.slice(i).join(' '),m=Math.max(c.measureText(a).width,c.measureText(b).width);if(m<best){best=m;ls=[a,b]}}}
 const fk=Math.min(1,960/Math.max(...ls.map(l=>c.measureText(l).width))); // long captions shrink to stay inside the frame
 at(960,1205,fk*(.9+.1*ease((t-p[0])/.12)),0,()=>ls.forEach((l,i)=>txt(l,0,(i-(ls.length-1)/2)*92,78,'#fff',{st:22})))}
function frame(t){now=t;let i=TL.scenes.findLastIndex(s=>t>=s.start);if(i<0)i=0;const q=(t-TL.scenes[i].start)/.3;c.setTransform(1,0,0,1,-VX,-VY);c.globalAlpha=1;
 if(i&&q<1&&!(X.cuts||['car','sub']).includes(TL.scenes[i].id)){const e=io(q);at(-e*VW,0,1,0,()=>scene(i-1,TL.scenes[i].start-.001+q*.0));at(VW-e*VW,0,1,0,()=>scene(i,t))}else scene(i,t);
 if(V)caption(t);
 const f=cl((TL.total-t)/.6);if(f<1){c.fillStyle=`rgba(0,0,0,${1-f})`;c.fillRect(VX,VY,VW,VH)}}
// TikTok cover: VERTICAL=1 node render.js cover out.png  (everything important sits in the central 3:4 area the profile grid shows)
function cover(){now=1.3;c.setTransform(1,0,0,1,-VX,-VY);rays(960,900,'#5a2ca0','#6d3bbd',.1);
 const g=c.createRadialGradient(960,900,100,960,900,900);g.addColorStop(0,'rgba(255,210,80,.55)');g.addColorStop(1,'rgba(255,210,80,0)');c.fillStyle=g;c.fillRect(300,-400,1400,2200);
 for(const[x,y,k,q]of[[515,600,1.35,-.2],[1405,615,1.35,.2],[492,830,1.2,.15],[1428,850,1.2,-.15],[500,1040,1.3,-.1],[1425,1060,1.3,.1]])mini(x,y,k,{seed:x,shout:1,rot:q,col:'#c77dff'});
 at(960,1550,2.4,0,()=>{c.beginPath();c.moveTo(-70,-130);c.quadraticCurveTo(-150,-100,-175,60);c.lineTo(175,60);c.quadraticCurveTo(150,-100,70,-130);c.closePath();fs_('#2ec4b6',10)});
 at(960,985,2.3,-.04,()=>{face({eyes:'wide',mouth:'wave',bags:1,noblink:1});
  for(const e of[-56,56])for(const[a,l]of[[.3,17],[1.0,13],[2.2,16],[2.9,15],[3.7,14],[5.6,16]]){const x=e+Math.cos(a)*34,y=4+Math.sin(a)*38,X=e+Math.cos(a+.18)*(36-l),Y=4+Math.sin(a+.18)*(38-l);line([[x,y],[(x+X)/2+3,(y+Y)/2-3],[X,Y]],'#ff3b4e',3.2)}});
 for(const d of[-1,1]){for(const[k,l]of[[INK,124],['#2ec4b6',82]]){c.beginPath();c.moveTo(960+d*330,1750);c.quadraticCurveTo(960+d*450,1420,960+d*305,1225);fs_(null,l,k)}blob(960+d*305,1210,68,68,SKIN,18,40+d)}
 at(960,105,1,-.03,()=>txt('KHÔNG NGỦ',0,0,166,'#fff',{st:40}));
 at(960,290,1,-.03,()=>txt('11 NGÀY?',0,0,226,'#ffca3a',{st:50}));
}
(async()=>{const[,,m,a,b,o]=process.argv;if(m==='cover'){(X.cover||cover)();fs.writeFileSync(a,cv.toBuffer('image/png'));return}
 if(m==='caps'){CAPS.forEach(p=>console.log(p[0].toFixed(2),p[2]));return}
 if(m==='still'){frame(+a);fs.writeFileSync(b,cv.toBuffer('image/png'));return}
 if(m==='sheet'){ // contact sheet: node render.js sheet t1,t2,... out.png
  const ts=a.split(',').map(Number),n=+process.env.COLS||v(4,9),w=v(640,270),h=v(360,480),sh=createCanvas(n*w,Math.ceil(ts.length/n)*h),x=sh.getContext('2d');ts.forEach((t,i)=>{frame(t);x.drawImage(cv,i%n*w,Math.floor(i/n)*h,w,h)});fs.writeFileSync(b,sh.toBuffer('image/png'));return}
 const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba','-s',`${VW}x${VH}`,'-r',''+FPS,'-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','19','-pix_fmt','yuv420p',o],{stdio:['pipe','inherit','inherit']});
 for(let n=+a;n<+b;n++){frame(n/FPS);if(!ff.stdin.write(Buffer.from(cv.data())))await once(ff.stdin,'drain')}ff.stdin.end();const[code]=await once(ff,'close');process.exit(code)})();
