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
  last?: { unit: string; lesson: number; step: number };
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
      progress: { done: {}, steps: {}, ...s.progress },
    };
  } catch {
    return { settings: { lang: defaultLang(), harakat: true, translation: true, arSize: 1, theme: 'dark', mode: 'self', role: 'student', lessonLink: '' }, progress: { done: {}, steps: {} } };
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
    progress: { ...p, steps: { ...p.steps, [key]: Math.max(step, p.steps[key] ?? 0) }, last: { unit, lesson, step } },
  });
}
export function markDone(unit: string, lesson: number) {
  const p = state.progress;
  set({ ...state, progress: { ...p, done: { ...p.done, [`${unit}/${lesson}`]: true } } });
}
export const resetProgress = () => set({ ...state, progress: { done: {}, steps: {} } });
