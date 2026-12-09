// Makes natural-sounding MP3s for every Arabic text the app can read aloud (fully vowelled, as stored).
// Usage:  npm run audio                       (only creates missing files)
//         npm run audio -- --force            (re-makes everything, e.g. after changing the voice)
//         npm run audio -- --voice=ar-EG-SalmaNeural   (another voice)
//         npm run audio-samples               (3 short sample files per voice, to choose a voice)
// Needs Python 3 (installs the free "edge-tts" package for you). Run it on your own computer: the
// Microsoft voice service is not reachable from every network.
import { readdirSync, readFileSync, writeFileSync, existsSync, mkdirSync, statSync, rmSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { spawnSync, spawn } from 'node:child_process';

const arg = (name) => process.argv.find((a) => a.startsWith(`--${name}=`))?.split('=')[1];
// Jenny (en-US) speaks English only. Arabic voices of the same Microsoft family: ar-SA-ZariyahNeural (woman,
// Saudi), ar-SA-HamedNeural (man), ar-EG-SalmaNeural (woman, Egypt), ar-JO-SanaNeural (woman, Jordan).
const VOICE = arg('voice') || 'ar-SA-ZariyahNeural';
const RATE = '-15%'; // slower, for learners
const root = resolve(import.meta.dirname, '..');
const contentDir = join(root, 'public/content');
const outDir = join(root, 'public/audio');
const force = process.argv.includes('--force');

// --- must stay identical to src/audioKey.ts ---
const normalizeText = (t) => t.replace(/\s+/g, ' ').trim();
function fnv(str, seed) {
  let h = seed >>> 0;
  for (let i = 0; i < str.length; i++) {
    h ^= str.charCodeAt(i);
    h = Math.imul(h, 16777619) >>> 0;
  }
  return h.toString(16).padStart(8, '0');
}
const audioKey = (t) => { const s = normalizeText(t); return fnv(s, 2166136261) + fnv(s, 0x9747b28c); };
// -----------------------------------------------

function* walk(dir) {
  for (const f of readdirSync(dir)) {
    const p = join(dir, f);
    if (statSync(p).isDirectory()) yield* walk(p);
    else if (/^class-\d+\.json$/.test(f)) yield p;
  }
}

// Every text the player reads aloud (keep in step with SubSection.tsx, Quiz.tsx and VocabGames.tsx).
function textsOf(sec) {
  const out = [];
  const ph = (p) => p && p.ar && out.push(p.say || p.ar);
  switch (sec.type) {
    case 'vocabulary': sec.items.forEach(ph); break;
    case 'roleplayDialogue': case 'dialogue': sec.lines.forEach(ph); break;
    case 'grammar': sec.points.forEach((p) => (p.examples || []).forEach(ph)); break;
    case 'quiz': case 'practice': quiz(sec.items, out); break;
    case 'reading': out.push(sec.text.ar); (sec.glossary || []).forEach(ph); quiz(sec.questions || [], out); break;
    case 'listening': sec.items.forEach((i) => { if (i.transcript?.ar) out.push(i.transcript.ar); quiz(i.questions || [], out); }); break;
    case 'speaking': (sec.turns || []).forEach((t) => { ph(t); if (t.modelAnswer) out.push(t.modelAnswer); }); break;
    case 'matching': sec.pairs.forEach((p) => /[؀-ۿ]/.test(p[0]) && out.push(p[0])); break;
  }
  return out;
}
function quiz(items, out) {
  for (const it of items) {
    if (it.kind === 'mcq' && it.question.ar) out.push(it.question.ar);
    if (it.kind === 'trueFalse' && it.statement.ar) out.push(it.statement.ar);
  }
}

mkdirSync(outDir, { recursive: true });
const py = spawnSync('python3', ['-m', 'pip', 'install', '--user', '--quiet', 'edge-tts'], { stdio: 'inherit' });
if (py.status !== 0) { console.error('Could not install edge-tts. Is Python 3 installed?'); process.exit(1); }

if (process.argv.includes('--samples')) {
  const dir = join(root, 'voice-samples');
  mkdirSync(dir, { recursive: true });
  const text = 'السَّلَامُ عَلَيْكُمْ! أَهْلًا وَسَهْلًا. اِسْمِي آنَّا، وَأَنَا مِنْ رُوسِيَا.';
  for (const v of ['ar-SA-ZariyahNeural', 'ar-SA-HamedNeural', 'ar-EG-SalmaNeural', 'ar-JO-SanaNeural']) {
    const r = spawnSync('python3', ['-m', 'edge_tts', '--voice', v, '--rate=-15%', '--text', text, '--write-media', join(dir, `${v}.mp3`)], { stdio: 'inherit' });
    console.log(r.status === 0 ? `made ${v}.mp3` : `failed ${v}`);
  }
  console.log(`Listen to the files in ${dir}, then run: npm run audio -- --voice=<name>`);
  process.exit(0);
}

const hasFile = (k) => existsSync(join(outDir, `${k}.mp3`)) && statSync(join(outDir, `${k}.mp3`)).size > 0;
const clips = new Map();
for (const file of walk(contentDir)) {
  const cls = JSON.parse(readFileSync(file, 'utf8'));
  for (const sec of cls.sections) for (const t of textsOf(sec)) if (t) clips.set(audioKey(t), normalizeText(t));
}
console.log(`${clips.size} texts found in the lessons.`);

const todo = [...clips].filter(([k]) => force || !hasFile(k));
console.log(`${todo.length} new recordings to make with ${VOICE}.`);

function make(key, text) {
  return new Promise((ok, fail) => {
    const p = spawn('python3', ['-m', 'edge_tts', '--voice', VOICE, `--rate=${RATE}`, '--text', text, '--write-media', join(outDir, `${key}.mp3`)], { stdio: ['ignore', 'ignore', 'inherit'] });
    p.on('exit', (c) => {
      if (c === 0 && hasFile(key)) return ok();
      rmSync(join(outDir, `${key}.mp3`), { force: true }); // never keep an empty file
      fail(new Error(`failed: ${text}`));
    });
  });
}

let done = 0;
const queue = [...todo];
await Promise.all(Array.from({ length: 4 }, async () => {
  while (queue.length) {
    const [k, t] = queue.shift();
    try { await make(k, t); } catch (e) { console.error(e.message); }
    if (++done % 10 === 0 || done === todo.length) console.log(`  ${done}/${todo.length}`);
  }
}));

// Only list files that really exist, so the app falls back to the device voice for any that failed.
const manifest = { voice: VOICE, clips: {} };
for (const [k, t] of clips) if (hasFile(k)) manifest.clips[k] = t;
writeFileSync(join(outDir, 'manifest.json'), JSON.stringify(manifest, null, 1));
console.log(`Done. ${Object.keys(manifest.clips).length} of ${clips.size} recordings ready in public/audio.`);
