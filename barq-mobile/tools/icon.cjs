// App icon: brass eight-pointed star with ب on wine. Run from barq-mobile: node tools/icon.cjs
const { chromium } = require('playwright'), fs = require('fs');
const font = fs.readFileSync('node_modules/@fontsource/noto-naskh-arabic/files/noto-naskh-arabic-arabic-700-normal.woff2').toString('base64');
const star = (r) => Array.from({ length: 16 }, (_, i) => { const a = (i * Math.PI) / 8, k = i % 2 ? r * 0.765 : r; return `${50 + Math.cos(a) * k},${50 + Math.sin(a) * k}`; }).join(' ');
(async () => {
  const b = await chromium.launch();
  for (const size of [192, 512]) {
    const p = await b.newPage({ viewport: { width: size, height: size } });
    await p.setContent(`<style>@font-face{font-family:N;src:url(data:font/woff2;base64,${font})}body{margin:0}</style><svg width="${size}" height="${size}" viewBox="0 0 100 100" style="display:block"><rect width="100" height="100" fill="#3A1726"/><polygon points="${star(39)}" fill="#C89B5E"/><polygon points="${star(34)}" fill="none" stroke="#3A1726" stroke-width="1.4"/><text x="50" y="56" font-family="N" font-size="42" text-anchor="middle" fill="#3A1726">ب</text></svg>`);
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    await p.screenshot({ path: `public/icons/icon-${size}.png` });
  }
  await b.close();
})();
