const W=1080,H=1920,C={ink:'#1a1440',night:'#2a2370',cream:'#fff6e0',yel:'#ffd93b',pink:'#ff5d8f',cyan:'#5fe3e0',red:'#ff3b4e',white:'#fff',mint:'#7be495'};
const cv=document.getElementById('c'),g=cv.getContext('2d');let TL,L,SC={};
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mix=(a,b,k)=>a+(b-a)*k;
const eo=k=>1-Math.pow(1-cl(k),3),back=k=>{k=cl(k);const c=1.9;return 1+(c+1)*Math.pow(k-1,3)+c*Math.pow(k-1,2)};
const P=(t,t0,d=.35)=>cl((t-t0)/d),rnd=i=>{const x=Math.sin(i*127.1+3.7)*43758.5453;return x-Math.floor(x)};
const D='DelaL,DelaJ,IPAGothic',R='MpL,MpJ,IPAGothic';
function init(tl){TL=tl;L=tl.lines;L.forEach(l=>{if(!(l.s in SC))SC[l.s]=l.t0});}
const at=(x,y,s,r,f)=>{g.save();g.translate(x,y);g.rotate(r||0);g.scale(s,s);f();g.restore()};
const pathFS=(fill,st=C.ink,lw=8)=>{if(fill){g.fillStyle=fill;g.fill()}if(lw){g.strokeStyle=st;g.lineWidth=lw;g.lineJoin='round';g.lineCap='round';g.stroke()}};
const rr=(x,y,w,h,r,f,s,lw)=>{g.beginPath();g.roundRect(x,y,w,h,r);pathFS(f,s,lw)};
const ci=(x,y,r,f,s,lw)=>{g.beginPath();g.arc(x,y,r,0,7);pathFS(f,s,lw)};
const el=(x,y,a,b,f,s,lw,rot=0)=>{g.beginPath();g.ellipse(x,y,a,b,rot,0,7);pathFS(f,s,lw)};
const ln=(p,s=C.ink,w=8)=>{g.beginPath();p.forEach((q,i)=>i?g.lineTo(...q):g.moveTo(...q));pathFS(null,s,w)};
function tx(s,x,y,z,o={}){const{f=D,c=C.white,o1=C.ink,w1=z*.2,o2,w2=0,a='center',max}=o;g.font=`${z}px ${f}`;if(max){const m=g.measureText(s).width;if(m>max){z*=max/m;g.font=`${z}px ${f}`}}
 g.textAlign=a;g.textBaseline='middle';g.lineJoin='round';if(o2){g.strokeStyle=o2;g.lineWidth=w1+w2;g.strokeText(s,x,y)}if(w1){g.strokeStyle=o1;g.lineWidth=w1;g.strokeText(s,x,y)}g.fillStyle=c;g.fillText(s,x,y)}
// ---------- nền
const BG={1:['#1d1a5a','#5b3fa6'],2:['#2b1a5e','#c2417c'],3:['#0f3a5c','#2a8c94'],4:['#1d1a5a','#4c5fd0'],5:['#5a2a10','#e08a2c'],6:['#0c0820','#3a1030'],7:['#1a3a6e','#4aa3d8'],8:['#1f1c5e','#6a4fc0'],9:['#1d1a5a','#5b3fa6']};
function bg(t,s){const b=BG[s],G=g.createLinearGradient(0,0,0,H);G.addColorStop(0,b[0]);G.addColorStop(1,b[1]);g.fillStyle=G;g.fillRect(0,0,W,H);
 for(let i=0;i<46;i++){const x=rnd(i)*W,y=rnd(i+99)*1250,a=.35+.45*Math.sin(t*2+i*1.7);g.globalAlpha=cl(a,.05,.8);g.fillStyle='#fff';const r=2+rnd(i+7)*4;g.beginPath();g.moveTo(x,y-r*2);g.quadraticCurveTo(x,y,x+r*2,y);g.quadraticCurveTo(x,y,x,y+r*2);g.quadraticCurveTo(x,y,x-r*2,y);g.quadraticCurveTo(x,y,x,y-r*2);g.fill()}g.globalAlpha=1;
 g.fillStyle='rgba(20,14,60,.55)';g.beginPath();g.moveTo(0,1600);g.quadraticCurveTo(300,1500,620,1590);g.quadraticCurveTo(900,1660,1080,1560);g.lineTo(W,H);g.lineTo(0,H);g.fill()}
