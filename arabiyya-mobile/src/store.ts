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
  role: 'student' | 'tutor';
  lessonLink: string; // last meeting link the student pasted
}
export interface Progress {
  done: Record<string, true>; // "b1u01/3" -> lesson completed
  steps: Record<string, number>; // "b1u01/3" -> furthest step reached
  last?: { unit: string; lesson: number; step: number; at?: number }; // at = ms, newest wins across devices
  hw: Record<string, number[]>; // "b1u01/3" -> ticked homework items
  listen?: Record<string, number>; // "b1u01/3#0" -> times dialogue 0 of the lesson was played to the end
  words?: Record<string, { speed?: number; type?: number }>; // "b1u01/3" -> best % in the speed game / typing
  texts?: Record<string, string>; // "b1u01/3#2" -> what the student wrote for homework item 2
}
interface State {
  settings: Settings;
  progress: Progress;
}

const KEY = 'yusr.v1';
const defaultLang = (): Lang => {
  const n = (navigator.language || 'en').toLowerCase();
  return n.startsWith('ru') ? 'ru' : n.startsWith('ar') ? 'ar' : 'en';
};
const THEME_PICKED = 'yusr.themePicked';
function load(): State {
  try {
    const s = JSON.parse(localStorage.getItem(KEY) || '');
    return {
      settings: {
        lang: defaultLang(), harakat: true, translation: true, arSize: 1, theme: 'light', mode: 'self', role: 'student', lessonLink: '', ...s.settings,
        // light is the default (owner 2026-12-23): a saved theme counts only if the person picked it
        ...(localStorage.getItem(THEME_PICKED) ? {} : { theme: 'light' as const }),
      },
      progress: { done: {}, steps: {}, hw: legacyHw(), ...s.progress },
    };
  } catch {
    return { settings: { lang: defaultLang(), harakat: true, translation: true, arSize: 1, theme: 'light', mode: 'self', role: 'student', lessonLink: '' }, progress: { done: {}, steps: {}, hw: {} } };
  }
}
function legacyHw(): Record<string, number[]> {
  try {
    return JSON.parse(localStorage.getItem('yusr.hw') || '{}');
  } catch {
    return {};
  }
}

let state = load();
const listeners = new Set<() => void>();
function set(next: State) {
  state = next;
  localStorage.setItem(KEY, JSON.stringify(state));
  listeners.forEach((l) => l());
}
const subscribe = (l: () => void) => {
  listeners.add(l);
  return () => listeners.delete(l);
};

export const useSettings = () => useSyncExternalStore(subscribe, () => state.settings);
export const useProgress = () => useSyncExternalStore(subscribe, () => state.progress);

export const setSetting = <K extends keyof Settings>(k: K, v: Settings[K]) => {
  if (k === 'theme') localStorage.setItem(THEME_PICKED, '1');
  set({ ...state, settings: { ...state.settings, [k]: v } });
};

/** Steps done per day on this device, for the streak and the daily goal on Home (self-study). */
const DAYS = 'yusr.days';
export const dayStamp = (t = Date.now()) => {
  const d = new Date(t);
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
};
export function readDays(): Record<string, number> {
  try {
    return JSON.parse(localStorage.getItem(DAYS) || '{}');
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
    localStorage.setItem(DAYS, JSON.stringify(Object.fromEntries(keep.map((k) => [k, d[k]]))));
  }
  set({
    ...state,
    progress: { ...p, steps: { ...p.steps, [key]: Math.max(step, p.steps[key] ?? 0) }, last: { unit, lesson, step, at: Date.now() } },
  });
}
export function markDone(unit: string, lesson: number) {
  const p = state.progress;
  set({ ...state, progress: { ...p, done: { ...p.done, [`${unit}/${lesson}`]: true } } });
}
export const resetProgress = () => set({ ...state, progress: { done: {}, steps: {}, hw: {} } });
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
    words[k] = { speed: Math.max(v.speed ?? 0, words[k]?.speed ?? 0) || undefined, type: Math.max(v.type ?? 0, words[k]?.type ?? 0) || undefined };
  for (const w of Object.values(words)) for (const m of ['speed', 'type'] as const) if (w[m] === undefined) delete w[m];
  const texts = { ...b.texts, ...a.texts };
  for (const [k, v] of Object.entries(b.texts ?? {})) if (!texts[k]) texts[k] = v;
  return { done: { ...a.done, ...b.done }, steps, hw, last, listen, words, texts };
}
export function replaceProgress(p: Progress) {
  set({ ...state, progress: p });
}
export const subscribeStore = subscribe;
