// One lesson or unit of the app as a single HTML file, to show it before it is published.
//   DRAFTS=1 python3 content-src/build.py && node tools/sample.mjs b1u01/0 /tmp/sample "Title"
//   node tools/sample.mjs b2u01 /tmp/sample "Title"
//   node tools/sample.mjs b1u01 /tmp/demo "Sharh" home     opens on the home page (demo for a buyer)
// Demo data only (VITE_DEMO), no server. Everything else in the course is shown as "soon".
import { build } from 'vite';
import react from '@vitejs/plugin-react';
import fs from 'node:fs';
import path from 'node:path';

const [what, out, title, open] = process.argv.slice(2);
const [unit, lesson] = what.split('/');
const pub = path.resolve('public');
const json = (p) => JSON.parse(fs.readFileSync(path.join(pub, p), 'utf8'));
const bookOf = (u) => u.slice(0, u.indexOf('u'));
const own = json(`content/${bookOf(unit)}/${unit}.json`);
if (lesson !== undefined) own.lessons = own.lessons.filter((l) => l.n === Number(lesson));
const index = json('content/index.json');
for (const u of index.units) {
  u.ready = u.id === unit;
  u.lessons = u.ready ? u.lessons.filter((l) => own.lessons.some((x) => x.n === l.n)) : [];
}
const forms = json('content/forms.json');
const files = {
  'content/index.json': index,
  'content/words.json': json('content/words.json').filter((w) => w.unit === unit),
  'content/forms.json': { ...forms, items: forms.items.filter((f) => f.unit === unit) },
  [`content/${bookOf(unit)}/${unit}.json`]: own,
};
// pictures the lesson names, by the same rules as imgUrl() in src/content.ts
const img = {};
const names = [...JSON.stringify(own).matchAll(/"img":"([^"]+)"/g)].map((m) => m[1]);
for (const name of new Set([...names, 'b1:p28_0'])) {
  const other = /^(b\d+):(.+)$/.exec(name);
  const id = other ? other[2] : name;
  const home = other ? `${other[1]}u01` : unit;
  const m = /^u(\d+)_/.exec(id);
  const u = m ? `${bookOf(home)}u${m[1].padStart(2, '0')}` : home;
  const p = `img/${bookOf(u)}/${u}/${id}.svg`;
  img[p] = 'data:image/svg+xml;base64,' + fs.readFileSync(path.join(pub, p)).toString('base64');
}
// recordings that exist already
const audio = {};
const manifest = json('audio/manifest.json');
const { audioKey } = await import('./sample-key.mjs');
// a dialogue line has a recording of its own per speaker
const speakers = new Set([...JSON.stringify(own).matchAll(/"s":"([^"]+)"/g)].map((m) => m[1]));
JSON.stringify(own, (_, v) => {
  if (typeof v === 'string') for (const s of speakers) if (manifest[audioKey(v, s)]) audio[audioKey(v, s)] = 1;
  if (typeof v === 'string' && manifest[audioKey(v)]) audio[audioKey(v)] = 1;
  return v;
});
files['audio/manifest.json'] = Object.fromEntries(Object.keys(audio).map((k) => [k, manifest[k]]));
for (const k of Object.keys(audio)) audio[k] = 'data:audio/mpeg;base64,' + fs.readFileSync(path.join(pub, `audio/${k}.mp3`)).toString('base64');

const r = await build({
  configFile: false,
  logLevel: 'error',
  base: './',
  publicDir: false,
  define: { __BUILD__: '"sample"', 'import.meta.env.VITE_DEMO': '"1"', 'import.meta.env.VITE_LOCKS': '"0"' },
  plugins: [
    react(),
    { name: 'woff2-only', enforce: 'pre', transform: (c, id) => (/@fontsource.*\.css/.test(id) ? { code: c.replace(/,\s*url\([^)]*\.woff\) format\(['"]woff['"]\)/g, ''), map: null } : null) },
    { name: 'no-pwa', enforce: 'pre', resolveId: (id) => (id === 'virtual:pwa-register' ? '\0pwa' : null), load: (id) => (id === '\0pwa' ? 'export const registerSW = () => () => {};' : null) },
    {
      name: 'inline',
      enforce: 'pre',
      transform(c, id) {
        if (id.endsWith('/src/content.ts')) return { code: c.replace('return `img/', 'return (window as any).__S.img[`img/${u.slice(0, u.indexOf(\'u\'))}/${u}/${img}.svg`] ?? `img/'), map: null };
        if (id.endsWith('/src/audio.ts')) return { code: c.replace('=> `audio/${key}.mp3', '=> (window as any).__S.audio[key] ?? `audio/${key}.mp3'), map: null };
      },
    },
  ],
  build: { write: false, target: 'es2020', assetsInlineLimit: 1e8, cssCodeSplit: false, modulePreload: false, rolldownOptions: { output: { codeSplitting: false } } },
});
const o = r.output;
const js = o.find((x) => x.type === 'chunk').code.replace(/<\/script/g, '<\\/script');
const css = o.filter((x) => x.fileName.endsWith('.css')).map((x) => x.source).join('\n');
const data = JSON.stringify({ files, img, audio }).replace(/</g, '\\u003c');
const start = open === 'home' ? '#/' : lesson === undefined ? `#/unit/${unit}` : `#/lesson/${unit}/${lesson}`;
fs.mkdirSync(out, { recursive: true });
fs.writeFileSync(
  path.join(out, 'index.html'),
  `<!doctype html>
<html lang="ru"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>${title}</title>
<meta name="claude:search" content="A sample of an Arabic course app: ${title}. Letters, words, dialogues, exercises and reading with vowel marks, pictures and an interface in Russian, English and Arabic.">
<style>html,body{background:#0b0b0b}</style><style>${css.replace(/<\/style/g, '')}</style>
<script>window.__S=${data};
if(!location.hash||location.hash==='#/')history.replaceState(null,'','${start}');
try{if(!localStorage['sharh.v1'])localStorage['sharh.v1']=JSON.stringify({settings:{lang:'ru'}})}catch(e){}
{const f=window.fetch;window.fetch=(u,o)=>{const k=String(u).split('?')[0];return __S.files[k]?Promise.resolve(new Response(JSON.stringify(__S.files[k]),{headers:{'Content-Type':'application/json'}})):f(u,o)}}</script>
</head><body><div id="root"></div><script type="module">${js}</script></body></html>`,
);
console.log(path.join(out, 'index.html'), Math.round(fs.statSync(path.join(out, 'index.html')).size / 1024), 'KB,', Object.keys(img).length, 'pictures,', Object.keys(audio).length, 'recordings');