function rays(x,y,col,t,n=36,r0=330){g.save();g.fillStyle=col;const k=Math.floor(t*12);for(let i=0;i<n;i++){const a=(i+rnd(i+k)*.7)/n*Math.PI*2,w=.012+rnd(i*3+k)*.022,r=r0+rnd(i*7+k)*120;g.beginPath();g.moveTo(x+Math.cos(a)*r,y+Math.sin(a)*r);g.lineTo(x+Math.cos(a-w)*1600,y+Math.sin(a-w)*1600);g.lineTo(x+Math.cos(a+w)*1600,y+Math.sin(a+w)*1600);g.fill()}g.restore()}
// ---------- nhân vật
const blink=(t,o)=>((t+o)%3.1)<.13;
function sheep(x,y,s,t,m,e){const bob=Math.sin(t*9)*6*Math.min(1,m*3),sh=e=='shock'?Math.sin(t*70)*5:0;at(x+sh,y,s,e=='sleep'?.12+Math.sin(t*1.8)*.02:Math.sin(t*2)*.02,()=>{
 g.translate(0,-Math.abs(bob));
 for(const q of[-60,60]){rr(q-20,-60,40,70,16,'#5a4636')}
 const w=[[-110,-150,62],[-120,-225,60],[-80,-90,62],[0,-75,66],[80,-90,62],[110,-150,62],[120,-225,60],[-70,-300,66],[0,-325,70],[70,-300,66]];
 g.beginPath();w.forEach(q=>{g.moveTo(q[0]+q[2],q[1]);g.arc(...q,0,7)});pathFS(C.cream,C.ink,18);w.forEach(q=>ci(...q,C.cream,null,0));ci(0,-190,130,C.cream,null,0);
 for(const d of[-1,1])at(d*128,-215,1,d*.35+(e=='shock'?-d*.5:0),()=>{el(d*22,0,46,24,'#f3c7a6');el(d*22,2,26,11,'#ff9fb0',null,0)});
 el(0,-200,104,98,'#ffe3c8');
 // mũ ngủ
 g.beginPath();g.moveTo(-96,-268);g.quadraticCurveTo(-60,-420,70,-425);g.quadraticCurveTo(170,-420,178,-330+Math.sin(t*5)*6);g.quadraticCurveTo(130,-370,92,-268);g.closePath();pathFS('#4d7dff');rr(-108,-290,216,40,20,'#fff');ci(178,-318+Math.sin(t*5)*6,24,'#fff');
 const y0=-208;
 if(e=='sleep'||(blink(t,0)&&e!='shock')){for(const d of[-1,1]){g.beginPath();g.arc(d*44,y0-4,20,.3,2.84);pathFS(null,C.ink,8)}}
 else if(e=='shock'){for(const d of[-1,1]){ci(d*46,y0,32,'#fff',C.ink,7);ci(d*46,y0,7,C.ink,null,0)}}
 else if(e=='happy'){for(const d of[-1,1]){g.beginPath();g.arc(d*44,y0+10,22,3.4,6.02);pathFS(null,C.ink,9)}}
 else{for(const d of[-1,1]){el(d*44,y0,17,23,C.ink,null,0);ci(d*44+6,y0-9,7,'#fff',null,0);if(e=='sad'){ln([[d*24,y0-42],[d*62,y0-30]],C.ink,7);el(d*44,y0+34,20,6,'rgba(90,60,160,.4)',null,0);}}}
 for(const d of[-1,1])el(d*72,-168,17,11,'#ff9f9f',null,0);
 if(e=='sad')el(66,-160+((t*60)%30),8,13,C.cyan,C.ink,4);
 if(e=='shock'){g.fillStyle='rgba(60,60,200,.28)';g.beginPath();g.ellipse(0,-245,100,48,0,0,7);g.fill()}
 const o=e=='shock'?.7+m*.4:m;if(o>.12)el(0,-150,16+12*o,5+24*o,'#8c2340',C.ink,6);else{g.beginPath();g.arc(-11,-156,11,.2,2.9);pathFS(null,C.ink,6);g.beginPath();g.arc(11,-156,11,.2,2.9);pathFS(null,C.ink,6)}
 if(e=='happy')for(const d of[-1,1])at(d*118,-140,1,-d*(.9+Math.sin(t*14)*.15),()=>rr(-18,-70,36,80,18,'#5a4636'));
 })}
