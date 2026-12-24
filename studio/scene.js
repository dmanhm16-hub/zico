const W=1920,H=1080,C={ink:'#141033',yel:'#ffd84a',cyan:'#6ce9ff',pink:'#ff6b9a',red:'#ff4458',mint:'#7ef0b0',vio:'#9b8cff',org:'#ffab4a'};
const cv=document.getElementById('c'),g=cv.getContext('2d');let G=g,TL,L,EV,SH=[],FX=[],CH=[],IM={},CAP={};
const D='DelaL,DelaJ,IPAGothic',R='MpL,MpJ,IPAGothic';
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mix=(a,b,k)=>a+(b-a)*k,eo=k=>1-Math.pow(1-cl(k),3),io=k=>{k=cl(k);return k*k*(3-2*k)},back=k=>{k=cl(k);const c=1.7;return 1+(c+1)*Math.pow(k-1,3)+c*Math.pow(k-1,2)};
const P=(t,a,d=.4)=>cl((t-a)/d),rnd=i=>{const x=Math.sin(i*127.1+3.7)*43758.5453;return x-Math.floor(x)};
const at=(x,y,s,r,f)=>{G.save();G.translate(x,y);if(r)G.rotate(r);G.scale(s,s);f();G.restore()},al=(a,f)=>{if(a<=.004)return;G.save();G.globalAlpha*=cl(a);f();G.restore()};
const fs=(f,s,w)=>{if(f){G.fillStyle=f;G.fill()}if(w){G.strokeStyle=s;G.lineWidth=w;G.lineJoin=G.lineCap='round';G.stroke()}};
const rr=(x,y,w,h,r,f,s,lw)=>{G.beginPath();G.roundRect(x,y,w,h,r);fs(f,s,lw)},ci=(x,y,r,f,s,lw)=>{G.beginPath();G.arc(x,y,Math.max(0,r),0,7);fs(f,s,lw)},el=(x,y,a,b,f,s,lw)=>{G.beginPath();G.ellipse(x,y,a,b,0,0,7);fs(f,s,lw)},ln=(p,s,w)=>{G.beginPath();p.forEach((q,i)=>i?G.lineTo(...q):G.moveTo(...q));fs(null,s,w)};
const fit=(s,f,z,max)=>{G.font=`${z}px ${f}`;const m=G.measureText(s).width;return m>max?z*max/m:z};
function tx(s,x,y,z,o={}){if(s==null||/undefined|NaN/.test(s))throw Error('chữ hỏng: '+s);const{f=R,c='#fff',s1=C.ink,w1=0,a='center',max}=o;G.font=`${z}px ${f}`;if(max){const m=G.measureText(s).width;if(m>max){z*=max/m;G.font=`${z}px ${f}`}}G.textAlign=a;G.textBaseline='middle';G.lineJoin='round';if(w1){G.strokeStyle=s1;G.lineWidth=w1;G.strokeText(s,x,y)}G.fillStyle=c;G.fillText(s,x,y)}
const glow=(x,y,r,c,a=1)=>{const q=G.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,c);q.addColorStop(1,c.length==7?c+'00':'rgba(0,0,0,0)');G.save();G.globalAlpha*=a;G.fillStyle=q;G.fillRect(x-r,y-r,2*r,2*r);G.restore()};
// ================= chuẩn bị
async function init(tl){EPD=new URLSearchParams(location.search).get('ep')+'/';META=await(await fetch(EPD+'meta.json')).json();TL=tl;L=tl.lines;EV=tl.ev;let show=1;const S=[];
 EV.forEach(e=>{if(e.c=='bg'){const[id,am]=e.a.split(' ');SH.push({t:e.t-.2,id,am,k:'bg'})};if(['chapter','title','end'].includes(e.c)){const[id,am]=e.c=='chapter'?e.a.split('|').slice(2):e.a.split(' ');SH.push({t:e.t-.35,id,am,k:e.c,a:e.a});FX.push({t:e.t-.35,k:''});if(e.c=='chapter')CH.push({t:e.t,n:e.a.split('|')[0],s:e.a.split('|')[1]});S.push([e.t-.4,0]);if(e.c=='chapter'){const nl=L.find(l=>l.t0>e.t);S.push([e.t+3.7,nl&&nl.w!='N'?1:0])}}
  if(e.c=='fx'){const[k,...r]=e.a.split(' ');FX.push({t:e.t,k,a:r.join(' ')})}if(e.c=='hide')S.push([e.t,0]);if(e.c=='show')S.push([e.t-.1,1])});
 SHOW=[[0,0],...S];SHOW.push();const first=EV.find(e=>e.c=='title');SHOW.push([first.t+5.9,1]);SHOW.sort((a,b)=>a[0]-b[0]);
 SH.forEach((s,i)=>{s.e=SH[i+1]?SH[i+1].t:tl.dur;s.i=i});const ld=async(k,u)=>{const m=new Image();m.src=u;await m.decode();IM[k]=await createImageBitmap(m)};
 await Promise.all([ld('sheep','assets/sheep.png'),ld('owl','assets/owl.png'),ld('logo','assets/logo.png')]);window.needId=async id=>{for(const j of[0,1,2])await ld(id+'_'+j,`${EPD}build/bg/${id}_${j}.${j?'webp':'jpg'}`)};window.need=async(t0,t1)=>{const ids=new Set(SH.filter(s=>s.e>t0-1&&s.t<t1+1).map(s=>s.id));for(const k of Object.keys(IM)){const b=k.slice(0,-2);if(k.includes('_')&&!ids.has(b)){IM[k].close();delete IM[k]}}for(const id of ids)if(!IM[id+'_0'])await Promise.all([ld(id+'_0',`${EPD}build/bg/${id}_0.jpg`),ld(id+'_1',`${EPD}build/bg/${id}_1.webp`),ld(id+'_2',`${EPD}build/bg/${id}_2.webp`)])};
 VIG=document.createElement('canvas');VIG.width=W;VIG.height=H;const v=VIG.getContext('2d'),q=v.createRadialGradient(W/2,H*.45,H*.45,W/2,H*.5,H*1.12);q.addColorStop(0,'rgba(5,3,25,0)');q.addColorStop(1,'rgba(5,3,25,.72)');v.fillStyle=q;v.fillRect(0,0,W,H);const b=v.createLinearGradient(0,H*.68,0,H);b.addColorStop(0,'rgba(5,3,25,0)');b.addColorStop(1,'rgba(5,3,25,.62)');v.fillStyle=b;v.fillRect(0,H*.68,W,H*.32)}
