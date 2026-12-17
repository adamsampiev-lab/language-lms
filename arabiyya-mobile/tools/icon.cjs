const { chromium } = require('playwright');
const font = '/home/user/language-lms/arabiyya-mobile/node_modules/@fontsource/noto-naskh-arabic/files/noto-naskh-arabic-arabic-700-normal.woff2';
(async () => {
const b = await chromium.launch();
for (const size of [192, 512]) {
  const p = await b.newPage({ viewport: { width: size, height: size } });
  const r=size*0.035;
  await p.setContent(`<style>@font-face{font-family:N;src:url(file://${font})}
  body{margin:0}.bg{width:${size}px;height:${size}px;background:#0B0B0B;display:grid;place-items:center}
  .c{width:${size*0.84}px;height:${size*0.84}px;border-radius:50%;border:${r}px solid #D4A437;box-shadow:inset 0 0 0 ${r*1.2}px #0B0B0B, inset 0 0 0 ${r*1.6}px #D4A437;display:grid;place-items:center;box-sizing:border-box;color:#D4A437;font:700 ${size*0.5}px/1 N}
  span{transform:translateY(-${size*0.12}px)}</style><div class="bg"><div class="c"><span>ي</span></div></div>`);
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
  await p.screenshot({ path: 'public/icons/icon-' + size + '.png' });
}
await b.close();
})();
