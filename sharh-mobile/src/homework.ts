// Is homework required to move on? (owner 2026-12-25) By default NO. A tutor switches it on for one
// student: then a lesson counts as passed only with its homework done, and the next one (access.ts)
// stays closed until then. A student without a tutor never meets this.
import { useAccount, type Profile } from './backend';
import { loadUnit } from './content';
import type { HwDo, L } from './types';
import type { Progress } from './store';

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
