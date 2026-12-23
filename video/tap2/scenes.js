// Episode 2: "Nếu bạn chỉ ăn mì tôm?" Evaluated inside render.js (see X there), so all its helpers are in scope.
(()=>{
const YEL='#ffca3a',RED='#ff595e',GRN='#52b788';
const squig=(x,y,w,amp=10,col='#ffd166',lw=13)=>{for(const[k,l]of[[INK,lw+9],[col,lw]]){c.beginPath();for(let i=0;i<=24;i++)c[i?'lineTo':'moveTo'](x-w/2+w*i/24,y+Math.sin(i*1.05)*amp);fs_(null,l,k)}};
function pack(x,y,s,r=0,o={}){at(x,y,s,r,()=>{c.beginPath();c.moveTo(-100,-130);for(let i=0;i<=10;i++)c.lineTo(-100+i*20,-130-(i%2)*12);c.lineTo(100,130);for(let i=10;i>=0;i--)c.lineTo(-100+i*20,130+(i%2)*12);c.closePath();fs_(RED,10);
 c.fillStyle='#ffd166';c.fillRect(-94,-92,188,86);txt('MÌ',0,-44,78,RED,{st:0});blob(0,58,66,46,'#fff3d6',8,o.seed||7);squig(0,46,84,7,'#ffb703',8);squig(0,70,84,7,'#ffb703',8)})}
function nbowl(x,y,s,o={}){at(x,y,s,0,()=>{blob(0,0,190,42,'#f4a259',10,80);for(let i=0;i<3;i++)squig(0,-12+i*12,250-Math.abs(i-1)*50,7,'#ffd166',9);
 if(o.veg)for(let i=0;i<4;i++)at(70+i*26,-14-(i%2)*14,o.veg,i*.4-.5,()=>{blob(0,-14,20,30,GRN,7,i);line([[0,10],[0,-24]],'#d8f3dc',5)});
 if(o.egg)at(-75,-14,o.egg,0,()=>{blob(0,0,62,34,'#fff',8,12);blob(0,-4,25,17,'#ffb703',6,13)});
 c.beginPath();c.moveTo(-192,6);c.quadraticCurveTo(-160,150,-70,162);c.lineTo(70,162);c.quadraticCurveTo(160,150,192,6);c.quadraticCurveTo(0,88,-192,6);fs_(o.col||'#e63946',10);line([[-140,88],[-60,116],[60,116],[140,88]],'#fff',9)})}
const steam=(x,y,n=3,gap=70)=>{for(let i=0;i<n;i++){c.beginPath();for(let q=0;q<110;q+=10)c[q?'lineTo':'moveTo'](x+(i-(n-1)/2)*gap+Math.sin(q*.05+now*4+i)*14,y-q);fs_(null,11,'#fff')}};
const floor=(y,col)=>{c.fillStyle=col;c.fillRect(-300,y,W+600,1700)};
const mark=(x,y,ok,s=1)=>at(x,y,s,0,()=>{blob(0,0,46,46,'#fff',9,ok?3:4);ok?line([[-22,2],[-6,20],[24,-18]],'#2a9d5b',14):(line([[-18,-18],[18,18]],RED,14),line([[18,-18],[-18,18]],RED,14))});
function crate(x,y,s,r=0){at(x,y,s,r,()=>{for(let i=0;i<4;i++)pack(-150+i*100,-150,.62,(i-1.5)*.08,{seed:i});box(-240,-130,480,300,14,'#c98b4b',12);line([[-240,-60],[240,-60]],INK,8);txt('MÌ TÔM',0,50,112,'#fff')})}
function kidney(x,y,s,o={}){at(x,y,s,o.rot||0,()=>{for(const d of[-1,1])limb([d*60,150],[d*62,200],[d*70,262+(o.walk?Math.max(0,Math.sin(now*9)*d)*-26:0)],'#c1444f',18);
 c.beginPath();c.moveTo(30,-190);c.bezierCurveTo(-220,-230,-240,210,20,190);c.bezierCurveTo(170,180,175,70,95,20);c.bezierCurveTo(75,0,75,-20,95,-40);c.bezierCurveTo(170,-90,150,-180,30,-190);c.closePath();fs_('#d9576a',12);
 for(const d of[-1,1]){const ex=-45+d*46;c.beginPath();c.ellipse(ex,-60,30,34,0,0,P2);fs_('#fff',8);c.beginPath();c.arc(ex+8,-54,12,0,P2);fs_(INK,0);c.beginPath();c.ellipse(ex,-62,31,34,0,Math.PI,P2);c.closePath();fs_('#d9576a',8)}
 c.beginPath();c.arc(-45,40,30,Math.PI+.4,-.4);fs_(null,9);for(let i=0;i<3;i++){const q=(now*.8+i/3)%1;blob(-170-q*40+i*8,-120+q*120,10,15,'#8ecae6',6,i)}if(o.front)o.front()})}
const card=(x,y,w,h,s,f,seed=1)=>{if(s>0)at(x,y,s,0,()=>{box(-w/2,-h/2,w,h,36,'#fff',12,seed);f()})};
const hat=()=>{c.beginPath();c.moveTo(-190,-92);c.quadraticCurveTo(-120,-260,0,-250);c.quadraticCurveTo(120,-260,190,-92);c.quadraticCurveTo(0,-150,-190,-92);fs_('#2b2d42',11);blob(0,-182,30,26,'#fff',0,5);for(const s of[-1,1]){c.beginPath();c.arc(s*11,-184,7,0,P2);fs_(INK,0)}line([[-34,-146],[34,-160]],'#fff',9);line([[34,-146],[-34,-160]],'#fff',9)};
// phone banner from mum, pays off the last joke
const SC={
wallet(t,T,k){const u=t-k[1][0],q=ease(u/.35);bg('#ffe8c2');floor(850,'#f3cf98');const mx=v(620,960),my=v(625,650);if(u>0)rays(v(1330,960),v(600,60),'#ffe8c2','#ffd98a',t*.5);if(u>0)floor(v(850,900),'#f3cf98');
 shadow(mx,my+395,175);man(mx,my,1,u<0?{eyes:'open',mouth:'frown',lx:v(26,0),ly:v(0,-26),brow:.8,lh:[-60,150],rh:[60,150]}:{eyes:'wide',mouth:'grin',noblink:1,lx:v(26,0),ly:v(0,-26),lh:[-200,-90+Math.sin(t*18)*18],rh:[200,-90-Math.sin(t*18)*18],bob:Math.sin(t*9)*5});
 const wx=v(1330,960),wy=v(520,60);if(u<.3)at(wx,wy,pop((t-.15)/.4)*(1-cl(u/.25)),0,()=>{box(-250,-70,500,230,30,'#8d5a3b',12);c.beginPath();c.moveTo(-250,-50);c.lineTo(-215,-190);c.lineTo(215,-190);c.lineTo(250,-50);c.closePath();fs_('#a87048',12);
   const m=ease((t-k[0][0]-k[0][1]*.55)/.35);at(0,lerp(0,-125,m),1,-.04,()=>{box(-165,-75,330,150,12,'#8ecae6',9);txt('20.000đ',0,6,74,'#fff')});box(-250,-60,500,220,30,'#8d5a3b',12);blob(180,50,26,26,YEL,8,4);
   const f=t*1.6;at(170+Math.sin(f)*90,-215+Math.cos(f*1.7)*40,1,Math.sin(f)*.4,()=>{const w=Math.abs(Math.sin(t*16));for(const s of[-1,1])at(0,0,[s*(.35+.65*w),1],0,()=>blob(28,-6,28,20,'#d9cfc0',7,s+5));blob(0,0,8,20,'#6b5b4b',5,9)})});
 if(u>0){const b=cl(u/.32),y=lerp(-700,v(610,60),b*b)-(u>.32?Math.abs(Math.sin((u-.32)*9))*50*Math.exp(-(u-.32)*5):0);crate(wx,y,v(1.1,1),0)}},
title(t,T,k){const s=k[0][0];rays(960,620,'#e63946','#f05662',t*.12);const fy=v(1000,1390),fs=v(1.7,2.35)*pop((t-.1)/.4);at(960,fy+Math.sin(t*2)*8,fs,Math.sin(t*3)*.03,()=>{face({eyes:'wide',mouth:'o',bags:.4,noblink:1});for(let i=0;i<4;i++){for(const[q,l]of[[INK,17],['#ffd166',9]]){c.beginPath();c.moveTo(-12+i*8,72);c.quadraticCurveTo(-24+i*16+Math.sin(t*5+i)*9,120,-30+i*20+Math.sin(t*4+i)*13,190);fs_(null,l,q)}}});
 ptxt('ĐIỀU GÌ XẢY RA',960,v(150,-60),v(140,125),t-s-.2,'#fff');ptxt('NẾU BẠN',960,v(300,95),v(140,125),t-s-.8,'#fff');
 if(V){ptxt('CHỈ ĂN',960,290,175,t-s-1.25,YEL,{rot:-.03});ptxt('MÌ TÔM?',960,490,200,t-s-1.55,YEL,{rot:-.03})}else ptxt('CHỈ ĂN MÌ TÔM?',960,490,195,t-s-1.3,YEL,{rot:-.03})},
day1(t,T,k){const u=t-k[1][0];rays(960,620,'#8ecae6','#a8daf0',t*.3);const x=u>0?lerp(960,v(640,960),io(u/.4)):960,y=v(640,670);shadow(x,y+395,180);
 man(x,y,1,{eyes:u>0?'open':'closed',mouth:'grin',lh:u>0?[-96,150]:[-120,150],rh:u>0?[96,150]:[lerp(150,120,1),lerp(150,-60,ease((t-.4)/.3))],bob:Math.sin(t*6)*4,noblink:u<0,front:()=>{if(u>0){nbowl(0,140,.58);steam(0,105,3,42)}}});
 if(u<0){const b=pop((t-k[0][0]-k[0][1]*.45)/.35);if(b>0)at(960,v(165,120),b*v(.8,1),0,()=>{for(let i=0;i<9;i++){const g=-Math.PI+i/8*Math.PI;line([[Math.cos(g)*115,-10+Math.sin(g)*115],[Math.cos(g)*150,-10+Math.sin(g)*150]],'#fff',12)}blob(0,0,78,82,'#ffe66d',11,20);box(-32,72,64,48,8,'#adb5bd',9);line([[-18,40],[-12,0],[0,22],[12,0],[18,40]],'#f3722c',7)});
  [['E = MÌ²',420,420,650,380],['3 PHÚT',1500,470,1290,380]].forEach((p,i)=>ptxt(p[0],v(p[1],p[3]),v(p[2],p[4]-60)+Math.sin(t*3+i)*12,v(105,82),t-k[0][0]-k[0][1]*(.55+.15*i),'#fff',{hand:1,rot:i?.08:-.08}))}
 else['NGON','RẺ','3 PHÚT'].forEach((s,i)=>{const p=pop((u-k[1][1]*[.02,.3,.6][i])/.35);if(p>0)at(v(1400,[625,960,1295][i]),v(330+i*190,90),p*v(1,.61),[-.03,.02,-.02][i],()=>{box(-260,-80,520,160,38,[RED,'#ff9f1c','#2ec4b6'][i]);mark(-178,0,1);txt(s,42,10,96,'#fff',{st:0})})});
 hud('NGÀY 1',t,'#43aa8b')},
salt(t,T,k){const d=k[0][1],q=io((t-k[0][0]-d*.12)/(d*.62)),x0=v(960,960);bg('#48509e');for(let i=0;i<40;i++){c.beginPath();c.arc(rnd(i)*W,Y0+rnd(i+30)*YH,5+rnd(i+3)*8,0,P2);fs_('#5660b5',0)}floor(960,'#3b4287');
 const px=x0-150,py=v(560,540);c.save();for(let i=0;i<44;i++){const f=(t*1.5+rnd(i))%1;if(q>0&&q<1){c.beginPath();c.arc(x0+30+rnd(i+9)*90+f*20,py+60+f*f*330,6+rnd(i)*5,0,P2);fs_('#fff',0)}}c.restore();
 if(q>0){const h=230*Math.sqrt(q),w=330*Math.sqrt(q);c.beginPath();c.moveTo(x0+90-w,965);c.quadraticCurveTo(x0+50,965-h*1.9,x0+90+w,965);c.closePath();fs_('#fff',12);for(let i=0;i<14;i++){c.beginPath();c.arc(x0+90+(rnd(i)-.5)*w*.9,940-rnd(i+4)*h*.4,5,0,P2);fs_('#c9d1e8',0)}}
 pack(px,py,1.45,.95+Math.sin(t*22)*.035*(q<1));
 const by=v(260,90),sh=q>.95?boil(9,5):0;at(960+sh,by,pop((t-.2)/.4)*v(1,.92),0,()=>{txt('MUỐI CẢ NGÀY',0,-120,96,'#fff');box(-520,-55,1040,120,40,'#22264f',12);c.save();c.beginPath();c.roundRect(-505,-40,1010,90,30);c.clip();c.fillStyle=q>.6?RED:q>.35?'#ff9f1c':'#2ec4b6';c.fillRect(-505,-40,1010*.88*q,90);c.restore();txt('1 GÓI MÌ',lerp(-330,-90,q),10,72,'#fff',{st:12});txt('100%',450,12,50,'#aab2e8',{st:0})})},
kidney(t,T,k){const u=t-k[0][0],d=k[0][1],go=io((u-d*.78)/(d*.3));bg('#ffd6d9');floor(900,'#f3aeb5');const kx=v(800,900)-go*v(500,330),ky=v(620,760);
 for(let i=0;i<3;i++){const p=cl((u-d*(.02+.09*i))/.25);if(p>0)pack(v(1560,1330),lerp(-600,v(850,960)-i*v(165,110),p*p),v(1.05,.75),(i-1)*.06,{seed:i})}
 shadow(kx,ky+v(300,270),190);kidney(kx,ky,v(1.15,1),{walk:u>d*.75,rot:Math.sin(t*2)*.03,front:()=>{limb([-150,50],[-215,90],[-200,130],'#d9576a',18);box(-290,130,180,130,14,'#8d5a3b',10);c.beginPath();c.arc(-200,130,34,Math.PI,0);fs_(null,12)}});
 const p=pop((u-d*.42)/.35);if(p>0)at(v(1080,960),v(310,130),p*v(.9,.95),-.05,()=>{box(-290,-200,580,390,14,'#fffbe6',11);txt('ĐƠN XIN NGHỈ VIỆC',0,-128,64,RED,{st:0});txt('Lý do: mặn quá!',0,-40,66,INK,{st:0,hand:1});line([[-220,40],[220,40]],'#c9bfa5',9);line([[-220,85],[120,85]],'#c9bfa5',9);txt('Ký tên: Thận',110,145,54,'#4361ee',{st:0,hand:1})})},
week(t,T,k){const u=t-k[0][0],d=k[0][1];bg('#ffe3b3');floor(850,'#f0c27b');const go=ease((u-d*.35)/.4);shadow(960,v(960,1000),190);
 man(960+Math.sin(t*20)*3,v(560,590),1.02,{eyes:'wide',mouth:'wave',ly:24,noblink:1,brow:.8,lh:[-58,165],rh:[58,165]});
 for(let i=0;i<3;i++){const g=(t*1.1+i/3)%1;c.globalAlpha=1-g;for(const s of[-1,1]){c.beginPath();c.arc(960,v(700,730),110+g*110,s>0?-.5:Math.PI-.5,s>0?.5:Math.PI+.5);fs_(null,11,'#f3722c')}c.globalAlpha=1}
 const sg=[['RAU ĐÂU?',-1,0],['ĐÓI RAU!',1,0],['CHẤT XƠ!',-1,1],['BIỂU TÌNH!',1,1]];sg.forEach((p,i)=>{const x=960+p[1]*v(p[2]?690:360,p[2]?345:320),y=v(960,p[2]?1035:760)+lerp(500,0,go)-Math.abs(Math.sin(t*8+i))*22,s=v(1,.74);if(go>0)at(x,y,s,Math.sin(t*7+i)*.05,()=>{line([[52,20],[62,-150]],INK,20);line([[52,20],[62,-150]],'#c98b4b',9);at(62-p[1]*20,-205,1,-p[1]*.05,()=>{box(-165,-62,330,124,14,'#fff',10);txt(p[0],0,7,64,RED,{st:0})});mini(0,0,1.35,{seed:i*13,shout:1,col:['#80b918','#55a630','#aacc00','#2b9348'][i]})})});
 hud('1 TUẦN',t,'#f3722c')},
wc(t,T,k){const u=t-k[0][0],d=k[0][1];bg('#bde0e6');for(let y=-900;y<1000;y+=130)line([[-300,y],[W+300,y]],'#a6d2da',6);for(let x=-280;x<W+300;x+=130)line([[x,-900],[x,1000]],'#a6d2da',6);floor(940,'#7fb7c2');
 const sh=Math.sin(t*2.2)>.93?boil(5,7):0;at(960+sh,v(560,610),v(1,.98),0,()=>{box(-280,-420,560,810,16,'#7a4a34',12);box(-235,-375,470,765,10,'#e9a15b',11);box(-170,-300,340,230,10,'#f3b675',9);box(-170,60,340,260,10,'#f3b675',9);txt('WC',0,-180,130,'#fff');blob(185,20,24,24,YEL,9,6);at(0,10,1,Math.sin(t*2)*.05,()=>{box(-150,-42,300,90,14,RED,9);txt('CÓ NGƯỜI',0,8,58,'#fff',{st:0})});
  if(u>d*.45){c.globalAlpha=ease((u-d*.45)/.6);for(const a of[0,.4,.8,1.2,1.57])line([[-235,-375],[-235+Math.cos(a)*170,-375+Math.sin(a)*170]],'#fff',5);for(const r of[55,100,145]){c.beginPath();c.arc(-235,-375,r,0,1.57);fs_(null,5,'#fff')}c.globalAlpha=1}});
 const h=u*3.2;clock(v(1480,1310),v(330,-20),v(1.25,1),2+h,(h*60)%60);ptxt(Math.max(1,Math.floor(cl(u/d*1.15)*5))+' TIẾNG',v(1480,1310),v(510,130),v(90,64),u-.3,RED,{sc:'#fff'});
 bubble(u<d*.5?'Sắp xong rồi…':'Vẫn sắp xong…',v(420,700),v(330,60),v(470,500),v(150,140),v(270,150),v(170,150),u-.4,{size:68});
 [['TOÁN',-1,'#4361ee'],['VĂN',0,'#e63946'],['ANH',1,'#ff9f1c']].forEach((p,i)=>{const q=cl((u-d*(.72+.07*i))/.2);if(q>0)at(v(1720,1345),lerp(-400,v(935,1040)-i*58,q*q),v(1,.62),0,()=>{box(-150,-28,300,56,8,p[2],9);txt(p[0],0,5,42,'#fff',{st:0})})})},
month(t,T,k){const u=t-k[1][0],m=io(u/.5);bg('#aab3c5');floor(880,'#8b95aa');for(let i=0;i<3;i++){const x=v(560+i*420,650+i*310);if(u<0){blob(x,v(130,90)+Math.sin(t+i)*8,150,52,'#8b95aa',0,i*9)}}
 const x=lerp(960,v(560,960),m),y=lerp(v(650,660),v(650,740),m),s=v(1,lerp(1,.88,m));shadow(x,y+395*s,180);man(x,y,s,{eyes:Math.sin(t*1.7)>.6?'closed':'half',mouth:'frown',bags:1,rot:Math.sin(t*1.3)*.05,tilt:.14+Math.sin(t*1.3)*.08,lh:[-120,250],rh:[120,250]});
 if(u<0)at(960,v(170,120),pop((t-k[0][0]-.4)/.35),0,()=>{box(-210,-75,420,150,30,'#fff',13);box(212,-32,30,64,8,INK,4);if(t%.7<.42)box(-190,-55,52,110,14,RED,0);txt('5%',50,8,92,RED,{st:0})});
 else[['NĂNG LƯỢNG',1,.06],['ĐẠM',0,.4],['RAU',0,.58],['VITAMIN',0,.8]].forEach((p,i)=>{const q=pop((u-k[1][1]*p[2])/.3);if(q>0)at(v(1330,960),v(250+i*165,-45+i*108),q*v(1,.68),0,()=>{box(-330,-68,660,136,34,p[1]?'#2ec4b6':'#6c757d');mark(-250,0,p[1]);txt(p[0],58,9,i?88:76,'#fff',{st:0})})});
 hud('1 THÁNG',t,'#7b2cbf')},
gum(t,T,k){const u=t-k[0][0],d=k[0][1],bl=u>d*.62;rays(960,640,'#3d5a80','#486a94',t*.1);
 at(960+(bl?boil(3,4):0),v(700,620),v(2.1,2.05),Math.sin(t*2)*.03,()=>{face({eyes:bl?'wide':'half',mouth:'none',bags:1,noblink:1});
  c.beginPath();c.moveTo(-78,52);c.quadraticCurveTo(0,38,78,52);c.quadraticCurveTo(84,122,0,126);c.quadraticCurveTo(-84,122,-78,52);c.closePath();fs_('#5c1a30',7);c.save();c.clip();c.fillStyle='#f26d85';c.fillRect(-90,38,180,22);c.fillRect(-90,108,180,24);for(let i=-3;i<3;i++){box(i*24+1,56,21,21,4,'#fffbe6',3,i+9);box(i*22+1,94,19,17,4,'#fffbe6',3,i+20)}c.restore();
  if(bl)for(let i=0;i<4;i++){const q=((u-d*.62)*.9+i*.27)%1;blob(-48+i*32,62+q*46,5,8,'#e5383b',3,i)}});
 ptxt('THIẾU VITAMIN C',v(1150,960),v(110,-20),v(130,112),u-d*.3,YEL);
 hud('3 THÁNG',t,'#d62839')},
pirate(t,T,k){const u=t-k[0][0],d=k[0][1],w=Math.sin(t*1.8);bg('#8ecae6');blob(v(1560,1330),v(190,40),95,95,'#ffe66d',10,33);for(let i=0;i<3;i++){blob(400+i*560+Math.sin(t*.4+i)*50,v(230,170)+i%2*80,140,46,'#fff',0,i*8);blob(450+i*560+Math.sin(t*.4+i)*50,v(200,140)+i%2*80,80,54,'#fff',0,i*8+4)}
 const wave=(y,col,ph,a)=>{c.beginPath();c.moveTo(-300,1900);for(let x=-300;x<=W+300;x+=30)c.lineTo(x,y+Math.sin(x*.012+t*2.4+ph)*a);c.lineTo(W+300,1900);c.closePath();fs_(col,10)};wave(v(720,770),'#4ea8de',0,22);
 at(960,v(740,800)+w*18,1,w*.05,()=>{line([[250,30],[250,-430]],INK,30);line([[250,30],[250,-430]],'#c98b4b',14);c.beginPath();c.moveTo(262,-420);c.lineTo(v(560,480),-330+Math.sin(t*6)*12);c.lineTo(262,-230);c.closePath();fs_('#2b2d42',10);at(330,-325,.75,0,()=>pack(0,0,.55));
  man(0,-205,.98,{sit:1,eyes:'open',mouth:'grin',lh:[-190,-40+Math.sin(t*9)*24],rh:[160,60],shirt:'#fff',front:()=>{for(let i=0;i<4;i++)line([[-84,50+i*50],[84,50+i*50]],RED,16);at(0,-118,1,0,()=>{hat();blob(56,4,40,38,'#2b2d42',6,8);line([[92,-10],[146,-44]],INK,9);line([[24,-14],[-140,-66]],INK,9)});for(const[q,l]of[[INK,24],['#ced4da',12]]){c.beginPath();c.moveTo(168,50);c.lineTo(176,15);c.arc(198,2,28,2.6,Math.PI*2+.9);fs_(null,l,q)}}});
  nbowl(0,40,1.75)});
 wave(v(930,1000),'#3a86c8',2,24);
 const p=u-d*.68;if(p>0){for(let i=0;i<40;i++){const a=rnd(i)*P2,r=(300+rnd(i+7)*700)*ease(p/.8);at(960+Math.cos(a)*r,v(380,250)+Math.sin(a)*r*.7+p*p*160,1,t*6+i,()=>{c.fillStyle=[RED,YEL,'#2ec4b6','#9b5de5','#fff'][i%5];c.fillRect(-12,-7,24,14)})}ptxt('CHÚC MỪNG!',960,v(98,0),v(115,150),p,YEL,{rot:-.04})}},
podium(t,T,k){const u=t-k[0][0],d=k[0][1];rays(960,560,'#d62839','#e14152',t*.15);for(let i=0;i<14;i++){const f=(t*.35+rnd(i))%1;pack(rnd(i+20)*W,-500+f*2300,.5,t*1.5+i*2,{seed:i})}
 const up=ease((u-.1)/.6);[[640,250,'HÀN QUỐC','79','#ced4da',2],[1280,170,'THÁI LAN','57','#e0a070',3],[960,390,'VIỆT NAM','81','#ffca3a',1]].forEach((p,i)=>{const h=p[1]*up,b=v(1010,1045);box(p[0]-165,b-h,330,h+30,14,p[4],12,i);c.save();c.beginPath();c.rect(p[0]-165,b-h,330,h+30);c.clip();txt(p[3],p[0],b-h+(p[5]===1?120:84),p[5]===1?150:104,'#fff');txt(p[2],p[0],b-h+(p[5]===1?235:158),p[5]===1?60:50,INK,{st:0});if(p[5]===1)txt('gói/người/năm',p[0],b-h+298,50,INK,{st:0,hand:1});c.restore()});
 const b=v(1010,1045)-390*up,j=u>d*.7?Math.abs(Math.sin(t*8))*36:0;man(960,b-275-j,.68,{eyes:u>d*.7?'closed':'wide',noblink:1,mouth:'grin',lh:[-190,-110],rh:[190,-110],front:()=>{line([[-50,6],[0,96]],'#4361ee',16);line([[50,6],[0,96]],'#4361ee',16);blob(0,122,40,40,YEL,9,5)}});
 ptxt('SỐ 1 THẾ GIỚI!',960,v(92,-90),v(108,128),u-d*.72,YEL,{rot:-.03})},
ando(t,T,k){const u=t-k[0][0],d=k[0][1],x=v(640,960),y=v(640,680);bg('#ffdca8');for(let i=0;i<9;i++){c.beginPath();c.arc(v(640,960),560,1500-i*170,0,P2);fs_(i%2?'#ffdca8':'#ffcf8a',0)}floor(900,'#c98b4b');
 shadow(x,y+395,185);man(x,y,1,{hair:'old',hairCol:'#e9ecef',shirt:'#3d405b',pants:'#6d6875',eyes:Math.sin(t*2)>.2?'closed':'open',mouth:'grin',bob:Math.sin(t*5)*4,lh:[-96,150],rh:[96,150],front:()=>{at(0,-118,1,0,()=>{for(const s of[-1,1]){c.beginPath();c.arc(s*56,4,48,0,P2);fs_(null,9,'#495057')}line([[-10,0],[10,0]],'#495057',9)});nbowl(0,140,.6);steam(0,102,3,42)}});
 const q=u-d*.32;if(q>0&&u<d*.62){for(let i=0;i<14;i++){const p=cl((q-i*.05)/.2),a=i%7,r=i/7|0;if(p>0)at(v(1130,660)+a*v(105,100),v(350+r*150,30+r*120),pop(p),0,()=>{box(-44,-52,88,104,10,'#fff',7,i);c.fillStyle=RED;c.fillRect(-40,-48,80,22);nbowl(0,12,.17)})}}
 const p=u-d*.62;if(p>0){at(v(1330,960),v(640,150),pop(p/.4)*v(1,.62),0,()=>{box(-240,-10,480,190,24,'#ffafcc',12);box(-290,170,580,34,16,'#fff',10);c.beginPath();for(let i=0;i<=20;i++)c[i?'lineTo':'moveTo'](-235+i*23.5,30+Math.sin(i*1.3)*16);fs_(null,16,'#fff');for(const s of[-90,90])at(s,-20,1,0,()=>{box(-14,-10-0,28,1,4,YEL,0)});txt('96',0,-110,230,YEL);for(const s of[-75,75]){const f=1+.15*Math.sin(t*13+s);at(s,-235,[1,f],0,()=>{c.beginPath();c.moveTo(0,-48);c.quadraticCurveTo(30,-8,0,8);c.quadraticCurveTo(-30,-8,0,-48);fs_('#ff9f1c',7)})}txt('TUỔI',0,112,84,'#fff')})}
 ptxt('ông MOMOFUKU ANDO',v(640,960),v(120,-170),v(80,84),u-.35,'#fff',{hand:1,st:18})},
cards(t,T,k){const u=t-k[0][0],d=k[0][1];bg('#cdeac0');floor(900,'#9fce8b');const s=v(1,.8),y=v(530,480);
 card(v(560,690),y,620,800,pop((u-.05)/.35)*s,()=>{nbowl(0,-70,1.15);steam(0,-140);txt('MÌ TÔM',0,220,110,INK,{st:0});mark(230,-320,1,1.5)},1);
 card(v(1360,1230),y,620,800,pop((u-d*.48)/.35)*s,()=>{for(let i=0;i<5;i++)nbowl(Math.sin(i*2+t*3)*8,50-i*74,.62);txt('CHỈ ĂN MỖI',0,232,72,INK,{st:0});txt('MÌ TÔM',0,316,100,RED,{st:0});mark(230,-320,0,1.5)},5)},
fix(t,T,k){const u=t-k[0][0],d=k[0][1],bx=960,by=v(720,760);rays(960,by,'#2ec4b6','#46d0c3',t*.2);const e=cl((u-d*.03)/.35),g=cl((u-d*.24)/.35),h=u-d*.44;
 steam(960,by-70,3,120);nbowl(bx,by,v(1.75,1.6),{egg:e>=1?1:0,veg:g>=1?1:0,col:'#e63946'});
 if(e>0&&e<1)at(bx-130,lerp(-500,by-20,e*e),1.7,e*5,()=>{blob(0,0,62,34,'#fff',8,12);blob(0,-4,25,17,'#ffb703',6,13)});
 if(g>0&&g<1)at(bx+150,lerp(-500,by-20,g*g),1.9,g*4,()=>{for(let i=0;i<3;i++)blob(i*26-26,0,20,34,GRN,7,i)});
 ptxt('+ TRỨNG',v(470,680),v(400,250),v(125,100),u-d*.03-.35,'#fff',{rot:-.06});ptxt('+ RAU',v(1430,1250),v(400,250),v(125,100),u-d*.24-.35,'#d8f3dc',{rot:.06});
 if(h>0){const q=ease((h-.45)/.3);at(960,v(190,20),pop(h/.35)*v(1,.95),0,()=>{for(const s of[-1,1])at(s*lerp(0,70,q),q*(s>0?60:0),1,s*q*.25,()=>{c.save();c.beginPath();c.rect(s<0?-130:0,-140,130,280);c.clip();box(-115,-105,230,210,14,s>0&&q>0?'#adb5bd':'#ff9f1c',11,2);txt('GIA VỊ',0,8,70,'#fff');c.restore();if(q>0)line([[0,-105],[s*8,-50],[0,0],[s*8,50],[0,105]],INK,9)})});ptxt('BỚT ½',v(1370,1290),v(190,20),v(110,80),h-.6,YEL,{rot:.05})}
 if(u>d*.75)ptxt('NGON HƠN NHIỀU!',960,v(1010,-180),v(110,92),u-d*.76,'#fff')},
mom(t,T,k){const u=t-k[0][0],d=k[0][1];bg('#ffc8dd');floor(880,'#ffafcc');const x=v(640,960),y=v(640,690),b=u>d+.1;shadow(x,y+395,180);man(x,y,1,{eyes:b?'wide':'half',mouth:b?'wave':'frown',noblink:b,brow:.8,rh:[158,-85],lh:[-100,170],front:()=>phone(158,-110,.62,.12)});blob(x+182,y-72,24,27,SKIN,9,42);
 for(let i=0;i<3;i++){const g=(t*1.3+i/3)%1;c.globalAlpha=1-g;c.beginPath();c.arc(x+200,y-130,50+g*90,-1,.5);fs_(null,10,'#fff');c.globalAlpha=1}
 bubble('Mẹ ơi…',v(330,680),v(230,140),v(330,320),140,v(200,190),v(170,190),u-d*.35,{size:80});
 bubble('LẠI MÌ TÔM À?!',v(1340,1120),v(360,-60),v(720,640),v(210,180),v(-400,-60),v(140,260),u-d-.1,{size:v(118,104),bg:RED,col:'#fff'})},
sub(t,T,k){const u=t-k[0][0],d=k[0][1],ck=d*.88,done=u>ck,pay=u-ck-.75;rays(960,640,'#ffca3a','#ffd866',t*.15);const x=960,y=v(700,700);
 at(x,y+(pay>0?-Math.abs(Math.sin(t*8))*30:0),v(1.55,1.75),0,()=>face({eyes:pay>0?'closed':'wide',mouth:done?'grin':'o',noblink:1}));
 const pr=done&&u<ck+.15?.9:1;at(960,v(170,60),pop((u-d*.3)/.35)*pr,0,()=>{box(-330,-90,660,180,50,done?'#8d99ae':'#ff1f3d',12);txt(done?'ĐÃ FOLLOW':'FOLLOW',done?-30:0,10,done?86:104,'#fff',{st:0});if(done)line([[245,5],[265,28],[300,-24]],'#fff',15)});
 const m=io((u-d*.45)/(d*.38));if(u>d*.35&&pay<0)at(lerp(1650,1130,m),lerp(850,v(210,100),m),1.5*pr,0,()=>{c.beginPath();c.moveTo(0,0);c.lineTo(0,80);c.lineTo(20,62);c.lineTo(34,94);c.lineTo(50,86);c.lineTo(36,56);c.lineTo(62,54);c.closePath();fs_('#fff',7)});
 if(pay>0){const e=ease(pay/.35);at(960,lerp(-600,v(400,300),e),v(1,.96),0,()=>{box(-460,-85,920,170,44,'#fff',12);blob(-365,0,54,54,'#ff8fab',9,7);txt('MẸ',-365,6,46,'#fff',{st:0});txt('+500.000đ',-20,-22,84,'#2a9d5b',{st:0});txt('Ăn rau vào nhé con!',5,45,50,INK,{st:0,hand:1});c.beginPath();c.moveTo(370,38);c.bezierCurveTo(290,-20,340,-62,370,-22);c.bezierCurveTo(400,-62,450,-20,370,38);fs_(RED,8)})}}};
const NUM=[['hai mươi nghìn','20.000đ'],['tám mươi mốt gói','81 gói'],['chín mươi sáu tuổi','96 tuổi'],['ba gói','3 gói'],['ba phút','3 phút'],...['mì tôm','mì tôm','vitamin C','nhà vệ sinh','bắt đầu','gia vị','cướp biển','trung bình','năng lượng','thiên tài','biểu tình','mì ăn liền'].map(w=>[w,w.replace(/ /g,'\u00a0')])];
// cover: node render.js cover out.png  (VERTICAL=1 EP=tap2)
function cover(){now=1.3;c.setTransform(1,0,0,1,-VX,-VY);rays(960,900,'#c1121f','#d62839',.1);
 const g=c.createRadialGradient(960,900,100,960,900,900);g.addColorStop(0,'rgba(255,215,90,.6)');g.addColorStop(1,'rgba(255,215,90,0)');c.fillStyle=g;c.fillRect(300,-400,1400,2200);
 pack(540,600,.85,-.3);pack(1395,610,.85,.28,{seed:3});pack(515,900,.75,.2,{seed:5});pack(1415,910,.75,-.18,{seed:9});
 at(960,880,2.05,-.03,()=>{face({eyes:'wide',mouth:'none',bags:1,noblink:1});for(const e of[-56,56])for(const[a,l]of[[.3,17],[2.2,16],[2.9,15],[5.6,16]])line([[e+Math.cos(a)*34,4+Math.sin(a)*38],[e+Math.cos(a+.18)*(36-l),4+Math.sin(a+.18)*(38-l)]],'#ff3b4e',3.2);
  c.beginPath();c.ellipse(0,84,38,27,0,0,P2);fs_('#8a2846',8);for(let i=0;i<6;i++)for(const[q,l]of[[INK,18],['#ffd166',10]]){c.beginPath();c.moveTo(-27+i*11,86);c.quadraticCurveTo(-42+i*17,135,-50+i*20+(i%2)*6,215);fs_(null,l,q)}});
 nbowl(960,1290,2.35);
 at(960,95,1,-.03,()=>txt('CHỈ ĂN',0,0,176,'#fff',{st:42}));at(960,285,1,-.03,()=>txt('MÌ TÔM?',0,0,232,YEL,{st:50}))}
return{SC,NUM,cover,cuts:['sub'],hardStops:true}})()
