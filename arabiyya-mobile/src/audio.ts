// Audio: plays a recorded file when one exists, otherwise a synthetic Arabic voice (if the device has
// one), otherwise reports "coming soon". Recordings go in public/audio/<key>.mp3 and are listed in
// public/audio/manifest.json, so adding audio later needs no code change.
import { stripMarks } from './script';

/** File key for an Arabic text: same text → same file. Punctuation is ignored, vowel marks are not
 *  (حالُكَ and حالُكِ sound different). Must match audio_key() in tools/tts/make_list.py. */
export function audioKey(ar: string): string {
  const s = ar.replace(/[^\u0621-\u065f\u0670 0-9]/g, '').replace(/\s+/g, ' ').trim();
  let h = 2166136261;
  for (const c of s) h = Math.imul(h ^ c.codePointAt(0)!, 16777619);
  return (h >>> 0).toString(36);
}

let manifest: Set<string> | null = null;
const manifestReady = fetch('audio/manifest.json')
  .then((r) => (r.ok ? r.json() : []))
  .then((keys: string[]) => (manifest = new Set(keys)))
  .catch(() => (manifest = new Set()));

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
export async function sourceFor(ar: string): Promise<AudioSource> {
  await manifestReady;
  if (manifest?.has(audioKey(ar))) return 'file';
  return arVoice ? 'synth' : 'none';
}

let current: HTMLAudioElement | null = null;
/** Plays the text; resolves when playback ends. */
export async function play(ar: string, rate = 1): Promise<AudioSource> {
  const src = await sourceFor(ar);
  current?.pause();
  if ('speechSynthesis' in window) speechSynthesis.cancel();
  if (src === 'file') {
    current = new Audio(`audio/${audioKey(ar)}.mp3`);
    current.playbackRate = rate;
    await new Promise<void>((res) => {
      current!.onended = () => res();
      current!.onerror = () => res();
      current!.play().catch(() => res());
    });
  } else if (src === 'synth' && arVoice) {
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