function owl(x,y,s,t,m,e){const bob=Math.sin(t*8+1)*5*Math.min(1,m*3);at(x,y,s,Math.sin(t*1.7+1)*.02,()=>{g.translate(0,-Math.abs(bob));
 for(const d of[-1,1])for(const k of[-16,0,16])el(d*48+k,2,10,16,'#ffb02e',C.ink,6);
 g.beginPath();g.moveTo(-150,-330);g.quadraticCurveTo(-90,-385,0,-352);g.quadraticCurveTo(90,-385,150,-330);g.quadraticCurveTo(172,-150,120,-50);g.quadraticCurveTo(0,30,-120,-50);g.quadraticCurveTo(-172,-150,-150,-330);pathFS('#a5673f',C.ink,9);
 el(0,-105,94,98,'#fbe3bf',null,0);for(let r=0;r<3;r++)for(let i=-2+r%2*.5;i<=2;i++)if(Math.abs(i*34)<80-r*12){g.beginPath();g.arc(i*34,-130+r*38,13,.3,2.84);pathFS(null,'#c98a55',6)}
 // áo blouse
 for(const d of[-1,1]){g.beginPath();g.moveTo(d*142,-190);g.quadraticCurveTo(d*60,-170,d*34,-165);g.quadraticCurveTo(d*70,-60,d*92,-28);g.quadraticCurveTo(d*150,-70,d*150,-190);pathFS('#fff',C.ink,7)}
 const up=e=='point'?1:0;at(-140,-185,1,.25+up*(1.75+Math.sin(t*6)*.08),()=>el(0,56,32,68,'#8a5230'));at(140,-185,1,-.25,()=>el(0,56,32,68,'#8a5230'));
 for(const d of[-1,1]){ci(d*62,-250,62,'#fff',C.ink,10);if(blink(t,1.4)){ln([[d*62-30,-250],[d*62+30,-250]],C.ink,9)}else{ci(d*58,-248,e=='scary'?15:30,C.ink,null,0);if(e!='scary')ci(d*58+11,-261,10,'#fff',null,0)}}
 ln([[-6,-258],[6,-258]],C.ink,10);
 if(e=='stern'||e=='scary')for(const d of[-1,1])ln([[d*20,-300],[d*108,-334]],C.ink,16);
 const o=m*20;g.beginPath();g.moveTo(-22,-214-0);g.lineTo(22,-214);g.lineTo(0,-180);g.closePath();if(o>2){el(0,-196+o*.5,15,6+o*.7,'#8c2340',C.ink,5);g.beginPath();g.moveTo(-24,-218);g.lineTo(24,-218);g.lineTo(0,-188);g.closePath()}pathFS('#ffb02e',C.ink,7);
 // mũ tốt nghiệp
 g.beginPath();g.moveTo(-150,-376);g.lineTo(0,-430);g.lineTo(150,-376);g.lineTo(0,-326);g.closePath();pathFS('#3c3a8f',C.ink,9);ln([[0,-378],[112,-360],[116,-306]],C.yel,7);ci(116,-300,11,C.yel,C.ink,5);
 if(e=='scary'){g.fillStyle='rgba(20,0,60,.3)';g.beginPath();g.ellipse(0,-300,150,80,0,0,7);g.fill()}
 })}
