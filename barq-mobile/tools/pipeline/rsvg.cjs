// Render /tmp/ill/out/*.svg to PNG (with Noto Naskh Arabic for text) -> /tmp/ill/png
const { chromium } = require('playwright'); const fs=require('fs'); const path=require('path');
const font='/home/user/language-lms/arabiyya-mobile/node_modules/@fontsource/noto-naskh-arabic/files/noto-naskh-arabic-arabic-700-normal.woff2';
const ruqaa='/home/user/language-lms/arabiyya-mobile/node_modules/@fontsource/aref-ruqaa/files/aref-ruqaa-arabic-700-normal.woff2';
const src=process.argv[2]||'/tmp/ill/out', dst=process.argv[3]||'/tmp/ill/png'; fs.mkdirSync(dst,{recursive:true});
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:640,height:480}});
for(const f of fs.readdirSync(src).filter(f=>f.endsWith('.svg'))){
 const svg=fs.readFileSync(path.join(src,f),'utf8');
 await p.setContent(`<style>@font-face{font-family:'Noto Naskh Arabic';font-weight:700;src:url(data:font/woff2;base64,${fs.readFileSync(font).toString('base64')})}@font-face{font-family:'Aref Ruqaa';font-weight:700;src:url(data:font/woff2;base64,${fs.readFileSync(ruqaa).toString('base64')})}body{margin:0}</style>${svg}`);
 await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(300);
 await p.screenshot({path:path.join(dst,f.replace('.svg','.png'))});}
await b.close();})();