let SHOW,VIG,META,EPD;
// ================= nền 2.5D
const CAM=[[-1,.2,1],[1,-.1,1],[.2,1,1],[-.6,-.7,-1],[.9,.3,-1],[0,-1,1]];
function shot(s,t){const u=cl((t-s.t)/(s.e-s.t+.4)),d=s.e-s.t,A=cl(d*5,14,44),[mx,my,mz]=CAM[s.i%6],k=u-.5;for(let j=0;j<3;j++){const f=[.35,.8,1.5][j],z=1.075+(mz>0?u:1-u)*(.035+.03*f)*cl(d/6,.5,1.3),w=W*z,h=w*1262/2208,x=(W-w)/2+mx*k*A*f+Math.sin(t*.5)*3*f,y=(H-h)/2+my*k*A*.45*f+Math.cos(t*.43)*2.4*f;G.drawImage(IM[s.id+'_'+j],x,y,w,h)}amb(s.am,t)}
function amb(am,t){for(const m of(am||'').split('+'))if(m)amb1(m,t)}
function amb1(m,t){const N=(n,f)=>{for(let i=0;i<n;i++)f(i,rnd(i+1),rnd(i+51),rnd(i+101))};G.save();
 if(m=='snow'||m=='blizz'||m=='snowin'){const z=m=='blizz';if(m=='snowin'){G.beginPath();G.rect(W*.2,0,W*.6,H*.5);G.clip()}N(z?230:130,(i,a,b,c)=>{const d=.35+c*c*1.5,vy=(z?260:62)*d+30,y=((b*1160+t*vy)%1160)-40,x=((a*W+Math.sin(t*(.4+c*.6)+i)*36*d-t*(z?620:16)*d)%(W+80)+W+80)%(W+80)-40,r=(z?2.6:2.4)+d*3.6;if(d>1.5){glow(x,y,r*2.1,'#ffffff',.5)}else{G.fillStyle=`rgba(255,255,255,${.35+d*.3})`;G.beginPath();if(z)G.ellipse(x,y,r*2.2,r*.8,-.35,0,7);else G.arc(x,y,r*.75,0,7);G.fill()}})}
 if(m=='fire'){G.globalCompositeOperation='lighter';N(14,(i,a,b,c)=>glow(a*W,H*(.45+b*.45),70+c*60,'#ffb347',.10+.10*Math.abs(Math.sin(t*(2+c*3)+i*2))))}
 if(m=='dust'||m=='fly'||m=='ember'){G.globalCompositeOperation='lighter';N(m=='ember'?40:34,(i,a,b,c)=>{const sp=m=='ember'?70:14,x=(a*W+Math.sin(t*(.3+c)+i)*50+W)%W,y=((b*H-t*sp*(.5+c))%H+H)%H,r=(m=='fly'?9:5)+c*9;glow(x,y,r*1.6,m=='ember'?'#ff9a3c':m=='fly'?'#d8ff7a':'#ffe9b0',(.25+.5*Math.abs(Math.sin(t*(.6+b)+i*2)))*.8)})}
 if(m=='star')N(26,(i,a,b,c)=>{const x=a*W,y=b*H*.45,r=(2+c*4)*(.5+.5*Math.sin(t*(1+c*2)+i*2));G.fillStyle='rgba(255,255,255,.75)';G.beginPath();G.moveTo(x,y-r*2);G.quadraticCurveTo(x,y,x+r*2,y);G.quadraticCurveTo(x,y,x,y+r*2);G.quadraticCurveTo(x,y,x-r*2,y);G.quadraticCurveTo(x,y,x,y-r*2);G.fill()});
 if(m=='rain'){G.strokeStyle='rgba(200,225,255,.33)';G.lineWidth=2;G.beginPath();N(110,(i,a,b,c)=>{const v=1500+c*900,y=((b*1300+t*v)%1300)-110,x=a*(W+200)-y*.12;G.moveTo(x,y);G.lineTo(x-7,y+52+c*36)});G.stroke()}
 if(m=='bub')N(26,(i,a,b,c)=>{const y=H-((b*H+t*(30+c*60))%(H+60)),x=a*W+Math.sin(t+i)*24,r=3+c*11;G.strokeStyle='rgba(200,245,255,.5)';G.lineWidth=1.6;G.beginPath();G.arc(x,y,r,0,7);G.stroke();ci(x-r*.35,y-r*.35,r*.2,'rgba(255,255,255,.7)')});
 if(m=='sun'){G.globalCompositeOperation='lighter';for(let i=0;i<4;i++){G.globalAlpha=.055+.03*Math.sin(t*.7+i*1.7);G.fillStyle='#ffe6a8';const x=250+i*330+Math.sin(t*.2+i)*30;G.beginPath();G.moveTo(x,-10);G.lineTo(x+150,-10);G.lineTo(x+620,H);G.lineTo(x+270,H);G.fill()}}
 if(m=='flick'){G.globalCompositeOperation='lighter';G.globalAlpha=.05+.05*rnd(Math.floor(t*9));G.fillStyle='#6fa8ff';G.fillRect(0,0,W,H)}
 if(m=='flash'){for(let i=0;i<7;i++){const p=((t*1.3+rnd(i)*3)%1.9);if(p<.16)glow(rnd(i+9)*W,H*(.45+rnd(i+4)*.25),420,'#ffffff',1-p/.16)}}
 if(m=='steam')N(5,(i,a,b)=>{const p=(t*.22+a)%1;glow(W*.5+(i-2)*46+Math.sin(p*6+i)*30,H*.62-p*380,60+p*90,'#ffffff',.13*Math.sin(p*3.14))});
 if(m=='warp'){G.globalAlpha=.16;for(let i=1;i<7;i++){G.strokeStyle='#e0b0ff';G.lineWidth=5;G.beginPath();for(let a=0;a<6.4;a+=.2){const r=i*150+((t*80)%150)+Math.sin(a*5+t*3)*22;G[a?'lineTo':'moveTo'](W/2+Math.cos(a+t*.3)*r,H/2+Math.sin(a+t*.3)*r*.62)}G.stroke()}}
 if(m=='out'){G.fillStyle=`rgba(3,2,20,${.1+.3*io((t%9)/9)})`;G.fillRect(0,0,W,H)}
 G.restore()}
