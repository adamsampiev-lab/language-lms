// Settings and progress, kept on the device (localStorage). Tiny external store + React hook.
import { useSyncExternalStore } from 'react';
import type { Lang } from './types';

export interface Settings {
  lang: Lang;
  harakat: boolean;
  translation: boolean;
  arSize: number; // 1 = normal
  uiSize?: number; // interface text size (zoom of the page), 1 = normal
  theme: 'light' | 'dark' | 'system';
  mode: 'self' | 'tutor';
  lessonLink: string; // last meeting link the student pasted
}
export interface Progress {
  done: Record<string, true>; // "b1u01/3" -> lesson completed
  steps: Record<string, number>; // "b1u01/3" -> furthest step reached
  last?: { unit: string; lesson: number; step: number; at?: number }; // at = ms, newest wins across devices
  hw: Record<string, number[]>; // "b1u01/3" -> ticked homework items
  listen?: Record<string, number>; // "b1u01/3#0" -> times dialogue 0 of the lesson was played to the end
  words?: Record<string, { speed?: number; type?: number; msAr?: number; msTr?: number }>; // "b1u01/3" -> best % in the speed game / typing; best time of a speed round, ms (Arabic → meaning / back)
  texts?: Record<string, string>; // "b1u01/3#2" -> what the student wrote for homework item 2
  solved?: Record<string, string[]>; // "b1u01/3" -> exercises solved in the lesson ("s4" = step 4 of the lesson, "d1" = dialogue 1 read without a recording)
}
interface State {
  settings: Settings;
  progress: Progress;
}

const KEY = 'sharh.v1'; // settings of this device (language, theme, sizes): shared by everyone on it
const THEME_PICKED = 'sharh.themePicked';
const EMPTY = (): Progress => ({ done: {}, steps: {}, hw: {} });

// ---- whose data is on the screen --------------------------------------------------------------
// Progress, answers, scores, counters, watched videos and saved boards belong to one person:
// they are kept per account ('sharh.p.<uid>', 'sharh.days@<uid>' …) and per guest ('…guest').
// The owner of the last session is remembered so that a reload (also offline) shows their data
// before the account check answers.
const WHO = 'sharh.who';
export const GUEST = 'guest';
let owner = localStorage.getItem(WHO) || GUEST;
export const currentOwner = () => owner;
/** A per-person storage key: scoped('sharh.days') = 'sharh.days@<uid>' or '…@guest'. */
export const scoped = (key: string, who = owner) => `${key}@${who}`;
const pkey = (who: string) => `sharh.p.${who}`;
const ownerSubs = new Set<() => void>();
export const onOwnerChange = (f: () => void) => (ownerSubs.add(f), () => ownerSubs.delete(f));

const defaultLang = (): Lang => {
  return (navigator.language || '').toLowerCase().startsWith('ar') ? 'ar' : 'ru'; // the interface is only Russian or Arabic
};
const SET0: Settings = { lang: defaultLang(), harakat: true, translation: true, arSize: 1, theme: 'light', mode: 'self', lessonLink: '' };

/** Before this version everything sat under one key for everyone on the device. Those old data
 *  are not given to whoever signs in first: they become the guest's data of this device, and on
 *  sign-in the app asks whether to move them into the account. */
function migrateShared() {
  try {
    const raw = localStorage.getItem(KEY);
    const s = raw ? JSON.parse(raw) : null;
    const legacy = localStorage.getItem('sharh.hw');
    if ((s && s.progress) || legacy) {
      const old: Progress = { ...EMPTY(), hw: legacy ? JSON.parse(legacy) : {}, ...(s?.progress ?? {}) };
      const g = readBucket(GUEST);
      localStorage.setItem(pkey(GUEST), JSON.stringify(mergeProgress(g, old)));
      if (s) {
        delete s.progress;
        localStorage.setItem(KEY, JSON.stringify(s));
      }
      localStorage.removeItem('sharh.hw');
    }
    for (const k of ['sharh.days', 'sharh.vwatch', 'sharh.boards']) {
      const v = localStorage.getItem(k);
      if (v === null) continue;
      if (localStorage.getItem(scoped(k, GUEST)) === null) localStorage.setItem(scoped(k, GUEST), v);
      localStorage.removeItem(k);
    }
    for (let i = localStorage.length - 1; i >= 0; i--) {
      const k = localStorage.key(i)!;
      if (k.startsWith('sharh.best.') && !k.includes('@')) {
        if (localStorage.getItem(`${k}@${GUEST}`) === null) localStorage.setItem(`${k}@${GUEST}`, localStorage.getItem(k)!);
        localStorage.removeItem(k);
      }
    }
  } catch {
    /* a broken old record: leave it */
  }
}
function readBucket(who: string): Progress {
  try {
    const p = JSON.parse(localStorage.getItem(pkey(who)) || 'null');
    return p ? { ...EMPTY(), ...p } : EMPTY();
  } catch {
    return EMPTY();
  }
}
function load(): State {
  migrateShared();
  let saved: Partial<Settings> = {};
  try {
    saved = JSON.parse(localStorage.getItem(KEY) || '{}').settings ?? {};
  } catch {
    /* defaults */
  }
  return {
    settings: {
      ...SET0,
      ...saved,
      ...(saved.lang && (saved.lang as string) !== 'ar' ? { lang: 'ru' as const } : {}),
      // light is the default (owner 2026-12-23): a saved theme counts only if the person picked it
      ...(localStorage.getItem(THEME_PICKED) ? {} : { theme: 'light' as const }),
    },
    progress: readBucket(owner),
  };
}

