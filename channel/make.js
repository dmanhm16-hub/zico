// node make.js  -> logo.png (800x800), watermark.png (150x150), banner.jpg (2560x1440). Dùng lại nhân vật ở ../long-sleep
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),R=path.resolve('..');
const srv=require('http').createServer((q,r)=>{const f=path.join(R,decodeURI(q.url));if(!f.startsWith(R)||!fs.existsSync(f)){r.writeHead(404);return r.end()}r.writeHead(200,{'Content-Type':{'.html':'text/html','.js':'text/javascript','.css':'text/css','.jpg':'image/jpeg','.png':'image/png','.woff2':'font/woff2'}[path.extname(f)]});r.end(fs.readFileSync(f))}).listen(8124,'127.0.0.1');
(async()=>{const b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>{console.error(e.message);process.exit(1)});await p.goto('http://127.0.0.1:8124/long-sleep/index.html');
const out=await p.evaluate(async()=>{await Promise.all(['DelaJ','DelaL','MpJ','MpL'].map(f=>document.fonts.load('40px '+f,'あA')));
 const ld=async u=>{const m=new Image();m.src=u;await m.decode();return createImageBitmap(m)};IM.sheep=await ld('assets/sheep.png');IM.owl=await ld('assets/owl.png');const BG=await ld('/channel/banner-bg.jpg');
 const mk=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;G=c.getContext('2d');G.imageSmoothingQuality='high';return c};
 const star=(x,y,r,a=1)=>al(a,()=>{G.fillStyle='#fff6d0';G.beginPath();G.moveTo(x,y-r);G.quadraticCurveTo(x,y,x+r,y);G.quadraticCurveTo(x,y,x,y+r);G.quadraticCurveTo(x,y,x-r,y);G.quadraticCurveTo(x,y,x,y-r);G.fill()});
 // ---- LOGO
 const L=mk(800,800);let q=G.createLinearGradient(0,0,0,800);q.addColorStop(0,'#1b1550');q.addColorStop(1,'#5a45c8');G.fillStyle=q;G.fillRect(0,0,800,800);
 glow(400,430,470,'#ffe27a',.75);ci(400,430,340,'#ffd84a');ci(255,300,34,'rgba(240,180,40,.55)');ci(585,640,46,'rgba(240,180,40,.5)');ci(215,560,24,'rgba(240,180,40,.5)');
 [[95,250,24],[700,300,22],[140,640,18],[690,600,20],[260,70,16],[560,52,14]].forEach(s=>star(...s));
 // viền trắng dày quanh cú để nổi ở cỡ nhỏ
 const o=document.createElement('canvas');o.width=o.height=800;const G0=G;G=o.getContext('2d');owl(400,1200,1.2,.5,0,'');G=G0;
 const w=document.createElement('canvas');w.width=w.height=800;const g2=w.getContext('2d');for(let i=0;i<48;i++)g2.drawImage(o,Math.cos(i/48*6.283)*13,Math.sin(i/48*6.283)*13);g2.globalCompositeOperation='source-in';g2.fillStyle='#fff';g2.fillRect(0,0,800,800);G.drawImage(w,0,0);G.drawImage(o,0,0);ci(400,400,383,null,'#1b1550',50);ci(400,400,379,null,'#ffd84a',20);
 // ---- WATERMARK
 const wm=mk(150,150);G.beginPath();G.arc(75,75,75,0,7);G.clip();G.drawImage(L,0,0,150,150);
 // ---- BANNER  (vùng an toàn: x 507–2053, y 508–931)
 const B=mk(2560,1440);G.drawImage(BG,0,-12,2560,1463);
 q=G.createRadialGradient(1280,700,150,1280,700,1000);q.addColorStop(0,'rgba(12,8,50,.62)');q.addColorStop(1,'rgba(12,8,50,0)');G.fillStyle=q;G.fillRect(0,0,2560,1440);
 const hy=x=>905+Math.pow((x-1280)/1280,2)*85+Math.sin(x*.006)*7;G.beginPath();G.moveTo(0,1440);for(let x=0;x<=2560;x+=8)G.lineTo(x,hy(x));G.lineTo(2560,1440);G.closePath();q=G.createLinearGradient(0,880,0,1440);q.addColorStop(0,'#2f6b3c');q.addColorStop(.16,'#1b4636');q.addColorStop(1,'#0b1230');G.fillStyle=q;G.fill();
 for(let i=0;i<1500;i++){const x=rnd(i)*2560,k=rnd(i+3000),y=hy(x)+k*k*420,h=14+rnd(i+6000)*24,d=(rnd(i+9000)-.5)*16;G.strokeStyle=`rgba(${120-k*80|0},${190-k*110|0},${100-k*20|0},${.75-k*.5})`;G.lineWidth=2.4;G.beginPath();G.moveTo(x,y+4);G.quadraticCurveTo(x,y-h*.6,x+d,y-h);G.stroke()}
 G.save();G.globalCompositeOperation='lighter';for(let i=0;i<60;i++)glow(rnd(i+40)*2560,840+rnd(i+80)*500,10+rnd(i)*16,'#e6ff8a',.35+.5*rnd(i+7));G.restore();
 for(const x of[690,1880]){G.save();G.globalAlpha=.35;el(x,918,130,16,'#04122a');G.restore()}
 sheep(690,924,.375,.8,.0,'happy',-9);owl(1880,922,.375,.5,.5,'');
 const T=(s,x,y,z,c,sp)=>{tx(s,x,y,z,{f:D,c:'#fff',s1:'#fff',w1:z*.34});tx(s,x,y,z,{f:D,c,s1:C.ink,w1:z*.21})};
 at(1285,665,1,-.025,()=>{G.font=`176px ${D}`;const a='なる',b='ホー',wa=G.measureText(a).width,wb=G.measureText(b).width,t=wa+wb;tx(a+b,0,0,176,{f:D,s1:'#fff',w1:58});tx(a+b,0,0,176,{f:D,s1:C.ink,w1:36});G.textAlign='left';G.fillStyle='#fff';G.fillText(a,-t/2,0);G.fillStyle=C.yel;G.fillText(b,-t/2+wa,0)});
 rr(1025,768,520,84,42,C.yel,C.ink,7);tx('研 究 所',1285,812,58,{f:D,c:C.ink});tx('眠れない夜の、ふしぎと科学',1285,890,38,{w1:11});
 // bong bóng "ホー!"
 at(1712,585,1,-.08,()=>{G.beginPath();G.ellipse(0,0,92,52,0,0,7);fs('#fff',C.ink,6);G.beginPath();G.moveTo(38,42);G.lineTo(72,78);G.lineTo(66,30);G.closePath();G.fillStyle='#fff';G.fill();ln([[36,46],[72,78],[67,33]],C.ink,6);tx('ホー！',4,3,48,{f:D,c:C.ink})});
 // ---- bản xem thử
 const V=mk(1600,1130);G.fillStyle='#fff';G.fillRect(0,0,1600,1130);tx('TV',30,30,26,{a:'left',c:'#444'});G.drawImage(B,30,55,900,506);G.strokeStyle='#ff4458';G.lineWidth=2;G.strokeRect(30+507*.3516,55+508*.3516,1546*.3516,423*.3516);
 tx('Máy tính',30,600,26,{a:'left',c:'#444'});G.drawImage(B,0,508,2560,423,30,625,1540,254);tx('Điện thoại',30,915,26,{a:'left',c:'#444'});G.drawImage(B,507,508,1546,423,30,940,600,164);
 let x=1010;for(const s of[300,98,48,28]){G.save();G.beginPath();G.arc(x+s/2,300,s/2,0,7);G.clip();G.drawImage(L,x,300-s/2,s,s);G.restore();x+=s+28}
 return{logo:L.toDataURL('image/png'),watermark:wm.toDataURL('image/png'),banner:B.toDataURL('image/jpeg',.93),preview:V.toDataURL('image/jpeg',.92)}});
for(const[k,v]of Object.entries(out))fs.writeFileSync(k+(v.startsWith('data:image/png')?'.png':'.jpg'),Buffer.from(v.split(',')[1],'base64'));await b.close();srv.close()})();