// ================= nhân vật
const bl=(t,o)=>((t+o)%3.7)<.12||((t+o)%9.1>8.95);
function sheep(x,y,s,t,m,e,on){const j=e=='shock'?Math.exp(-(t-on)*5)*34:0,sq=1+Math.sin(t*2.1)*.012+m*.045;at(x+(e=='shock'?Math.sin(t*60)*3:0),y-j,s,Math.sin(t*1.4)*.016+(m>.05?Math.sin(t*6)*.014:0),()=>{G.scale(2-sq,sq);G.translate(-512,-985);G.drawImage(IM.sheep,0,0);
 const E=[[400,312],[588,312]],K='#2b2430';
 if(e=='sleep'||(bl(t,0)&&e!='shock')){E.forEach(q=>{G.beginPath();G.arc(q[0],q[1]-6,30,.35,2.8);fs(null,K,9)})}
 else if(e=='happy'&&m<.75){E.forEach(q=>{G.beginPath();G.arc(q[0],q[1]+16,31,3.5,5.93);fs(null,K,10)})}
 else if(e=='shock')E.forEach(q=>{ci(q[0],q[1],42,'#fff',K,8);ci(q[0],q[1],10,K)});
 else E.forEach(q=>{el(q[0],q[1],28,36,K);el(q[0]-8,q[1]-13,9,11,'#fff');el(q[0]+9,q[1]+14,5,6,'rgba(255,255,255,.55)')});
 ACC.sheep(t);if(e=='sad')ln([[372,262],[424,246]],K,8),ln([[616,262],[564,246]],K,8);if(e=='stern')ln([[372,250],[428,266]],K,9),ln([[616,250],[560,266]],K,9);
 if(e=='sad'){const p=(t*.9)%1;el(640,300+p*70,9,14,'rgba(120,215,255,.95)',C.ink,3)}
 const o=e=='shock'?.55+m*.45:m;if(o>.1){el(494,376+o*9,14+15*o,4+24*o,'#8c2f45',K,6);if(o>.4)el(494,388+o*14,9+6*o,7*o,'#ff8fa3')}else{G.beginPath();G.arc(483,366,11,.2,2.9);fs(null,K,6);G.beginPath();G.arc(505,366,11,.2,2.9);fs(null,K,6)}
 if(e=='shock'){G.fillStyle='rgba(70,60,190,.2)';G.beginPath();G.ellipse(494,280,190,70,0,0,7);G.fill()}})}
