// Audio: plays our own recording (public/audio/<key>.mp3, listed in public/audio/manifest.json).
// Without a recording nothing plays (the button shows "audio soon"); the device voice is never used.

import { useSyncExternalStore } from 'react';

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

// One element for every recording: a phone lets a page play sound only after a tap, and it remembers
// that per element. So a tap on "Join" unlocks this one, and the tutor's taps can play it later.
const el = new Audio();
let current: HTMLAudioElement | null = null;
let held = false; // paused by the user, goes on from the same place
let release: ((cut: boolean) => void) | null = null; // ends the wait of the recording that plays now
let muted = false;
let blocked: (() => void) | null = null; // the phone refused to play; call = play it now
let blockedAt = 0;
let primed = false; // a sound has played on this page, so the next ones may play without a tap
const bsubs = new Set<() => void>();
const setBlocked = (f: typeof blocked) => {
  if (blocked === f) return;
  blocked = f;
  if (f) blockedAt = Date.now();
  bsubs.forEach((l) => l());
};
const setPrimed = () => {
  if (primed) return;
  primed = true;
  bsubs.forEach((l) => l());
};
/** False until this page may play sound by itself (a phone allows it after the first tap). */
export const useSoundReady = () =>
  useSyncExternalStore(
    (l) => (bsubs.add(l), () => bsubs.delete(l)),
    () => primed && !blocked,
  );
/** True when the phone refused sound because nothing was tapped yet. */
export const useSoundBlocked = () =>
  useSyncExternalStore(
    (l) => (bsubs.add(l), () => bsubs.delete(l)),
    () => !!blocked,
  );
// 0.05 s of silence
const SILENCE = 'data:audio/wav;base64,UklGRrQBAABXQVZFZm10IBAAAAABAAEAQB8AAEAfAAABAAgAZGF0YZABAACA' + 'gICA'.repeat(133);
/** Call inside a tap: allows sound on this page. again: also play what was refused. */
export function unlockSound(again = false) {
  const retry = blocked;
  setBlocked(null);
  if (again && retry) return retry();
  if (current && (!current.paused || held)) return;
  el.src = SILENCE;
  el.muted = false;
  el.play().then(setPrimed, () => {});
}
/** Any tap on the page allows sound: the student need not find a button. What was refused a moment ago plays. */
const onTap = () => {
  if (!primed || blocked) unlockSound(Date.now() - blockedAt < 8000);
};
['touchend', 'click', 'keydown'].forEach((e) => window.addEventListener(e, onTap, { capture: true, passive: true }));
/** Silences this device (the tutor's, in a live lesson): playback still runs, so timing and
 *  highlighted lines stay in step with the student's screen. */
export function setMuted(m: boolean) {
  muted = m;
  if (current) current.muted = m;
}
/** Plays the text; resolves when playback ends (or when something else is played instead). */
export async function play(ar: string, rate = 1, who?: string): Promise<AudioSource> {
  return (await start(ar, rate, who)).src;
}
/** The same for a line of a dialogue: false = it was cut off by another sound. */
export const playLine = async (ar: string, who?: string) => !(await start(ar, 1, who)).cut;
async function start(ar: string, rate: number, who?: string): Promise<{ src: AudioSource; cut: boolean }> {
  const src = await sourceFor(ar, who);
  let cut = false;
  stopAudio();
  if (src === 'file') {
    current = el;
    el.src = fileUrl(fileKey(ar, who)!);
    el.playbackRate = rate;
    el.muted = muted;
    cut = await new Promise<boolean>((res) => {
      release = res;
      el.onended = () => res(false);
      el.onerror = () => res(false);
      const go = () =>
        el.play().then(
          () => (setBlocked(null), setPrimed()),
          (e: Error) => {
            // refused until a tap: it waits, and goes on after «Turn the sound on»
            if (e?.name === 'NotAllowedError') setBlocked(go);
            // paused while still loading: resumeAudio() plays it
            else if (e?.name !== 'AbortError') res(false);
          },
        );
      go();
    });
  }
  return { src, cut };
}
export function stopAudio() {
  held = false;
  setBlocked(null);
  current?.pause();
  release?.(true);
  release = null;
}
export function pauseAudio() {
  held = true;
  current?.pause();
}
export function resumeAudio() {
  held = false;
  current?.play().catch((e: Error) => {
    if (e?.name === 'NotAllowedError') setBlocked(resumeAudio);
  });
}
