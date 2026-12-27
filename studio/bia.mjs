// Ghép chữ lên ảnh nền bìa: node bia.mjs nen.jpg ra.png [dx]   (1080x1920; lưới hồ sơ TikTok cắt giữa 3:4 = y 240..1680)
import { createRequire } from 'module'; import fs from 'fs'; const { chromium }=createRequire(import.meta.url)('playwright');
const [nen,ra,khung]=process.argv.slice(2),b=(f)=>fs.readFileSync(f).toString('base64'),F='node_modules/@fontsource/barlow-condensed/files/barlow-condensed-';
const ff=(n,r)=>`@font-face{font-family:B;font-weight:800;src:url(data:font/woff2;base64,${b(F+n+'-800-normal.woff2')});unicode-range:${r}}`;
const html=`<style>${ff('vietnamese','U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9')}${ff('latin','U+0000-00FF,U+2000-206F')}
*{margin:0}body{width:1080px;height:1920px;position:relative;overflow:hidden;background:url(data:image/jpeg;base64,${b(nen)}) center/cover;font:800 100px B;text-align:center;text-transform:uppercase}
.o{position:absolute;inset:0;background:linear-gradient(180deg,rgba(2,6,20,.35) 0,rgba(2,6,20,0) 50%,rgba(2,6,20,0) 78%,rgba(2,6,20,.55) 100%)}
.t{position:absolute;left:0;right:0;paint-order:stroke fill;-webkit-text-stroke:22px #060a18;filter:drop-shadow(0 10px 14px rgba(0,0,0,.6))}
.a{top:262px;font-size:262px;line-height:262px;color:#ffd23f;letter-spacing:-2px}.b{top:516px;font-size:136px;line-height:146px;color:#fff;-webkit-text-stroke-width:18px}
.k{position:absolute;left:0;right:0;top:0;height:240px;background:rgba(255,0,0,.35)}.l{top:1680px}</style><div class=o></div><div class="t a">Con đò</div><div class="t b">không người lái</div>${khung?'<div class=k></div><div class="k l"></div>':''}`;
const br=await chromium.launch(),p=await br.newPage({viewport:{width:1080,height:1920}}); await p.setContent(html); await p.evaluate(()=>document.fonts.ready); await p.screenshot({path:ra}); await br.close();
