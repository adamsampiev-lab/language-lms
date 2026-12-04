// Seed a tutor's Firebase project with the lesson files in assets/content.
//
// What it does
//   * units   -> Firestore units/{id}      { level, unit, json }
//   * lessons -> Firestore lessons/{id}    { level, unit, lesson, published, updatedAt, json }
//   * lessons -> Firestore lessonCards/{id} { unit, lesson, published, json }  (title etc., no content)
//   * cast    -> Firestore settings/cast   { json }
//   * --trial-days N / --no-require-account -> settings/app { requireAccount, freeTrialDays }
//   * With --media-root: listening tracks that still point at a file on
//     the PC ("audioFile" / "image") are uploaded to Storage, and the lesson
//     gets "audioUrl" / "imageUrl" so the app can play/show them.
//
// Safe by default: documents that already exist are SKIPPED, so edits the
// tutor made in the app are never overwritten. Use --overwrite to replace.
//
// Setup (once, on your PC):
//   cd tool && npm install
//   gcloud auth application-default login      (Google account that owns the project)
//
// Run:
//   node seed_firestore.mjs --project <firebase-project-id> \
//        [--bucket <bucket, default <project>.firebasestorage.app>] \
//        [--content ../assets/content] [--media-root "D:\AI App Development\Turkish Language App_Version 2"] \
//        [--with-images] [--overwrite] [--dry-run] [--trial-days 7] [--no-require-account]

import { readFile, stat } from 'node:fs/promises';
import { randomUUID } from 'node:crypto';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { initializeApp, applicationDefault } from 'firebase-admin/app';
import { getFirestore, FieldValue } from 'firebase-admin/firestore';
import { getStorage } from 'firebase-admin/storage';

// ---- arguments
const args = process.argv.slice(2);
const opt = (name, def) => {
  const i = args.indexOf(`--${name}`);
  return i >= 0 && args[i + 1] && !args[i + 1].startsWith('--') ? args[i + 1] : def;
};
const flag = (name) => args.includes(`--${name}`);

const project = opt('project');
if (!project) {
  console.error('Missing --project <firebase-project-id>');
  process.exit(1);
}
const bucketName = opt('bucket', `${project}.firebasestorage.app`);
const contentDir = path.resolve(opt('content', path.join(path.dirname(fileURLToPath(import.meta.url)), '..', 'assets', 'content')));
const mediaRoot = opt('media-root');
const overwrite = flag('overwrite');
const dryRun = flag('dry-run');
// Pictures next to listening tracks are uploaded only with --with-images.
const withImages = flag('with-images');
const trialDays = Number(opt('trial-days', '7'));
const requireAccount = !flag('no-require-account');

initializeApp({ credential: applicationDefault(), projectId: project, storageBucket: bucketName });
const db = getFirestore();
const bucket = getStorage().bucket();

// tool/media-map.json: neutral names used in the lessons -> real files under --media-root
const mediaMap = await readFile(path.join(path.dirname(fileURLToPath(import.meta.url)), 'media-map.json'), 'utf8').then(JSON.parse).catch(() => ({}));

const readJson = async (rel) => JSON.parse(await readFile(path.join(contentDir, rel), 'utf8'));
const exists = async (p) => !!(await stat(p).catch(() => null));

const contentTypes = { '.mp3': 'audio/mpeg', '.m4a': 'audio/mp4', '.wav': 'audio/wav', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.png': 'image/png', '.webp': 'image/webp' };

/** Uploads a local file and returns a permanent download URL. */
async function uploadFile(localPath, dest) {
  const token = randomUUID();
  const ext = path.extname(localPath).toLowerCase();
  if (dryRun) return `https://example.invalid/${dest}`;
  await bucket.upload(localPath, {
    destination: dest,
    metadata: { contentType: contentTypes[ext] ?? 'application/octet-stream', metadata: { firebaseStorageDownloadTokens: token } },
  });
  return `https://firebasestorage.googleapis.com/v0/b/${bucket.name}/o/${encodeURIComponent(dest)}?alt=media&token=${token}`;
}

/** Uploads PC-side media referenced by listening items. */
async function attachMedia(lesson) {
  if (!mediaRoot) return 0;
  let n = 0;
  for (const section of lesson.sections ?? []) {
    if (section.type !== 'listening') continue;
    for (const item of section.items ?? []) {
      const pairs = withImages ? [['audioFile', 'audioUrl'], ['image', 'imageUrl']] : [['audioFile', 'audioUrl']];
      for (const [src, dst] of pairs) {
        if (!item[src] || item[dst]) continue;
        // Paths in the content use / or \ relative to the tutor folder.
        const local = path.join(mediaRoot, ...String(mediaMap[item[src]] ?? item[src]).split(/[\\/]/));
        if (!(await exists(local))) {
          console.warn(`  ! missing file: ${local}`);
          continue;
        }
        const safe = path.basename(local).replace(/[^A-Za-z0-9._-]/g, '_');
        item[dst] = await uploadFile(local, `media/${lesson.id}/${safe}`);
        n++;
      }
    }
  }
  return n;
}

async function put(ref, data, label) {
  const snap = await ref.get();
  if (snap.exists && !overwrite) {
    console.log(`  = ${label} exists, skipped (use --overwrite to replace)`);
    return false;
  }
  if (!dryRun) await ref.set(data);
  console.log(`  + ${label}${dryRun ? ' (dry run)' : ''}`);
  return true;
}

// ---- main
const index = await readJson('index.json');
console.log(`Project ${project}, content ${contentDir}${mediaRoot ? `, media ${mediaRoot}` : ''}`);

for (const rel of index.units ?? []) {
  const u = await readJson(rel);
  await put(db.doc(`units/${u.id}`), { level: u.level, unit: u.unit, json: JSON.stringify(u) }, `unit ${u.id}`);
}

for (const rel of index.lessons ?? []) {
  const l = await readJson(rel);
  const ref = db.doc(`lessons/${l.id}`);
  if ((await ref.get()).exists && !overwrite) {
    console.log(`  = lesson ${l.id} exists, skipped`);
    continue;
  }
  const uploaded = await attachMedia(l);
  if (uploaded) console.log(`    uploaded ${uploaded} media file(s) for ${l.id}`);
  const wrote = await put(ref, {
    level: l.level,
    unit: l.unit,
    lesson: l.lesson,
    published: l.published ?? true,
    updatedAt: FieldValue.serverTimestamp(),
    json: JSON.stringify(l),
  }, `lesson ${l.id}`);
  if (wrote && !dryRun) {
    // Light copy for lesson lists: everything but the content.
    const { handouts, words, ...card } = l;
    card.sections = (l.sections ?? []).map((s) => ({ type: s.type, title: s.title, visibility: s.visibility }));
    await db.doc(`lessonCards/${l.id}`).set({ unit: l.unit, lesson: l.lesson, published: l.published ?? true, json: JSON.stringify(card) });
  }
}

if (index.cast) {
  const c = await readJson(index.cast);
  await put(db.doc('settings/cast'), { json: JSON.stringify(c) }, 'cast');
}

if (!dryRun) await db.doc('settings/app').set({ requireAccount, freeTrialDays: trialDays }, { merge: true });
console.log(`  settings/app: requireAccount=${requireAccount}, freeTrialDays=${trialDays}`);

console.log('Done.');
