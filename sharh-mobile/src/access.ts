// What is open to whom (owner 2027-01-02). Everything: only the tutor (admin). A student: the first
// lesson of level 1 (with the alphabet), lessons already passed and the one after them, lessons the
// tutor opened (users.openTo, users.openLessons), lessons given as homework, the page of a live
// lesson being followed. A guest: only the first lesson. Payment opens nothing by itself.
// Progress is written by the student's own app, so this is a lock of the interface, not of the files.
import { useEffect, useSyncExternalStore } from 'react';
import { backend, useAccount, useLive, type AppInfo, type Profile } from './backend';
import { PRICING } from './config';
import { loadIndex, useLoad } from './content';
import { ADD_FROM } from './custom';
import { useProgress } from './store';
import type { ContentIndex } from './types';
import { useMyTasks } from './work';

const LOCKS = import.meta.env.VITE_LOCKS !== '0'; // '0' = a showing with everything open (tools/sample.mjs)

// ---- settings/app, read once and kept on the device for the next start ----
const KEY = 'sharh.app';
let info: AppInfo = { payDetails: '', rule: false };
try {
  info = { ...info, ...JSON.parse(localStorage.getItem(KEY) || '{}') };
} catch {
  /* defaults */
}
let asked = false;
const subs = new Set<() => void>();
const put = (d: AppInfo) => {
  info = d;
  localStorage.setItem(KEY, JSON.stringify(d));
  subs.forEach((f) => f());
};
export function useAppInfo() {
  useEffect(() => {
    if (asked) return;
    asked = true;
    backend()
      .then((b) => b.getAppInfo())
      .then(put, () => (asked = false));
  }, []);
  return useSyncExternalStore((f) => (subs.add(f), () => subs.delete(f)), () => info);
}
export async function saveAppInfo(d: Partial<AppInfo>) {
  await (await backend()).saveAppInfo(d);
  put({ ...info, ...d });
}

// ---- lessons in course order ----
/** "b1u03" + 2 → one number that grows along the course; units the admin added (b1x01) come after
 *  the ready ones of their level. 0 = not a course lesson. */
export function lessonPos(unit: string, n: number) {
  const m = /^b(\d+)([ux])(\d+)$/.exec(unit);
  return m ? Number(m[1]) * 100000 + (m[2] === 'x' ? 50000 : 0) + Number(m[3]) * 100 + n : 0;
}
type Where = { unit: string; n: number };
const free = (unit: string, n: number) => unit === PRICING.freeUnit && n <= PRICING.freeLessons;
/** What the tutor opened for this student: up to a boundary (openTo), a unit or one lesson (openLessons). */
function opened(p: Profile, unit: string, n: number) {
  const [u, k] = p.openTo.split('/');
  const at = lessonPos(unit, n);
  return (!!u && at > 0 && at <= lessonPos(u, Number(k))) || p.openLessons.includes(unit) || p.openLessons.includes(`${unit}/${n}`);
}
/** The lesson to pass before this one, over all levels; lessons the tutor added are never in the way of the next
 *  ready-made one. A tutor's own level counts by itself: its first lesson is opened by the tutor (null). */
export function lessonBefore(idx: ContentIndex, unit: string, n: number): Where | null {
  const main = (u: string) => /^b\d+[ux]\d+$/.test(u);
  const core = (x: Where) => /^b\d+u\d+$/.test(x.unit) && x.n < ADD_FROM;
  const book = idx.units.find((u) => u.id === unit)?.book;
  const all = idx.units
    .filter((u) => u.ready && (main(unit) ? main(u.id) : u.book === book))
    .flatMap((u) => u.lessons.filter((l) => l.steps > 0).map((l) => ({ unit: u.id, n: l.n })));
  if (main(unit)) all.sort((x, y) => lessonPos(x.unit, x.n) - lessonPos(y.unit, y.n));
  const i = all.findIndex((x) => x.unit === unit && x.n === n);
  const before = all.slice(0, Math.max(0, i));
  return (core({ unit, n }) ? before.filter(core) : before).pop() ?? null;
}

/** (unit, lesson) → is it open for the person on this device? `before` = the lesson to pass first. */
export function useAccess() {
  const { user, ready } = useAccount();
  const live = useLive();
  const given = useMyTasks();
  const prog = useProgress();
  const idx = useLoad(loadIndex, []);
  const all = !LOCKS || !!live.following || (!!user && user.role !== 'student');
  const before = (unit: string, n: number) => (idx ? lessonBefore(idx, unit, n) : null);
  const isOpen = (unit: string, n: number) => {
    if (all || free(unit, n)) return true;
    if (!user) return false; // a guest sees the first lesson; the rest needs an account
    if (prog.done[`${unit}/${n}`] || opened(user, unit, n) || given?.some((x) => x.unit === unit && x.lesson === n)) return true;
    const b = before(unit, n);
    return !!b && !!prog.done[`${b.unit}/${b.n}`];
  };
  // the tutor may have just opened a lesson: look again when the student comes back to the app
  const student = user?.role === 'student';
  useEffect(() => {
    if (!student) return;
    const again = () => document.visibilityState === 'visible' && void backend().then((b) => b.refresh()).catch(() => {});
    document.addEventListener('visibilitychange', again);
    return () => document.removeEventListener('visibilitychange', again);
  }, [student]);
  return {
    isOpen,
    before,
    /** Words, forms and grammar of a unit open together with its first open lesson. */
    unitOpen: (id: string) => all || !!idx?.units.find((u) => u.id === id)?.lessons.some((l) => l.steps > 0 && isOpen(id, l.n)),
    /** While the account, the lessons or the given homework is loading a lock would flash. */
    known: all || (!!idx && ready && (!student || given !== null)),
  };
}
