// App icon: the calligraphic ش in gold on dark green over the star of the background. node tools/icon.cjs
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
const root = path.resolve(__dirname, '..');
const font = fs.readFileSync(path.join(root, 'node_modules/@fontsource/aref-ruqaa/files/aref-ruqaa-arabic-700-normal.woff2')).toString('base64');
const star = (r) => Array.from({ length: 16 }, (_, j) => { const g = (j * Math.PI) / 8, q = j % 2 ? r * 0.765 : r; return `${j ? 'L' : 'M'}${50 + q * Math.cos(g)} ${50 + q * Math.sin(g)}`; }).join('') + 'Z';
const html = (s) => `<style>@font-face{font-family:R;src:url(data:font/woff2;base64,${font})}body{margin:0}
.i{width:${s}px;height:${s}px;position:relative;overflow:hidden;background:radial-gradient(70% 70% at 15% 10%,#5d9183,transparent 75%),radial-gradient(70% 70% at 95% 95%,#8a6a86,transparent 75%),#22424a}
svg{position:absolute;inset:0;fill:none;stroke:#ffffff3d;stroke-width:.9}b{position:absolute;inset:0;display:grid;place-items:center;font:700 ${s * 0.56}px/1 R;color:#f3e6c6;padding-bottom:${s * 0.1}px;box-sizing:border-box}</style>
<div class="i"><svg viewBox="0 0 100 100">${[46, 36].map((r) => [0, 22.5].map((a) => `<path d="${star(r)}" transform="rotate(${a} 50 50)"/>`).join('')).join('')}</svg><b>ش</b></div>`;
(async () => {
  const b = await chromium.launch();
  for (const s of [192, 512]) {
    const p = await b.newPage({ viewport: { width: s, height: s } });
    await p.setContent(html(s));
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(200);
    await p.screenshot({ path: path.join(root, `public/icons/icon-${s}.png`) });
  }
  await b.close();
})();