function owl(x,y,s,t,m,e){const sq=1+Math.sin(t*1.8+1)*.01+m*.03;at(x,y,s,Math.sin(t*1.2+2)*.014+(m>.05?Math.sin(t*5+1)*.012:0)+(e=='point'?-.03:0),()=>{G.scale(2-sq,sq);G.translate(-512,-968);G.drawImage(IM.owl,0,0);const K='#231a17';
 ACC.owl(t);
 const E=[[412,358],[604,357]];
 const lk=e=='point'?-9:Math.sin(t*.6)>.75?7:0;
 if(bl(t,1.6)||(e=='happy'&&m<.7))E.forEach(q=>{el(q[0],q[1],55,68,'#fbe9d2');G.beginPath();e=='happy'?G.arc(q[0],q[1]+20,38,3.5,5.93):G.arc(q[0],q[1]-10,38,.4,2.74);fs(null,K,10)});
 else{const r=e=='scary'?[10,17]:[20,33];E.forEach(q=>{el(q[0]+lk+5,q[1]-6,...r,K);if(e!='scary')el(q[0]+lk-2,q[1]-19,7,9,'#fff')});if(e=='scary'||e=='stern'){E.forEach((q,i)=>{const d=i?1:-1;G.fillStyle='#fbe9d2';G.beginPath();G.moveTo(q[0]-d*62,q[1]-76);G.lineTo(q[0]+d*62,q[1]-76);G.lineTo(q[0]+d*60,q[1]-(e=='scary'?44:52));G.lineTo(q[0]-d*60,q[1]-(e=='scary'?14:26));G.fill();ln([[q[0]-d*52,q[1]-(e=='scary'?16:28)],[q[0]+d*56,q[1]-(e=='scary'?46:54)]],K,10)})}}
 E.forEach(q=>{ci(q[0],q[1],76,null,'#3a2c28',8)});ln([[488,350],[528,350]],'#3a2c28',8);
 const o=m*30;if(o>3){el(508,428+o*.5,17,8+o*.8,'#8c2f45',K,5);G.beginPath();G.moveTo(488,420+o);G.lineTo(528,420+o);G.lineTo(508,440+o);G.closePath();fs('#d9803a',K,5)}
 G.beginPath();G.moveTo(508,378);G.quadraticCurveTo(536,400,534,418);G.lineTo(508,o>3?432:450);G.lineTo(482,418);G.quadraticCurveTo(480,400,508,378);fs('#f0983f',K,6);el(502,402,6,9,'rgba(255,255,255,.4)');
 if(e=='scary'){G.fillStyle='rgba(20,0,60,.32)';G.beginPath();G.ellipse(508,300,190,120,0,0,7);G.fill()}})}
