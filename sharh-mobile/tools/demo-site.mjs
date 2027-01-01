// The demo for a client as a normal web site (GitHub Pages or any static host): demo data only, no
// server, one unit open and the rest shown as «Скоро».
//   node tools/demo-site.mjs b1u01 ../docs/sharh
import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { audioKey } from './sample-key.mjs';

const [unit, out] = process.argv.slice(2);
if (!unit || !out) throw new Error('node tools/demo-site.mjs <unit> <folder>');
const book = unit.slice(0, unit.indexOf('u'));
const dir = path.resolve(out);
execFileSync('npx', ['vite', 'build', '--outDir', dir, '--emptyOutDir', '--logLevel', 'error'], { stdio: 'inherit', env: { ...process.env, VITE_DEMO: '1' } });

const json = (p) => JSON.parse(fs.readFileSync(path.resolve('public', p), 'utf8'));
const put = (p, d) => (fs.mkdirSync(path.dirname(path.join(dir, p)), { recursive: true }), fs.writeFileSync(path.join(dir, p), JSON.stringify(d)));
const copy = (p) => (fs.mkdirSync(path.dirname(path.join(dir, p)), { recursive: true }), fs.copyFileSync(path.resolve('public', p), path.join(dir, p)));
for (const p of ['content', 'img', 'audio']) fs.rmSync(path.join(dir, p), { recursive: true, force: true });

const own = json(`content/${book}/${unit}.json`);
const index = json('content/index.json');
for (const u of index.units) {
  u.ready = u.id === unit;
  if (!u.ready) u.lessons = [];
}
const forms = json('content/forms.json');
put('content/index.json', index);
put('content/words.json', json('content/words.json').filter((w) => w.unit === unit));
put('content/forms.json', { ...forms, items: forms.items.filter((f) => f.unit === unit) });
put(`content/${book}/${unit}.json`, own);

// pictures the unit names, by the same rules as imgUrl() in src/content.ts
for (const name of new Set([...JSON.stringify(own).matchAll(/"img":"([^"]+)"/g)].map((m) => m[1]))) {
  const other = /^(b\d+):(.+)$/.exec(name);
  const id = other ? other[2] : name;
  const home = other ? `${other[1]}u01` : unit;
  const m = /^u(\d+)_/.exec(id);
  const b = home.slice(0, home.indexOf('u'));
  copy(`img/${b}/${m ? `${b}u${m[1].padStart(2, '0')}` : home}/${id}.svg`);
}
// recordings of the unit, by the same rule as tools/sample.mjs, and of its words and forms
const manifest = json('audio/manifest.json');
const said = {};
const speakers = new Set([...JSON.stringify(own).matchAll(/"s":"([^"]+)"/g)].map((m) => m[1]));
const take = (v, s) => {
  const k = audioKey(v, s);
  if (manifest[k]) said[k] = manifest[k];
};
const walk = (d, who) =>
  JSON.stringify(d, (_, v) => {
    if (typeof v === 'string') (take(v), who.forEach((s) => take(v, s)));
    return v;
  });
walk(own, [...speakers]);
for (const f of ['words', 'forms']) walk(JSON.parse(fs.readFileSync(path.join(dir, `content/${f}.json`), 'utf8')), []);
for (const f of forms.items.filter((x) => x.unit === unit)) for (const t of f.tables) JSON.stringify(t, (_, v) => (Array.isArray(v) && v.every((c) => Array.isArray(c) && typeof c[1] === 'string') && take(v.map((c) => c[1]).join('').trim()), v));
put('audio/manifest.json', said);
for (const k of Object.keys(said)) copy(`audio/${k}.mp3`);

// a private showing: search engines stay out
const page = path.join(dir, 'index.html');
fs.writeFileSync(page, fs.readFileSync(page, 'utf8').replace('<meta charset="UTF-8" />', '<meta charset="UTF-8" />\n    <meta name="robots" content="noindex, nofollow" />'));
console.log(dir, Object.keys(said).length, 'recordings');
