// Audio: plays our own recording (public/audio/<key>.mp3, listed in public/audio/manifest.json).
// Without a recording nothing plays (the button shows "audio soon"); the device voice is never used.
import { stripMarks } from './script';

/** File key for an Arabic text: same text → same file. Punctuation is ignored, vowel marks are not
 *  (حالُكَ and حالُكِ sound different). Must match audio_key() in tools/tts/make_list.py. */
const norm = (x: string) => x.replace(/[^\u0621-\u065f\u0670 0-9]/g, '').replace(/\s+/g, ' ').trim();
/** who = the speaker in a dialogue: the same words said by Khalid and by Khawla are two files. */
export function audioKey(ar: string, who?: string): string {
  const s = norm(ar) + (who ? '|' + norm(who) : '');
  let h = 2166136261;
  for (const c of s) h = Math.imul(h ^ c.codePointAt(0)!, 16777619);
  return (h >>> 0).toString(36);
}

// manifest.json = {key: tag}; the tag (part of the file's hash) goes into the URL, so a re-voiced
// recording is fetched fresh instead of coming from an old cache. Older builds used a plain list.
let manifest: Map<string, string> | null = null;
const BUILD = typeof __BUILD__ === 'string' ? __BUILD__ : '';
const manifestReady = fetch(`audio/manifest.json?b=${BUILD}`, { cache: 'no-cache' })
  .then((r) => (r.ok ? r.json() : []))
  .then((m: string[] | Record<string, string>) =>
    (manifest = new Map(Array.isArray(m) ? m.map((k) => [k, BUILD] as [string, string]) : Object.entries(m))))
  .catch(() => (manifest = new Map()));
// Recordings cached by older builds under one name for every version: drop them once.
if ('caches' in window) caches.delete('media').catch(() => {});

let arVoice: SpeechSynthesisVoice | null | undefined;
function findVoice(): SpeechSynthesisVoice | null {
  if (!('speechSynthesis' in window)) return null;
  const vs = speechSynthesis.getVoices();
  return vs.find((v) => v.lang.toLowerCase().startsWith('ar')) ?? null;
}
if ('speechSynthesis' in window) {
  arVoice = findVoice();
  speechSynthesis.onvoiceschanged = () => (arVoice = findVoice());
}

export type AudioSource = 'file' | 'synth' | 'none';
/** The file for this text: the speaker's own recording first, else the plain one. */
const fileKey = (ar: string, who?: string) =>
  who && manifest?.has(audioKey(ar, who)) ? audioKey(ar, who) : manifest?.has(audioKey(ar)) ? audioKey(ar) : null;
export async function sourceFor(ar: string, who?: string): Promise<AudioSource> {
  await manifestReady;
  // Only our own recordings: the device's synthetic voice is never used (owner's rule).
  return fileKey(ar, who) ? 'file' : 'none';
}

// Demo builds (VITE_AUDIO_PACK=1) keep the recordings in 36 JSON packs of data URLs, one per last
// letter of the key (file-count limit of the preview host); a pack loads the first time it is needed.
const packs: Record<string, Promise<Record<string, string>>> = {};
const fileUrl = async (key: string) => {
  const url = `audio/${key}.mp3?v=${manifest?.get(key) ?? BUILD}`;
  if (!import.meta.env.VITE_AUDIO_PACK) return url;
  const c = key[key.length - 1];
  packs[c] ??= fetch(`audio/pack-${c}.json?b=${BUILD}`).then((r) => r.json()).catch(() => ({}));
  return (await packs[c])[key] ?? url;
};

let current: HTMLAudioElement | null = null;
let muted = false;
/** Silences this device (the tutor's, in a live lesson): playback still runs, so timing and
 *  highlighted lines stay in step with the student's screen. */
export function setMuted(m: boolean) {
  muted = m;
  if (current) current.muted = m;
}
/** Plays the text; resolves when playback ends. */
export async function play(ar: string, rate = 1, who?: string): Promise<AudioSource> {
  const src = await sourceFor(ar, who);
  current?.pause();
  if ('speechSynthesis' in window) speechSynthesis.cancel();
  if (src === 'file') {
    current = new Audio(await fileUrl(fileKey(ar, who)!));
    current.playbackRate = rate;
    current.muted = muted;
    await new Promise<void>((res) => {
      current!.onended = () => res();
      current!.onerror = () => res();
      current!.play().catch(() => res());
    });
  } else if (src === 'synth' && arVoice && !muted) {
    const u = new SpeechSynthesisUtterance(stripMarks(ar) === ar ? ar : ar);
    u.voice = arVoice;
    u.lang = arVoice.lang;
    u.rate = 0.85 * rate;
    await new Promise<void>((res) => {
      u.onend = () => res();
      u.onerror = () => res();
      speechSynthesis.speak(u);
    });
  }
  return src;
}
export function stopAudio() {
  current?.pause();
  if ('speechSynthesis' in window) speechSynthesis.cancel();
}
