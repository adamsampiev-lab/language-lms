// Is homework required to move on? (owner 2026-12-25) By default NO: it is there, can be done and
// sent, but blocks nothing. A tutor (or the admin) switches it on for one student: then the next
// lesson opens only after the previous one is passed or its homework done. Lessons the tutor opened
// by hand (users.openLessons: "b1u05" or "b1u05/3"), lessons given as homework and passed lessons
// are open anyway. A student without a tutor (self-study) never meets these locks. This never touches paid access.
import { useEffect, useState } from 'react';
import { backend, useAccount, useLive, type Profile } from './backend';
import { loadIndex, loadUnit, useLoad } from './content';
import type { ContentIndex, HwDo, L } from './types';
import { useProgress, type Progress } from './store';

export const hwKind = (it: L & { do?: HwDo }): HwDo | 'voice' | undefined => {
  if (it.do) return it.do;
  const x = `${it.ru} ${it.en}`;
  if (/голос|Запишите (рассказ|голос)|record (a|yourself)|voice message/i.test(x)) return 'voice';
  if (/Прослушайте .*диалог|Listen to the dialogue/i.test(x)) return 'listen';
  if (/(Выучите|Повторите) .*слова|(learn|revise) the .*words/i.test(x)) return 'words';
  if (/в окне|in the window/i.test(x)) return 'write';
  return undefined;
};

export const hwRequired = (u: Profile | null | undefined) => !!u && u.role === 'student' && !!u.tutorUid && u.hwRequired;
export const useHwRequired = () => hwRequired(useAccount().user);

/** Are all homework items of the lesson ticked? (A lesson without homework: yes.) */
export async function hwDone(unit: string, lesson: number, hw: Progress['hw'] | undefined): Promise<boolean> {
  const s = (await loadUnit(unit)).lessons.find((l) => l.n === lesson)?.steps.find((x) => x.t === 'homework');
  if (!s || s.t !== 'homework') return true;
  const ticks = hw?.[`${unit}/${lesson}`] ?? [];
  return s.items.every((it, i) => hwKind(it) === 'voice' || ticks.includes(i));
}

export interface Before {
  unit: string;
  n: number;
}
/** The lesson before this one in the same level (nothing before the first). */
export function lessonBefore(idx: ContentIndex, unit: string, n: number): Before | null {
  const book = idx.units.find((u) => u.id === unit)?.book;
  const all = idx.units.filter((u) => u.book === book && u.ready).flatMap((u) => u.lessons.filter((l) => l.steps > 0).map((l) => ({ unit: u.id, n: l.n })));
  const i = all.findIndex((x) => x.unit === unit && x.n === n);
  return i > 0 ? all[i - 1] : null;
}

/** Closed lessons of a unit for the signed-in student: lesson → the lesson whose homework comes
 *  first. undefined = still checking. */
export function useHwLocks(unit: string): Record<number, Before> | undefined {
  const { user } = useAccount();
  const live = useLive();
  const idx = useLoad(loadIndex, []);
  const prog = useProgress();
  const on = hwRequired(user) && !live.following;
  const uid = user?.uid ?? '';
  const opened = (user?.openLessons ?? []).join();
  const [locks, setLocks] = useState<{ unit: string; of: Record<number, Before> }>();
  useEffect(() => {
    if (!on || !idx) return;
    let off = false;
    (async () => {
      const list = opened.split(',');
      const out: Record<number, Before> = {};
      for (const l of idx.units.find((u) => u.id === unit)?.lessons ?? []) {
        const where = `${unit}/${l.n}`;
        const b = lessonBefore(idx, unit, l.n);
        if (!b || prog.done[where] || list.includes(unit) || list.includes(where)) continue;
        if (prog.done[`${b.unit}/${b.n}`] || (await hwDone(b.unit, b.n, prog.hw))) continue;
        out[l.n] = b;
      }
      if (Object.keys(out).length) {
        const given = await backend().then((x) => x.listAssignments(uid)).catch(() => []);
        for (const g of given) if (g.unit === unit) delete out[g.lesson];
      }
      if (!off) setLocks({ unit, of: out });
    })();
    return () => {
      off = true;
    };
  }, [on, idx, unit, uid, opened, prog.done, prog.hw]);
  // the tutor may have just changed the switch or opened a lesson: look again when the student comes back
  useEffect(() => {
    if (!on) return;
    const again = () => document.visibilityState === 'visible' && void backend().then((b) => b.refresh()).catch(() => {});
    document.addEventListener('visibilitychange', again);
    return () => document.removeEventListener('visibilitychange', again);
  }, [on]);
  return !on ? NONE : locks?.unit === unit ? locks.of : undefined;
}
const NONE: Record<number, Before> = {};
