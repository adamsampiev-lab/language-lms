// What is open to whom (owner 2026-12-25). Everything: staff, the first 7 days after sign-up, paid
// time. Otherwise the free lessons, lessons up to the tutor's boundary (users.openTo), lessons given
// as homework and the page of a live lesson being followed. The free lessons are the whole first
// unit until the admin switches the access rule on (settings/app), then only its first five.
// firestore.rules repeats this for files and videos (lessonPos = pos there).
import { useEffect, useSyncExternalStore } from 'react';
import { accessInfo, backend, useAccount, useLive, type AppInfo, type Profile } from './backend';
import { PRICING } from './config';
import { USES_FIREBASE } from './firebase-config';
import { useMyTasks } from './work';

const LOCKS = PRICING.paywall && (USES_FIREBASE || import.meta.env.VITE_LOCKS === '1');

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
/** Is the lesson open without paid access? */
export function openFree(p: Profile | null, unit: string, n: number, rule: boolean) {
  if (unit === PRICING.freeUnit && (!rule || n <= PRICING.freeLessons)) return true;
  const [u, k] = (p?.openTo ?? '').split('/');
  const at = lessonPos(unit, n);
  return !!u && at > 0 && at <= lessonPos(u, Number(k));
}
/** (unit, lesson) → open for the person on this device? */
export function useOpen() {
  const { user } = useAccount();
  const live = useLive();
  const { rule } = useAppInfo();
  const given = useMyTasks();
  const all = !LOCKS || !!live.following || accessInfo(user).has;
  return (unit: string, n: number) => all || openFree(user, unit, n, rule) || !!given?.some((x) => x.unit === unit && x.lesson === n);
}
/** While the account or the given homework is loading a lock would flash. */
export const useOpenReady = () => {
  const { ready, user } = useAccount();
  const given = useMyTasks();
  return !LOCKS || (ready && (!user || user.role !== 'student' || given !== null));
};
