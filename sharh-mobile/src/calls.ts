// The video call of a live lesson (owner 2027-01-01): a lesson starts inside the app, the call opens by
// its own button. «Called» = this person has already answered the question about the call in this lesson.
import { useSyncExternalStore } from 'react';
import { useLive } from './backend';

type Step = '' | 'plat' | 'paste';
const KEY = 'sharh.call';
interface CallUi {
  called: string; // the lesson (code) whose question is answered
  step: Step; // the tutor is choosing a platform / has to paste the link
  plat: string;
}
let ui: CallUi = { called: '', step: '', plat: '' };
try {
  ui = { ...ui, ...JSON.parse(sessionStorage.getItem(KEY) || '{}') }; // phones drop the page while the call app is open
} catch {
  /* defaults */
}
const subs = new Set<() => void>();
export const setCall = (x: Partial<CallUi>) => {
  ui = { ...ui, ...x };
  sessionStorage.setItem(KEY, JSON.stringify(ui));
  subs.forEach((f) => f());
};
export const useCall = () => useSyncExternalStore((f) => (subs.add(f), () => subs.delete(f)), () => ui);
/** Is the window about the call open? The student is asked only when there is a call to open. */
export function useCallOpen() {
  const live = useLive();
  const { called, step } = useCall();
  if (live.hosting) return !!step || called !== live.hosting.code;
  return !!live.following?.meetingUrl && called !== live.following.code;
}