// ================= phụ đề (vẽ sẵn 1 lần cho mỗi câu)
function capt(l,i){if(CAP[i])return CAP[i];const c=document.createElement('canvas');c.width=1560;c.height=230;const G0=G;G=c.getContext('2d');const N=l.w=='N',f=N?R:D,hi=N?C.yel:l.w=='Z'?C.yel:C.cyan,ls=l.cap.split('\n'),st=s=>s.replace(/[{}]/g,'');let z=N?62:58;G.font=`${z}px ${f}`;const mw=Math.max(...ls.map(s=>G.measureText(st(s)).width)),lim=N?1500:1070;if(mw>lim)z*=lim/mw;G.font=`${z}px ${f}`;
 ls.forEach((s,j)=>{const y=115+(j-(ls.length-1)/2)*z*1.42,tot=G.measureText(st(s)).width;for(const p of N?[1,2]:[0,1,2]){let x=780-tot/2,h=0;for(const q of s.split(/([{}])/)){if(q=='{'){h=1;continue}if(q=='}'){h=0;continue}if(!q)continue;G.textAlign='left';G.textBaseline='middle';G.lineJoin='round';if(p<2){G.strokeStyle=p?C.ink:'#fff';G.lineWidth=z*(p?.22:.34);G.strokeText(q,x,y)}else{G.fillStyle=h?hi:'#fff';G.fillText(q,x,y)}x+=G.measureText(q).width}}});G=G0;for(const k in CAP)if(k<i-2)delete CAP[k];return CAP[i]=c}
