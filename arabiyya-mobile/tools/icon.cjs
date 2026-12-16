const { chromium } = require('playwright');
const font = '/home/user/language-lms/arabiyya-mobile/node_modules/@fontsource/noto-naskh-arabic/files/noto-naskh-arabic-arabic-700-normal.woff2';
(async () => {
const b = await chromium.launch();
for (const size of [192, 512]) {
  const p = await b.newPage({ viewport: { width: size, height: size } });
  await p.setContent(`<style>@font-face{font-family:N;src:url(file://${font})}
  body{margin:0}div{width:${size}px;height:${size}px;background:linear-gradient(140deg,#0f5e57,#1d7f73);display:grid;place-items:center;color:#fff;font:700 ${size*0.6}px/1 N}
  span{transform:translateY(-${size*0.16}px)}</style><div><span>ي</span></div>`);
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
  await p.screenshot({ path: 'public/icons/icon-' + size + '.png' });
}
await b.close();
})();
