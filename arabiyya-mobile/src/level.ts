// A new student finds the level before the first lesson (owner, 2027-01-02). The result is kept in the
// student's own record: the admins see it, and the tutor whose code the student has entered.
import { useAccount, useLive, type Profile } from './backend';

export type LevelHow = 'test' | 'zero' | 'tutor' | 'set'; // the test, «с нуля», «репетитор знает», set by a tutor or an admin
const SINCE = Date.UTC(2027, 0, 2); // accounts older than this are not stopped; they have the row in the profile
const KEY = 'yusr.levelDone.'; // on this device: asked already (so that a failed save never closes the lessons)
export const levelDone = (uid: string) => localStorage.setItem(KEY + uid, '1');

const MATERIAL = ['', 'course', 'book', 'unit', 'lesson', 'words', 'grammar', 'forms'];
/** Every way to the material leads a new account to the test first (owner, 2027-01-02: it must not be
 *  possible to miss it). Never during a live lesson. r = the first part of the address. */
export function useNeedsLevel(r: string) {
  const { user: p } = useAccount();
  const live = useLive();
  return !live.following && MATERIAL.includes(r) && !!p && p.role === 'student' && !p.levelHow && p.createdAt > SINCE && !localStorage.getItem(KEY + p.uid);
}
/** An older account that has not begun: the home page offers the test, nothing is closed. */
export const offerLevel = (p: Profile | null, started: boolean) => !!p && p.role === 'student' && !p.levelHow && !started;