function caption(t){const i=L.findIndex((l,i)=>t>=l.t0-.06&&t<(L[i+1]?L[i+1].t0-.06:1e9));if(i<0||t>L[i].t1+.4)return;const l=L[i],c=capt(l,i),N=l.w=='N',k=P(t,l.t0-.06,N?.35:.18);al(k*(1-P(t,l.t1+.22,.18)),()=>{const s=N?1:mix(.86,1,back(k));G.drawImage(c,960-780*s,950-115*s+(N?(1-eo(k))*14:0),1560*s,230*s)})}
const fxk=t=>{let q=null;for(const f of FX)if(t>=f.t)q=f;return q&&q.k};
function fx(t){let q=null,n=null;for(let i=0;i<FX.length;i++)if(t>=FX[i].t){q=FX[i];n=FX[i+1]}if(!q||!q.k)return;const same=n&&n.k==q.k;let a=1;if(n&&!same)a=1-P(t,n.t-.18,.18);al(a,()=>F[q.k](t,q))}
// ================= tiêu đề, chương, kết
function title(t,s){const a=s.t+.35,M=META.title;G.fillStyle=`rgba(5,3,30,${.38*P(t,a,1)})`;G.fillRect(0,0,W,H);const k=P(t,a+1.35,.3);glow(960,500,760,M.glow||'#ffb84a',.28*k);al(P(t,a+.3,.8),()=>tx(M.top,960,240,54,{c:C.cyan,w1:12,max:1600}));al(k,()=>at(960,420,mix(1.5,1,eo(k)),0,()=>tx(M.l1,0,0,140,{f:D,w1:30,max:1640})));al(P(t,a+2.4,.2),()=>at(960,625,mix(1.5,1,eo(P(t,a+2.4,.3))),0,()=>{const z=fit(M.l2,D,220,1640);tx(M.l2,0,0,z,{f:D,c:C.yel,s1:'#fff',w1:z*.27});tx(M.l2,0,0,z,{f:D,c:M.c||C.red,s1:C.ink,w1:z*.15})}));al(P(t,a+3.1,.6),()=>{ln([[960-420*eo(P(t,a+3.1,.8)),785],[960+420*eo(P(t,a+3.1,.8)),785]],C.yel,4);tx('なるホー研究所',960,845,46,{w1:10})})}
function chapter(t,s){const a=s.t+.35,[n,name]=s.a.split('|');G.fillStyle='rgba(5,3,30,.56)';G.fillRect(0,0,W,H);const k=eo(P(t,a,.6)),x=mix(-60,0,k);al(k,()=>{al(.16,()=>tx(n,1560,560,860,{f:D,c:C.vio}));rr(200,395,14,300*k,7,C.yel);tx('第'+n+'章',260+x,440,74,{f:D,a:'left',c:C.yel,w1:14});const m=Math.floor(name.length*P(t,a+.7,.9)+.01);tx(name.slice(0,m),260,590,98,{f:D,a:'left',w1:20,max:1500})});al(P(t,a+1.4,.6),()=>{for(let i=1;i<=CH.length;i++)rr(260+(i-1)*92,675,76,10,5,i<=+n?C.yel:'rgba(255,255,255,.3)')})}
function endc(t,s){const a=s.t+.35;G.fillStyle=`rgba(5,3,30,${.5*P(t,a,1)})`;G.fillRect(0,0,W,H);al(P(t,a+.5,.8),()=>{tx(META.end||'ご視聴ありがとうございました！',960,130,68,{f:D,c:C.yel,w1:14});[[560,'次の動画'],[1360,'おすすめ']].forEach(([x,l])=>{rr(x-330,270,660,371,24,'rgba(20,16,60,.72)','rgba(255,255,255,.75)',4);tx(l,x,455,46,{c:'#d6d2ff'})});tx('チャンネル',960,372,30,{w1:8,max:132});tx('登録',960,566,40,{w1:8});G.save();G.beginPath();G.arc(960,470,60,0,7);G.clip();G.drawImage(IM.logo,898,408,124,124);G.restore();
 tx('音声　VOICEVOX:ずんだもん ／ VOICEVOX:四国めたん ／ VOICEVOX:玄野武宏',960,735,30,{w1:7});tx('音楽：'+(META.music||'オリジナル')+'　｜　背景イラスト：AI生成　｜　参考文献は概要欄へ',960,785,27,{w1:7,c:'#dcd8ff',max:1180})})}