// ---------- phụ đề
function caption(t){let i=L.findIndex((l,i)=>t>=l.t0-.05&&t<(L[i+1]?L[i+1].t0-.05:1e9));if(i<0)return;const l=L[i];if(t>l.t1+.55)return;const ls=l.cap.split('\n'),k=back(P(t,l.t0-.05,.2)),hi=l.w=='Z'?C.yel:C.cyan;let z=82;
 g.font=`${z}px ${D}`;const mw=Math.max(...ls.map(s=>g.measureText(s.replace(/[{}]/g,'')).width));z*=Math.min(1,960/mw);
 at(540,1160,mix(.7,1,k),0,()=>{ls.forEach((s,j)=>{const y=(j-(ls.length-1)/2)*Math.max(z*1.32,88);g.font=`${z}px ${D}`;const tot=g.measureText(s.replace(/[{}]/g,'')).width;const seg=s.split(/([{}])/);
  for(const pass of[0,1,2]){let x=-tot/2,h=0;for(const q of seg){if(q=='{'){h=1;continue}if(q=='}'){h=0;continue}if(!q)continue;g.textAlign='left';g.textBaseline='middle';g.lineJoin='round';
   if(pass==0){g.strokeStyle='#fff';g.lineWidth=z*.36;g.strokeText(q,x,y)}else if(pass==1){g.strokeStyle=C.ink;g.lineWidth=z*.23;g.strokeText(q,x,y)}else{g.fillStyle=h?hi:'#fff';g.fillText(q,x,y)}x+=g.measureText(q).width}}})})}
