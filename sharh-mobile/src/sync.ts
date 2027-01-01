// Progress on every device: when someone is signed in, lessons done, steps reached, homework ticks
// and "Continue" are kept in the account (progress/{uid}) as well as on the device. On sign-in and
// whenever the app comes back to the screen, the two are merged; changes are sent ~1.5 s later.
// Each person's data stays in their own place on the device (store.ts switchOwner): signing out or
// in never mixes two people. The guest's data go into an account only on sign-up, or when the
// person says yes to "Move the progress from this device?".
import { useSyncExternalStore } from 'react';
import { backend, liveNow, onAccount, subscribeLive } from './backend';
import { draftsChanged, isOut, refreshCustom } from './content';
import { go } from './router';
import {
  adoptGuest, currentOwner, getProgress, guestProgress, GUEST, hasAny, mergeProgress, replaceProgress, scoped, setSetting, subscribeStore, switchOwner,
} from './store';

let uid: string | null = null;
let modeKey = '';
let seen = '';
let sent = '';
let timer: ReturnType<typeof setTimeout> | undefined;
const snap = () => JSON.stringify(getProgress());

async function save() {
  const s = snap();
  if (!uid || s === sent) return;
  const me = uid;
  sent = s;
  try {
    await (await backend()).saveProgress(getProgress());
  } catch {
    if (me === uid) sent = ''; // offline: try again with the next change or when the app comes back
  }
}
function push(delay = 1500) {
  clearTimeout(timer);
  timer = setTimeout(save, delay);
}

let pulledAt = 0;
async function pull(force = false) {
  if (!uid || (!force && Date.now() - pulledAt < 5000)) return;
  pulledAt = Date.now();
  const me = uid;
  try {
    const remote = await (await backend()).loadProgress();
    if (me !== uid || currentOwner() !== me) return;
    const merged = mergeProgress(getProgress(), remote ?? {});
    if (JSON.stringify(merged) !== snap()) replaceProgress(merged);
    if (remote) sent = JSON.stringify(mergeProgress({ done: {}, steps: {}, hw: {} }, remote));
    push(0);
  } catch {
    /* offline: keep working on this device */
  }
}

/** Before signing out: send what is not on the server yet (waits at most 4 s; offline it stays
 *  on the device in this person's place and goes up at their next sign-in). */
export async function flushBeforeSignOut() {
  clearTimeout(timer);
  await Promise.race([save(), new Promise((r) => setTimeout(r, 4000))]);
}

// ---- "Move the progress from this device?" -----------------------------------------------------
const NEW_ACCOUNT = 'sharh.newAccount';
/** Call right before creating an account: the guest's data of this device go into it. */
export const markNewAccount = () => sessionStorage.setItem(NEW_ACCOUNT, '1');
const fingerprint = (p: object) => String(JSON.stringify(p).length) + ':' + Object.keys((p as { steps?: object }).steps ?? {}).length;
let ask = false;
const askSubs = new Set<() => void>();
const setAsk = (v: boolean) => {
  ask = v;
  askSubs.forEach((f) => f());
};
export const useAdoptAsk = () => useSyncExternalStore((f) => (askSubs.add(f), () => askSubs.delete(f)), () => ask);
export function answerAdopt(yes: boolean) {
  if (yes) {
    adoptGuest();
    push(0);
  } else if (uid) localStorage.setItem(scoped('sharh.adoptNo', uid), fingerprint(guestProgress()));
  setAsk(false);
}
function offerGuest() {
  const g = guestProgress();
  if (!uid || !hasAny(g)) return setAsk(false);
  if (sessionStorage.getItem(NEW_ACCOUNT)) {
    sessionStorage.removeItem(NEW_ACCOUNT);
    return answerAdopt(true);
  }
  setAsk(localStorage.getItem(scoped('sharh.adoptNo', uid)) !== fingerprint(g));
}

export function startSync() {
  onAccount((p, ready) => {
    if (!ready) return;
    const next = p?.uid ?? null;
    const key = `${next}:${p?.role ?? ''}:${p?.co ?? ''}:${p?.tutorUid ?? ''}`; // a tutor's lessons are seen by own students only
    if (key !== seen) {
      if (seen) refreshCustom();
      seen = key;
    }
    if (next === uid && currentOwner() === (next ?? GUEST)) return void setModeFor(p);
    clearTimeout(timer);
    uid = next;
    sent = '';
    switchOwner(next ?? GUEST);
    setModeFor(p);
    if (next) {
      offerGuest();
      pull(true);
    } else setAsk(false);
  });
  // a live lesson led by the admin or the co-admin shows the student the units that are being checked;
  // after the lesson such a page is closed for the student again
  let drafts = false;
  subscribeLive(() => {
    const now = !!liveNow().following?.dr;
    if (now === drafts) return;
    drafts = now;
    draftsChanged();
    const unit = /^#\/(?:unit|lesson|words|grammar|forms)\/(b\d+u\d+)/.exec(location.hash)?.[1];
    if (!now && unit) isOut(unit).then((ok) => !ok && !liveNow().hosting && go('/'));
  });
  subscribeStore(() => {
    if (uid && currentOwner() === uid && snap() !== sent) push();
  });
  document.addEventListener('visibilitychange', () => {
    if (document.visibilityState === 'visible') pull();
    else if (uid && snap() !== sent) push(0);
  });
  window.addEventListener('focus', () => pull());
}

// the mode follows the account: a student with a tutor (or a tutor) is "with a tutor";
// set on sign-in and whenever the student gets a tutor
function setModeFor(p: Parameters<Parameters<typeof onAccount>[0]>[0]) {
  const mk = p ? `${p.uid}:${p.role}:${p.tutorUid ?? ''}` : '';
  if (p && mk !== modeKey) setSetting('mode', p.role !== 'student' ? 'tutor' : 'self');
  modeKey = mk;
}
