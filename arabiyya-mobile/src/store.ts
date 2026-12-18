// Settings and progress, kept on the device (localStorage). Tiny external store + React hook.
import { useSyncExternalStore } from 'react';
import type { Lang } from './types';

export interface Settings {
  lang: Lang;
  harakat: boolean;
  translation: boolean;
  arSize: number; // 1 = normal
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
function load(): State {
  try {
    const s = JSON.parse(localStorage.getItem(KEY) || '');
    return {
      settings: { lang: defaultLang(), harakat: true, translation: true, arSize: 1, theme: 'dark', mode: 'self', role: 'student', lessonLink: '', ...s.settings },
      progress: { done: {}, steps: {}, hw: legacyHw(), ...s.progress },
    };
  } catch {
    return { settings: { lang: defaultLang(), harakat: true, translation: true, arSize: 1, theme: 'dark', mode: 'self', role: 'student', lessonLink: '' }, progress: { done: {}, steps: {}, hw: {} } };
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

export const setSetting = <K extends keyof Settings>(k: K, v: Settings[K]) =>
  set({ ...state, settings: { ...state.settings, [k]: v } });

export function markStep(unit: string, lesson: number, step: number) {
  const key = `${unit}/${lesson}`;
  const p = state.progress;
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
export const getProgress = () => state.progress;
/** Combine this device's progress with another device's: lessons done and homework ticks add up,
 *  the furthest step wins, and "Continue" points at the most recent lesson on any device. */
export function mergeProgress(a: Progress, b: Partial<Progress>): Progress {
  const steps = { ...a.steps };
  for (const [k, v] of Object.entries(b.steps ?? {})) steps[k] = Math.max(v, steps[k] ?? 0);
  const hw = { ...a.hw };
  for (const [k, v] of Object.entries(b.hw ?? {})) hw[k] = [...new Set([...(hw[k] ?? []), ...v])];
  const last = (b.last?.at ?? 0) > (a.last?.at ?? 0) ? b.last : a.last;
  return { done: { ...a.done, ...b.done }, steps, hw, last };
}
export function replaceProgress(p: Progress) {
  set({ ...state, progress: p });
}
export const subscribeStore = subscribe;