function banner(t){const w=Math.sin(t*3)*.004;at(540,235,1,w,()=>{rr(-478,-92,956,184,30,C.yel,C.ink,10);tx('睡眠3時間で平気な人',0,-40,56,{c:C.ink,w1:0});tx('マネしちゃダメな理由',0,40,74,{c:C.red,o1:'#fff',w1:14,max:890})})}
const src=s=>tx(s,540,1022,26,{f:R,c:'rgba(255,255,255,.95)',o1:'rgba(20,14,60,.8)',w1:7,max:960});
const panel=(k,h=600)=>rr(80,690-h/2,920,h,44,'rgba(255,255,255,.96)',C.ink,10);
// ---------- cảnh
const S={
1(t){const a=L[0],b=L[1],k=eo(P(t,a.t0+.25,1.45)),z=t<b.t0;rays(540,690,'rgba(255,255,255,.13)',t);
 at(540,690,1,0,()=>{rr(-430,-265,860,470,50,C.red,C.ink,12);rr(-400,-235,800,410,34,'#fff',C.ink,0);
  if(z){at(0,-160,.85+.05*Math.sin(t*10),0,()=>{g.beginPath();g.moveTo(-34,-44);g.lineTo(50,0);g.lineTo(-34,44);g.closePath();pathFS(C.red,C.red,16)});
   at(0,-5,t>a.t0+1.7?mix(1.35,1,eo(P(t,a.t0+1.7,.2))):1,0,()=>tx((9.7*k).toFixed(1)+'億回',0,0,176,{c:C.red,o1:C.ink,w1:26,max:740}));tx('この言葉、なに？',0,130,46,{c:C.ink,w1:0})}
  else{const q=back(P(t,b.t0,.25));tx('YouTube流行語大賞2026 大賞',0,-160,42,{c:C.ink,w1:0,max:740});at(0,-10,mix(2.2,1,q),-.05,()=>tx('ショートスリーパー',0,0,96,{c:C.yel,o1:C.ink,w1:26,max:760}));tx('短い睡眠でも元気な人のこと',0,120,42,{c:C.ink,w1:0})}});
 src('出典：エビリー「YouTube流行語大賞2026」（関連動画5,251本の合計）')},
2(t){const a=L[2],b=L[3],bad=t>=b.t0;if(bad)rays(540,690,'rgba(255,40,70,.4)',t);else rays(540,690,'rgba(255,220,80,.22)',t);
 const cx=300,cy=690,k=eo(P(t,a.t0+.1,.9));at(cx,cy,1,0,()=>{ci(0,0,215,'#fff',C.ink,12);const A=-Math.PI/2,sl=mix(8,3,k)/24*Math.PI*2;g.beginPath();g.moveTo(0,0);g.arc(0,0,196,A,A+sl);g.closePath();pathFS('#4d5fe0',C.ink,6);g.beginPath();g.moveTo(0,0);g.arc(0,0,196,A+sl,A+Math.PI*2);g.closePath();pathFS(C.yel,C.ink,6);tx('活動',-50,60,62,{w1:14});ci(0,0,12,C.ink,null,0)});
 tx('睡眠',780,540,58,{c:C.cyan});tx(mix(8,3,k).toFixed(0)+'時間',780,650,130,{c:'#fff',max:420});at(780,810,back(P(t,a.t0+1.5,.3))*(1+.04*Math.sin(t*12)),-.07,()=>tx('人生2倍!?',0,0,92,{c:C.yel,max:430}));
 if(bad){const q=back(P(t,b.t0,.2));at(540,690,mix(1.8,1,q),0,()=>{for(const s of[1,-1]){ln([[-300,-230*s],[300,230*s]],'#fff',74);}for(const s of[1,-1])ln([[-300,-230*s],[300,230*s]],C.red,50)});at(540,690,back(P(t,b.t0+.6,.25)),-.05,()=>{rr(-370,-75,740,150,24,C.ink,'#fff',8);tx('危険な勘違い！',0,2,88,{c:C.yel,w1:0,max:680})})}},
3(t){const a=L[4],b=L[5],c=L[6],d=L[7];
 if(t<c.t0-.05){for(let i=0;i<21;i++){const x=90+i*45,p=i*.5+t*2.2,y1=640+Math.sin(p)*110,y2=640-Math.sin(p)*110,rare=i==10&&t>b.t0;ln([[x,y1],[x,y2]],rare?C.yel:'rgba(255,255,255,.75)',rare?18:9);const z=Math.cos(p)>0;ci(x,z?y2:y1,17,C.pink,C.ink,5);ci(x,z?y1:y2,22,C.cyan,C.ink,5);if(rare){at(x,640,1+.15*Math.sin(t*12),0,()=>{g.beginPath();g.arc(0,0,150,0,7);pathFS(null,C.yel,12)})}}
  if(t>=b.t0)at(540,865,back(P(t,b.t0+1.4,.3)),-.03,()=>{rr(-330,-62,660,124,62,C.yel,C.ink,9);tx('とっても珍しい変異',0,2,62,{c:C.ink,w1:0,max:600})});else at(540,865,back(P(t,a.t0+1.6,.3)),0,()=>{rr(-330,-62,660,124,62,'#fff',C.ink,9);tx('生まれつきの体質',0,2,66,{c:C.ink,w1:0,max:600})});
  src('短時間睡眠に関係する遺伝子：DEC2、ADRB1 など')}
 else{const up=t<d.t0?Math.abs(Math.sin(t*9))*60:0;at(540,640-up,1,Math.sin(t*9)*.04,()=>{rr(-260,-18,520,36,14,'#cfd4e6',C.ink,8);for(const q of[-1,1]){rr(q*200-34,-130,68,260,20,'#4d5fe0',C.ink,9);rr(q*275-26,-95,52,190,18,'#34419f',C.ink,9)}});tx(t<d.t0?'めざせ3時間睡眠！':'訓練でなれる？',540,865,72,{c:C.yel});
  if(t>=d.t0+1.5){const q=eo(P(t,d.t0+1.5,.16));g.globalAlpha=q;at(540,655,mix(2.2,1,q),-.13,()=>{rr(-370,-105,740,210,26,'rgba(255,255,255,.95)',C.red,16);tx('科学的根拠',0,-42,62,{c:C.red,w1:0});tx('見つかっていない',0,42,74,{c:C.red,w1:0,max:680})});g.globalAlpha=1}}},
4(t){const a=L[8],b=L[9],c=L[10];if(t>=c.t0)rays(540,690,'rgba(255,220,80,.3)',t);panel(1,600);tx('1日の平均睡眠時間',540,452,50,{c:C.ink,w1:0});const x0=140,u=800/8;
 for(let i=0;i<=8;i+=2){ln([[x0+i*u,510],[x0+i*u,905]],'#d9d6ec',4);tx(i+'h',x0+i*u,935,32,{f:R,c:'#6a6494',w1:0})}
 tx('みんなのイメージ',x0,548,40,{f:R,c:C.ink,w1:0,a:'left'});const k=eo(P(t,a.t0+.3,.6));if(k>0)rr(x0,580,3*u*k,90,16,'#b9b4dd',C.ink,7);if(k>.95)tx('3時間？',x0+3*u+24,626,56,{c:'#8a84b8',w1:0,a:'left'});
 tx('DEC2という遺伝子に変異がある人',x0,728,40,{f:R,c:C.ink,w1:0,a:'left'});const q=eo(P(t,b.t0+.35,1.2));if(q>0)rr(x0,760,6.25*u*q,110,16,C.pink,C.ink,7);if(q>.3)tx((6.25*q).toFixed(2)+'時間',x0+6.25*u*q/2+0,816,72,{c:'#fff',w1:14,max:6.25*u*q-30});
 src('出典：UCSF（2009年に報告されたDEC2変異の家系）　※イメージは模式図')},
5(t){const a=L[11],b=L[12],c=L[13],d=L[14];if(t>=d.t0)rays(540,690,'rgba(255,40,70,.35)',t);panel(1,600);
 if(t<c.t0-.05){tx('6時間以下の睡眠 × 14日間',540,452,54,{c:C.ink,w1:0,max:840});for(let i=0;i<14;i++){const x=130+(i%7)*119,y=515+(i/7|0)*205,k=back(P(t,a.t0+.5+i*.13,.22));rr(x,y,106,180,16,'#f0eefb','#bdb7e3',5);tx(i+1+'日',x+53,y+34,28,{f:R,c:'#6a6494',w1:0});if(k>0)at(x+53,y+110,k,0,()=>{g.beginPath();g.arc(0,-8,34,.6,4.9);g.arc(16,-20,28,4.3,1.1,true);g.closePath();pathFS(C.yel,C.ink,5);tx('≦6h',0,48,30,{c:C.ink,w1:0})})}
  if(t>=b.t0)at(820,470,back(P(t,b.t0+.5,.25)),.1,()=>{rr(-150,-55,300,110,55,C.mint,C.ink,8);tx('余裕！',0,2,62,{c:C.ink,w1:0})})}
 else{const k=eo(P(t,c.t0+.6,1.4));tx('頭の働き（イメージ）',540,452,50,{c:C.ink,w1:0});const v=mix(1,.22,k);rr(170,530,700,170,30,'#eceaf8',C.ink,12);rr(876,580,34,70,10,C.ink,C.ink,0);rr(186,546,668*v,138,18,v>.6?C.mint:v>.4?C.yel:C.red,null,0);at(230+580*v*.5,615,1,Math.sin(t*5)*.05,()=>{for(const q of[-1,1]){el(q*24,0,34,40,'#ffb3c7',C.ink,6);g.beginPath();g.arc(q*24,-6,16,.3,3.6);pathFS(null,C.ink,5)}});
  if(t>c.t0+2)at(540,835,back(P(t,c.t0+2.1,.25))*(t>d.t0?1+.05*Math.sin(t*22):1),-.03,()=>tx('最大 徹夜2日分！',0,0,104,{c:C.red,o1:'#fff',w1:18,o2:C.ink,w2:16,max:840}))}
 src('出典：Van Dongen et al., Sleep, 2003（健康な成人48人の実験）')},
6(t){const a=L[15],b=L[16],c=L[17];if(t<b.t0-.05){rays(540,690,'rgba(160,0,60,.35)',t);const k=1+.03*Math.sin(t*14);at(540,690,k,0,()=>{tx('本当に怖いのは…',0,0,104,{c:C.red,o1:'#fff',w1:18,o2:'#000',w2:20,max:900})})}
 else{panel(1,600);tx('2週間でどう変わった？（模式図）',540,450,44,{c:C.ink,w1:0,max:840});const k=eo(P(t,b.t0+.4,1.5));const G=(y,n,v,col,lab)=>{tx(n,140,y-62,46,{f:R,c:C.ink,w1:0,a:'left'});rr(140,y-28,800,86,43,'#eceaf8',C.ink,9);rr(150,y-18,Math.max(66,780*v),66,33,col,null,0);tx(lab,920,y-62,46,{c:col==C.red?C.red:'#1f9e6a',w1:0,a:'right'})};
  G(610,'実際の頭の働き',mix(.95,.22,k),C.red,k>.5?'どんどん低下':'');G(810,'「自分は大丈夫」という感覚',mix(.95,.8,k),C.mint,k>.5?'':'');at(720,905,back(P(t,b.t0+1.6,.3)),-.03,()=>tx('ほぼ気づかない！',0,20,70,{c:C.yel,max:520}));src('出典：Van Dongen et al., Sleep, 2003')}},
7(t){const a=L[18],b=L[19];if(t<b.t0-.05){rays(540,690,'rgba(255,255,255,.16)',t);const k=eo(P(t,a.t0+.2,.5));for(let i=0;i<33;i++){const h=i==0?90:150+rnd(i)*30+i*7,x=92+i*27.5;g.globalAlpha=1;rr(x,900-h*k*1.1,21,h*k*1.1,6,i==0?C.red:'rgba(255,255,255,.35)',null,0)}
  at(540,560,back(P(t,a.t0+1.9,.3)),0,()=>{rr(-400,-150,800,250,36,'#fff',C.ink,10);ci(-270,-25,82,C.red,null,0);tx('睡眠時間',90,-85,56,{c:C.ink,w1:0});tx('33か国で最短',110,20,96,{c:C.red,w1:0,max:520})});at(118,800-14*Math.abs(Math.sin(t*6)),1,0,()=>{tx('▼',0,-20,48,{c:C.red,o1:'#fff',w1:10})});src('出典：OECD 2021年調査（厚生労働省資料より）　※棒グラフはイメージ')}
 else{const k=back(P(t,b.t0+.9,.3));panel(1,560);tx('大人の睡眠の目安',540,500,64,{c:C.ink,w1:0});at(540,680,k*(1+.02*Math.sin(t*8)),0,()=>tx('6時間以上',0,0,168,{c:C.yel,o1:C.ink,w1:30,max:820}));tx('必要な時間には個人差があります',540,870,44,{f:R,c:C.ink,w1:0});src('出典：厚生労働省「健康づくりのための睡眠ガイド2023」')}},
8(t){panel(1,600);tx('睡眠不足サイン チェック',540,455,60,{c:C.ink,w1:0,max:840});['休みの日に長く寝る','昼間に眠くなる','寝ても疲れが残る'].forEach((s,i)=>{const l=L[20+i],k=back(P(t,l.t0+(i?0:1.2),.25)),y=575+i*140;rr(130,y-52,820,112,24,'#f0eefb','#bdb7e3',5);if(k>0)at(540,y+4,mix(.8,1,k),0,()=>tx(s,-250,0,58,{c:C.ink,w1:0,a:'left',max:620}));rr(160,y-30,68,68,14,'#fff',C.ink,8);const z=eo(P(t,L[23].t0+.15+i*.25,.15));if(z>0)at(200,y,mix(2,1,z),0,()=>{ln([[-26,-2],[-4,24],[40,-36]],C.red,20)})})},
9(t){const a=L[24],b=L[25];if(t<b.t0-.05){[0,1,2,3].forEach(i=>{const k=back(P(t,a.t0+.1+i*.12,.3)),x=300+(i%2)*480,y=560+(i/2|0)*260+Math.sin(t*4+i)*8;at(x,y,k,(i%2?.04:-.04),()=>{rr(-200,-100,400,190,44,[C.mint,C.yel,'#ff9f5a',C.red][i],C.ink,10);g.beginPath();g.moveTo(-100,86);g.lineTo(-130,140);g.lineTo(-40,86);pathFS([C.mint,C.yel,'#ff9f5a',C.red][i],C.ink,10);g.fillRect(-104,70,70,14);tx(i+'個',0,-6,118,{c:'#fff',w1:22})})})}
 else{at(540,650,1,0,()=>{g.save();g.shadowColor='#ffe98a';g.shadowBlur=90;ci(0,0,190,'#ffe98a',null,0);g.restore();ci(-60,-50,30,'#f2cf5b',null,0);ci(70,40,44,'#f2cf5b',null,0);ci(-40,90,20,'#f2cf5b',null,0)});for(let i=0;i<3;i++){const p=((t*.45+i/3)%1);g.globalAlpha=Math.sin(p*Math.PI);tx('Z',470+p*70+i*8,1500-p*210,50+p*60,{c:C.cyan})}g.globalAlpha=1;tx('おやすみなさい',540,905,76,{c:'#fff'})}
 tx('音声　VOICEVOX:ずんだもん　VOICEVOX:四国めたん',540,1012,25,{f:R,w1:7,max:960})}};
