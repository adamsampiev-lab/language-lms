// Live lesson: what one person does inside a block (play, flip a card, pick a pair, answer…) is
// repeated on the other's screen. Tutor → students, student → tutor; in a group lesson a
// student's actions reach the tutor only. The last action wins.
// Sound: by default only the student's device plays; the tutor's is muted (lines still light up
// in time) unless the tutor turns on «Звук и у меня».
import { useCallback, useEffect, useRef, useState, useSyncExternalStore } from 'react';
import { hasShared, liveNow, onAct, scope, sendAct, sharedState, sharesView, setStray, subscribeLive, useLive } from './backend';
import { play, setMuted } from './audio';

const SOUND = 'sharh.liveSound';
const soundSubs = new Set<() => void>();
const soundOn = () => localStorage.getItem(SOUND) === '1';
function applyMute() {
  setMuted(!!liveNow().hosting && !soundOn());
}
subscribeLive(applyMute);
applyMute();

export function setLiveSound(on: boolean) {
  localStorage.setItem(SOUND, on ? '1' : '0');
  applyMute();
  soundSubs.forEach((f) => f());
}
export const useLiveSound = () =>
  useSyncExternalStore(
    (l) => (soundSubs.add(l), () => soundSubs.delete(l)),
    soundOn,
  );

/** The key of an action: the page (route) plus the block's own key. */
const scoped = (key: string) => scope() + key;

/** useState whose changes are shared in a live lesson. A page opened again during the lesson shows the
 *  state both screens left it in (keep = false: it starts anew, e.g. a window). */
export function useSynced<T>(key: string, init: T | (() => T), keep = true): [T, (n: T | ((p: T) => T)) => void] {
  const k = useRef('');
  k.current = scoped(key);
  const kk = k.current;
  const [v, setV] = useState<T>(() => (keep && hasShared(kk) ? (sharedState(kk) as T) : typeof init === 'function' ? (init as () => T)() : init));
  const ref = useRef(v);
  ref.current = v;
  const first = useRef(kk);
  useEffect(() => {
    if (first.current !== kk) {
      first.current = kk;
      if (keep && hasShared(kk)) setV(sharedState(kk) as T);
    }
    return onAct(kk, (x) => setV(x as T));
  }, [kk, keep]);
  const set = useCallback((n: T | ((p: T) => T)) => {
    const nv = typeof n === 'function' ? (n as (p: T) => T)(ref.current) : n;
    ref.current = nv;
    setV(nv);
    sendAct(k.current, nv, true);
  }, []);
  return [v, set];
}

/** An event (e.g. "play this line") that also runs on the others' screens. Returns fire(payload). */
export function useSyncedEvent<T>(key: string, run: (p: T) => void): (p: T) => void {
  const fn = useRef(run);
  fn.current = run;
  const k = useRef('');
  k.current = scoped(key);
  const kk = k.current;
  useEffect(() => onAct(kk, (x) => fn.current(x as T), false), [kk]);
  return useCallback((p: T) => {
    fn.current(p);
    sendAct(k.current, p);
  }, []);
}

/** Plays a tapped Arabic word or line here and on the other screens of a live lesson. */
export function say(text: string) {
  play(text);
  sendAct('*say', text);
}
onAct('*say', (t) => typeof t === 'string' && play(t), false);
// A play button whose twin is not on the student's screen (another tab of the lesson, a closed card): the word still sounds.
setStray((k, v) => {
  const at = k.indexOf('|play:');
  if (at >= 0 && v === 1) play(k.slice(at + 6));
});

// The student's phone may not play sound before the first tap there: the tutor sees it in the strip.
let mute = false;
const muteSubs = new Set<() => void>();
export function tellSound(on: boolean) {
  sendAct('*snd', on, true);
}
onAct('*snd', (on) => ((mute = on === false), muteSubs.forEach((f) => f())), false);
export const useStudentMute = () =>
  useSyncExternalStore(
    (l) => (muteSubs.add(l), () => muteSubs.delete(l)),
    () => mute,
  );

/** A window that opens and closes on both screens of a one-to-one lesson. In a group the tutor opens it
 *  for everyone, and each student writes and closes their own. The third value: whose side this is when
 *  what is in the window is shared too. */
export function useSharedWindow<T>(key: string): [T | null, (v: T | null) => void, 'tutor' | 'student' | null] {
  const [open, setOpen] = useState<T | null>(null);
  const live = useLive();
  const group = !!(live.hosting ?? live.following)?.groupId;
  const kk = scoped(key);
  useEffect(() => onAct(kk, (v) => setOpen(v as T | null)), [kk]);
  const set = useCallback(
    (v: T | null) => {
      setOpen(v);
      if (sharesView() && !(group && v === null)) sendAct(kk, v);
    },
    [kk, group],
  );
  return [open, set, group ? null : live.hosting ? 'tutor' : live.following ? 'student' : null];
}

/** One text typed by two people. owner = the student: their text is the one shown when the window opens. */
export function useSharedText(share: { key: string; owner: boolean } | undefined, now: () => string, got: (v: string) => void) {
  const kk = share ? scoped(share.key) : '';
  const owner = !!share?.owner;
  const fn = useRef({ now, got });
  fn.current = { now, got };
  const timer = useRef(0);
  const flush = useCallback(() => {
    if (!timer.current) return;
    clearTimeout(timer.current);
    timer.current = 0;
    sendAct(kk, { v: fn.current.now() });
  }, [kk]);
  useEffect(() => {
    if (!kk) return;
    const off = onAct(kk, (x) => {
      const m = x as { v?: string; ask?: 1 };
      if (m.ask) owner && sendAct(kk, { v: fn.current.now() });
      else if (typeof m.v === 'string') fn.current.got(m.v);
    });
    sendAct(kk, owner ? { v: fn.current.now() } : { ask: 1 });
    return () => {
      off();
      clearTimeout(timer.current);
      timer.current = 0;
    };
  }, [kk, owner]);
  /** Call after typing: the text goes to the other screen a moment later. */
  const typed = useCallback(() => {
    if (kk && !timer.current) timer.current = window.setTimeout(flush, 250);
  }, [kk, flush]);
  return { typed, flush };
}
