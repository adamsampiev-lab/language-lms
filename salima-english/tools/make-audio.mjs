// Makes natural-sounding MP3s for every English text the app can read aloud.
// Usage:  npm run audio            (only creates missing files)
//         npm run audio -- --force (re-makes everything, e.g. after changing the voice)
// Needs Python 3 (installs the free "edge-tts" package for you). The voice is set below.
import { readdirSync, readFileSync, writeFileSync, existsSync, mkdirSync, statSync, rmSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { spawnSync, spawn } from 'node:child_process';

const VOICE = 'en-US-JennyNeural';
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

// Every text the player reads aloud (keep in step with SubSection.tsx).
function textsOf(sub) {
  switch (sub.type) {
    case 'vocabulary': return sub.items.map((i) => i.word);
    case 'chant': return [sub.lines.join('. '), ...sub.lines];
    case 'dialogue': return sub.lines.map((l) => l.text);
    case 'language': return sub.points.flatMap((p) => p.examples.map((e) => e.en));
    case 'reading': return sub.paragraphs;
    case 'listening': return [sub.script.join('. ')];
    case 'phonics': return sub.words.map((w) => w.word);
    case 'match': return sub.pairs.map((p) => p.left);
    default: return [];
  }
}

const hasFile = (k) => existsSync(join(outDir, `${k}.mp3`)) && statSync(join(outDir, `${k}.mp3`)).size > 0;
const clips = new Map();
for (const file of walk(contentDir)) {
  const cls = JSON.parse(readFileSync(file, 'utf8'));
  for (const sub of cls.sections) for (const t of textsOf(sub)) clips.set(audioKey(t), normalizeText(t));
}
console.log(`${clips.size} texts found in the lessons.`);

mkdirSync(outDir, { recursive: true });
const py = spawnSync('python3', ['-m', 'pip', 'install', '--user', '--quiet', 'edge-tts'], { stdio: 'inherit' });
if (py.status !== 0) { console.error('Could not install edge-tts. Is Python 3 installed?'); process.exit(1); }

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

// Only list files that really exist, so the app falls back to the robot voice for any that failed.
const manifest = { voice: VOICE, clips: {} };
for (const [k, t] of clips) if (hasFile(k)) manifest.clips[k] = t;
writeFileSync(join(outDir, 'manifest.json'), JSON.stringify(manifest, null, 1));
console.log(`Done. ${Object.keys(manifest.clips).length} of ${clips.size} recordings ready in public/audio.`);
