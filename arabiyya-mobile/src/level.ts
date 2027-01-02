// A new student finds the level before the first lesson (owner, 2027-01-02). The result is kept in the
// student's own record: the admins see it, and the tutor whose code the student has entered.
import { useAccount, useLive, type Profile } from './backend';
import { useProgress } from './store';

export type LevelHow = 'test' | 'zero' | 'tutor' | 'set'; // the test, «с нуля», «репетитор знает», set by a tutor or an admin
const SINCE = Date.UTC(2027, 0, 2); // accounts older than this are not stopped; they have the row in the profile
const KEY = 'yusr.levelDone.'; // on this device: asked already (so that a failed save never closes the lessons)
export const levelDone = (uid: string) => localStorage.setItem(KEY + uid, '1');

export const isNewcomer = (p: Profile | null, started: boolean) =>
  !!p && p.role === 'student' && !p.levelHow && p.createdAt > SINCE && !started && !p.groups.length && !localStorage.getItem(KEY + p.uid);
/** Should the lessons wait for the test? Never during a live lesson. */
export function useNeedsLevel() {
  const { user } = useAccount();
  const prog = useProgress();
  const live = useLive();
  return !live.following && isNewcomer(user, Object.keys(prog.done).length + Object.keys(prog.steps).length > 0);
}
