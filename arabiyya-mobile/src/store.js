// Settings and progress, kept on the device (localStorage). Tiny external store + React hook.
import { useSyncExternalStore } from 'react';
const KEY = 'yusr.v1';
const defaultLang = () => {
    const n = (navigator.language || 'en').toLowerCase();
    return n.startsWith('ru') ? 'ru' : n.startsWith('ar') ? 'ar' : 'en';
};
function load() {
    try {
        const s = JSON.parse(localStorage.getItem(KEY) || '');
        return {
            settings: { lang: defaultLang(), harakat: true, translation: true, arSize: 1, theme: 'dark', mode: 'self', role: 'student', lessonLink: '', ...s.settings },
            progress: { done: {}, steps: {}, ...s.progress },
        };
    }
    catch {
        return { settings: { lang: defaultLang(), harakat: true, translation: true, arSize: 1, theme: 'dark', mode: 'self', role: 'student', lessonLink: '' }, progress: { done: {}, steps: {} } };
    }
}
let state = load();
const listeners = new Set();
function set(next) {
    state = next;
    localStorage.setItem(KEY, JSON.stringify(state));
    listeners.forEach((l) => l());
}
const subscribe = (l) => {
    listeners.add(l);
    return () => listeners.delete(l);
};
export const useSettings = () => useSyncExternalStore(subscribe, () => state.settings);
export const useProgress = () => useSyncExternalStore(subscribe, () => state.progress);
export const setSetting = (k, v) => set({ ...state, settings: { ...state.settings, [k]: v } });
export function markStep(unit, lesson, step) {
    const key = `${unit}/${lesson}`;
    const p = state.progress;
    set({
        ...state,
        progress: { ...p, steps: { ...p.steps, [key]: Math.max(step, p.steps[key] ?? 0) }, last: { unit, lesson, step } },
    });
}
export function markDone(unit, lesson) {
    const p = state.progress;
    set({ ...state, progress: { ...p, done: { ...p.done, [`${unit}/${lesson}`]: true } } });
}
export const resetProgress = () => set({ ...state, progress: { done: {}, steps: {} } });