// ================= khung hình
function render(t){G=g;G.setTransform(1,0,0,1,0,0);G.globalAlpha=1;let i=0;SH.forEach((s,j)=>{if(t>=s.t)i=j});const s=SH[i],x=P(t,s.t,s.k=='bg'?.4:.55);if(x<1&&i){shot(SH[i-1],t);al(io(x),()=>shot(s,t))}else shot(s,t);if(t<1.2){G.fillStyle=`rgba(0,0,0,${1-P(t,.1,1.1)})`;G.fillRect(0,0,W,H)}
 let li=-1;L.forEach((l,j)=>{if(t>=l.t0-.12)li=j});const l=L[Math.max(0,li)],e=TL.env[Math.min(TL.env.length-1,Math.floor(t*TL.fps))]||0,talk=t<=l.t1+.05&&li>=0?e:0;
 const fq=[...FX].reverse().find(f=>t>=f.t),pn=fq&&fq.k&&!['tag'].includes(fq.k);if(pn){G.fillStyle=`rgba(5,3,30,${.32*P(t,fq.t)})`;G.fillRect(0,0,W,H)}
 G.drawImage(VIG,0,0);if(s.k=='title')title(t,s);if(s.k=='chapter')al(P(t,s.t,.5)*(1-P(t,s.e-.25,.3)),()=>chapter(t,s));if(s.k=='end')endc(t,s);
 fx(t);let a=0,b=0,st=0;SHOW.forEach((q,j)=>{if(t>=q[0]){b=j?SHOW[j-1][1]:0;a=q[1];st=q[0]}});const v=a?(b?1:back(P(t,st,.45))):(b?1-io(P(t,st,.3)):0);
 if(s.k=='end'){al(P(t,s.t+.9,.6),()=>{sheep(230,1068,.24,t,0,'happy',0);owl(1670,1066,.26,t,0,'happy');})}
 else if(v>.01){const Z=l.w=='Z',mo=w=>{for(let j=li;j>=0&&j>li-3;j--)if(L[j].w==w)return j==li||L[j].mood=='sleep'?L[j].mood:(L[j].mood=='scary'||L[j].mood=='shock'?'':L[j].mood=='sad'?'sad':'');return''},ez=mo('Z'),em=mo('M');const oy=(1-v)*480;sheep(212,1074+oy,Z?.405:.37,t,Z?talk:0,ez,l.t0);owl(1710,1072+oy,Z?.36:.395,t,l.w=='M'?talk:0,em);if(ez=='sleep')for(let i=0;i<3;i++){const p=(t*.4+i/3)%1;al(Math.sin(p*3.14),()=>tx('Z',390+p*90,760-p*190,44+p*50,{f:D,c:C.cyan,w1:10}))}}
 if(s.k=='bg'){caption(t);const c=[...CH].reverse().find(c=>t>c.t);if(c)al(.92,()=>{const w=(G.font=`30px ${R}`,G.measureText(c.s).width);rr(28,26,w+168,56,28,'rgba(20,16,60,.72)');rr(28,26,118,56,28,C.yel);tx('第'+c.n+'章',87,56,29,{c:C.ink});tx(c.s,162,56,30,{a:'left'})})}
 rr(0,1073,W,7,0,'rgba(255,255,255,.16)');rr(0,1073,W*t/TL.dur,7,0,C.yel)}

// ================= ảnh thumbnail
function thumb(){const T=META.thumb;G=g;G.setTransform(1,0,0,1,0,0);G.globalAlpha=1;G.save();if(T.tf)G.transform(T.tf[0],0,0,T.tf[1],T.tf[2],T.tf[3]);for(let j=0;j<3;j++)G.drawImage(IM[T.bg+'_'+j],-60,-40,2040,1166);G.restore();const c=T.shade||'20,8,60',q=G.createLinearGradient(0,0,W,0);q.addColorStop(0,`rgba(${c},.9)`);q.addColorStop(.6,`rgba(${c},.4)`);q.addColorStop(1,`rgba(${c},.05)`);G.fillStyle=q;G.fillRect(0,0,W,H);if(T.am)amb(T.am,7);
 at(50,34,1,0,()=>{rr(0,0,1120,132,20,C.yel);tx(T.top,560,70,76,{f:D,c:C.ink,max:1060})});
 for(const[s,y,z0,c]of T.lines){const z=fit(s,D,z0,T.w||1130);tx(s,50,y,z,{f:D,a:'left',c,s1:'#fff',w1:z*.3});tx(s,50,y,z,{f:D,a:'left',c,s1:C.ink,w1:z*.17})}
 (T.who=='owl'?owl:sheep)(T.cx||1560,T.who=='owl'?1110:1140,T.cs||.78,.5,T.mood=='sleep'?0:1,T.mood||'shock',-9)}
