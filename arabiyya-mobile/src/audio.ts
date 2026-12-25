// Audio: plays our own recording (public/audio/<key>.mp3, listed in public/audio/manifest.json).
// Without a recording nothing plays (the button shows "audio soon"); the device voice is never used.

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
// recording is fetched fresh instead of coming from an old cache.
let manifest: Map<string, string> | null = null;
const BUILD = typeof __BUILD__ === 'string' ? __BUILD__ : '';
let loading: Promise<unknown> | null = null;
/** The list is loaded with the first page that has something to play, not at the start of the app. */
const manifestReady = () =>
  (loading ??= fetch(`audio/manifest.json?b=${BUILD}`, { cache: 'no-cache' })
    .then((r) => (r.ok ? r.json() : {}))
    .then((m: Record<string, string>) => (manifest = new Map(Object.entries(m))))
    .catch(() => (manifest = new Map())));
// Recordings cached by older builds under one name for every version: drop them once.
if ('caches' in window) caches.delete('media').catch(() => {});

export type AudioSource = 'file' | 'none';
/** The file for this text: the speaker's own recording first, else the plain one. */
const fileKey = (ar: string, who?: string) =>
  who && manifest?.has(audioKey(ar, who)) ? audioKey(ar, who) : manifest?.has(audioKey(ar)) ? audioKey(ar) : null;
export async function sourceFor(ar: string, who?: string): Promise<AudioSource> {
  await manifestReady();
  // Only our own recordings: the device's synthetic voice is never used (owner's rule).
  return fileKey(ar, who) ? 'file' : 'none';
}

const fileUrl = (key: string) => `audio/${key}.mp3?v=${manifest?.get(key) ?? BUILD}`;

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
  if (src === 'file') {
    current = new Audio(fileUrl(fileKey(ar, who)!));
    current.playbackRate = rate;
    current.muted = muted;
    await new Promise<void>((res) => {
      current!.onended = () => res();
      current!.onerror = () => res();
      current!.play().catch(() => res());
    });
  }
  return src;
}
export function stopAudio() {
  current?.pause();
}