let state = load();
const listeners = new Set<() => void>();
function set(next: State) {
  state = next;
  localStorage.setItem(KEY, JSON.stringify({ settings: state.settings }));
  localStorage.setItem(pkey(owner), JSON.stringify(state.progress));
  listeners.forEach((l) => l());
}
const subscribe = (l: () => void) => {
  listeners.add(l);
  return () => listeners.delete(l);
};

/** Show another person's data: the previous one's stay saved in their own place on the device. */
export function switchOwner(who: string) {
  if (who === owner) return;
  localStorage.setItem(pkey(owner), JSON.stringify(state.progress));
  owner = who;
  localStorage.setItem(WHO, who);
  state = { ...state, progress: readBucket(who) };
  ownerSubs.forEach((f) => f());
  listeners.forEach((l) => l());
}
/** The guest's progress on this device (to offer moving it into an account). */
export const guestProgress = () => (owner === GUEST ? state.progress : readBucket(GUEST));
export const hasAny = (p: Partial<Progress>) =>
  ['done', 'steps', 'hw', 'texts', 'listen', 'words', 'solved'].some((k) => Object.keys((p as Record<string, object>)[k] ?? {}).length > 0);
/** Move the guest's data of this device into the account now on the screen, then clear the guest. */
export function adoptGuest() {
  if (owner === GUEST) return;
  const g = readBucket(GUEST);
  set({ ...state, progress: mergeProgress(state.progress, g) });
  for (const k of ['sharh.days', 'sharh.vwatch']) {
    const gv = JSON.parse(localStorage.getItem(scoped(k, GUEST)) || '{}');
    const mv = JSON.parse(localStorage.getItem(scoped(k)) || '{}');
    for (const [d, n] of Object.entries(gv as Record<string, number>)) mv[d] = k === 'sharh.days' ? (mv[d] ?? 0) + n : Math.max(mv[d] ?? 0, n);
    localStorage.setItem(scoped(k), JSON.stringify(mv));
  }
  const gb = JSON.parse(localStorage.getItem(scoped('sharh.boards', GUEST)) || '[]');
  if (gb.length) localStorage.setItem(scoped('sharh.boards'), JSON.stringify([...gb, ...JSON.parse(localStorage.getItem(scoped('sharh.boards')) || '[]')]));
  dropGuest();
  ownerSubs.forEach((f) => f());
}
/** Forget the guest's data on this device (after it was moved into an account). */
export function dropGuest() {
  localStorage.removeItem(pkey(GUEST));
  for (let i = localStorage.length - 1; i >= 0; i--) {
    const k = localStorage.key(i)!;
    if (k.endsWith(`@${GUEST}`)) localStorage.removeItem(k);
  }
}

export const useSettings = () => useSyncExternalStore(subscribe, () => state.settings);
export const useProgress = () => useSyncExternalStore(subscribe, () => state.progress);

export const setSetting = <K extends keyof Settings>(k: K, v: Settings[K]) => {
  if (k === 'theme') localStorage.setItem(THEME_PICKED, '1');
  set({ ...state, settings: { ...state.settings, [k]: v } });
};