const EX={2:'happy',6:'happy',10:'shock',12:'happy',14:'shock',15:'sad',16:'shock',17:'sad',23:'sad',25:'sleep'},OW={3:'stern',7:'stern',11:'point',4:'point',8:'point',15:'scary',16:'scary',17:'scary',19:'point',20:'point',21:'point',22:'point',24:'point'};
function render(t){let i=0;L.forEach((l,j)=>{if(t>=l.t0-.05)i=j});const s=L[i].s,l=L[i],m0=TL.env[Math.min(TL.env.length-1,Math.floor(t*TL.fps))]||0,talk=t<=l.t1?m0:0;
 g.setTransform(1,0,0,1,0,0);bg(t,s);const imp=[1,3,10,14].includes(i)?Math.exp(-(t-l.t0)*7)*16:0;g.save();g.translate(Math.sin(t*90)*imp,Math.cos(t*77)*imp);
 S[s](t);const Z=l.w=='Z';sheep(265,1725,Z?1.04:.94,t,Z?talk:0,EX[i]||'normal');owl(770,1725,Z?.92:1.0,t+.4,Z?0:talk,OW[i]||'normal');
 if(s<9||i==24)banner(t);if(i==25){g.fillStyle=`rgba(8,5,40,${.45*P(t,l.t0+1.8,1.5)})`;g.fillRect(0,0,W,H)}caption(t);g.restore();
 const k=s>1?1-P(t,SC[s]-.05,.22):0;if(k>0){g.fillStyle=C.yel;g.fillRect(-W*(1-k)*0+W*(1-k),0,W*k,H)}}
