// Progress on every device: when someone is signed in, lessons done, steps reached, homework ticks
// and "Continue" are kept in the account (progress/{uid}) as well as on the device. On sign-in and
// whenever the app comes back to the screen, the two are merged; changes are sent ~1.5 s later.
import { backend, onAccount } from './backend';
import { refreshCustom } from './content';
import { getProgress, mergeProgress, replaceProgress, setSetting, subscribeStore } from './store';

let uid: string | null = null;
let modeKey = '';
let seen = '';
let sent = '';
let timer: ReturnType<typeof setTimeout> | undefined;
const snap = () => JSON.stringify(getProgress());

function push(delay = 1500) {
  clearTimeout(timer);
  timer = setTimeout(async () => {
    const s = snap();
    if (!uid || s === sent) return;
    sent = s;
    try {
      await (await backend()).saveProgress(getProgress());
    } catch {
      sent = ''; // offline: try again with the next change or when the app comes back
    }
  }, delay);
}

let pulledAt = 0;
async function pull(force = false) {
  if (!uid || (!force && Date.now() - pulledAt < 5000)) return;
  pulledAt = Date.now();
  const me = uid;
  try {
    const remote = await (await backend()).loadProgress();
    if (me !== uid) return;
    const merged = mergeProgress(getProgress(), remote ?? {});
    if (JSON.stringify(merged) !== snap()) replaceProgress(merged);
    if (remote) sent = JSON.stringify(mergeProgress({ done: {}, steps: {}, hw: {} }, remote));
    push(0);
  } catch {
    /* offline: keep working on this device */
  }
}

export function startSync() {
  onAccount((p) => {
    const next = p?.uid ?? null;
    const key = `${next}:${p?.role ?? ''}`;
    if (key !== seen) {
      if (seen) refreshCustom();
      seen = key;
    }
    // the mode follows the account: a student with a tutor (or a tutor) is "with a tutor";
    // set on sign-in and whenever the student gets a tutor
    const mk = p ? `${p.uid}:${p.role}:${p.tutorUid ?? ''}` : '';
    if (p && mk !== modeKey) setSetting('mode', p.role !== 'student' || p.tutorUid ? 'tutor' : 'self');
    modeKey = mk;
    if (next === uid) return;
    uid = next;
    sent = '';
    pull(true);
  });
  subscribeStore(() => {
    if (uid && snap() !== sent) push();
  });
  document.addEventListener('visibilitychange', () => {
    if (document.visibilityState === 'visible') pull();
    else if (uid && snap() !== sent) push(0);
  });
  window.addEventListener('focus', () => pull());
}