/** Steps done per day on this device, for the streak and the daily goal on Home (self-study). */
const DAYS = 'sharh.days';
const daysKey = () => scoped(DAYS);
export const dayStamp = (t = Date.now()) => {
  const d = new Date(t);
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
};
export function readDays(): Record<string, number> {
  try {
    return JSON.parse(localStorage.getItem(daysKey()) || '{}');
  } catch {
    return {};
  }
}
export function markStep(unit: string, lesson: number, step: number) {
  const key = `${unit}/${lesson}`;
  const p = state.progress;
  if (step > (p.steps[key] ?? -1)) {
    const d = readDays();
    d[dayStamp()] = (d[dayStamp()] ?? 0) + 1;
    const keep = Object.keys(d).sort().reverse().slice(0, 60);
    localStorage.setItem(daysKey(), JSON.stringify(Object.fromEntries(keep.map((k) => [k, d[k]]))));
  }
  // which steps were really opened ("v3"): jumping ahead doesn't count the steps in between
  let sv = p.solved?.[key] ?? [];
  // progress from before that list existed: every step up to the furthest stays counted
  if (!sv.some((x) => x.startsWith('v')) && key in p.steps) sv = [...sv, ...Array.from({ length: p.steps[key] + 1 }, (_, i) => `v${i}`)];
  const solved = { ...p.solved, [key]: sv.includes(`v${step}`) ? sv : [...sv, `v${step}`] };
  set({
    ...state,
    progress: { ...p, solved, steps: { ...p.steps, [key]: Math.max(step, p.steps[key] ?? 0) }, last: { unit, lesson, step, at: Date.now() } },
  });
}
export function markDone(unit: string, lesson: number) {
  const p = state.progress;
  set({ ...state, progress: { ...p, done: { ...p.done, [`${unit}/${lesson}`]: true } } });
}
export const resetProgress = () => set({ ...state, progress: EMPTY() });
export function setHw(where: string, items: number[]) {
  const p = state.progress;
  set({ ...state, progress: { ...p, hw: { ...p.hw, [where]: items } } });
}
export function countListen(key: string) {
  const p = state.progress;
  set({ ...state, progress: { ...p, listen: { ...p.listen, [key]: (p.listen?.[key] ?? 0) + 1 } } });
}
export function wordScore(key: string, mode: 'speed' | 'type', pct: number) {
  const p = state.progress;
  const cur = p.words?.[key] ?? {};
  if ((cur[mode] ?? -1) >= pct) return;
  set({ ...state, progress: { ...p, words: { ...p.words, [key]: { ...cur, [mode]: pct } } } });
}
/** The best time of a round «На скорость». */
export function wordTime(key: string, dir: 'msAr' | 'msTr', ms: number) {
  const p = state.progress;
  const cur = p.words?.[key] ?? {};
  if ((cur[dir] ?? Infinity) <= ms) return;
  set({ ...state, progress: { ...p, words: { ...p.words, [key]: { ...cur, [dir]: ms } } } });
}
/** An exercise of a lesson was solved (a viewed step and a solved one are not the same). */
export function markSolved(where: string, key: string) {
  const p = state.progress;
  const cur = p.solved?.[where] ?? [];
  if (cur.includes(key)) return;
  set({ ...state, progress: { ...p, solved: { ...p.solved, [where]: [...cur, key] } } });
}
export function setText(key: string, text: string) {
  const p = state.progress;
  set({ ...state, progress: { ...p, texts: { ...p.texts, [key]: text } } });
}
export const getProgress = () => state.progress;
/** Combine this device's progress with another device's: lessons done and homework ticks add up,
 *  the furthest step wins, and "Continue" points at the most recent lesson on any device. */
export function mergeProgress(a: Progress, b: Partial<Progress>): Progress {
  const steps = { ...a.steps };
  for (const [k, v] of Object.entries(b.steps ?? {})) steps[k] = Math.max(v, steps[k] ?? 0);
  const hw = { ...a.hw };
  for (const [k, v] of Object.entries(b.hw ?? {})) hw[k] = [...new Set([...(hw[k] ?? []), ...v])];
  const last = (b.last?.at ?? 0) > (a.last?.at ?? 0) ? b.last : a.last;
  const listen = { ...a.listen };
  for (const [k, v] of Object.entries(b.listen ?? {})) listen[k] = Math.max(v, listen[k] ?? 0);
  const words = { ...a.words };
  for (const [k, v] of Object.entries(b.words ?? {}))
    words[k] = {
      speed: Math.max(v.speed ?? 0, words[k]?.speed ?? 0) || undefined,
      type: Math.max(v.type ?? 0, words[k]?.type ?? 0) || undefined,
      msAr: Math.min(v.msAr || Infinity, words[k]?.msAr || Infinity),
      msTr: Math.min(v.msTr || Infinity, words[k]?.msTr || Infinity),
    };
  for (const w of Object.values(words)) for (const m of ['msAr', 'msTr'] as const) if (w[m] === Infinity) delete w[m];
  for (const w of Object.values(words)) for (const m of ['speed', 'type'] as const) if (w[m] === undefined) delete w[m];
  const texts = { ...b.texts, ...a.texts };
  for (const [k, v] of Object.entries(b.texts ?? {})) if (!texts[k]) texts[k] = v;
  const solved = { ...a.solved };
  for (const [k, v] of Object.entries(b.solved ?? {})) solved[k] = [...new Set([...(solved[k] ?? []), ...v])];
  return { done: { ...a.done, ...b.done }, steps, hw, last, listen, words, texts, solved };
}
export function replaceProgress(p: Progress) {
  set({ ...state, progress: p });
}
export const subscribeStore = subscribe;
