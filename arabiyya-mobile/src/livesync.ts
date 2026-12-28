// Live lesson: what one person does inside a block (play, flip a card, pick a pair, answer…) is
// repeated on the other's screen. Tutor → students, student → tutor; in a group lesson a
// student's actions reach the tutor only. The last action wins.
// Sound: by default only the student's device plays; the tutor's is muted (lines still light up
// in time) unless the tutor turns on «Звук и у меня».
import { useCallback, useEffect, useRef, useState, useSyncExternalStore } from 'react';
import { hasShared, liveNow, onAct, scope, sendAct, sharedState, subscribeLive } from './backend';
import { play, setMuted } from './audio';

const SOUND = 'yusr.liveSound';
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
