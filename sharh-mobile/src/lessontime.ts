// How long a lesson in Sharh lasted, per student (owner 2026-12-30: his commission from tutors is counted
// from it). The student's app writes the time (the tutor cannot change it), and only while both are
// there: the tutor's app gives a sign of life every minute, each sign adds the time since the last one.
import { accountReady, backend, liveNow, subscribeLive, type Impl } from './backend';

const BEAT = 60000;
/** A phone with the call app on top falls silent: a pause up to this long still belongs to the lesson. */
const GAP = 15 * 60000;

// ---- the tutor: signs of life ----
let hostCode = '';
let hostTick = 0;
const hostBeat = () => {
  if (hostCode) backend().then((b) => (hostCode ? b.hostBeat(hostCode).catch(() => {}) : undefined));
};
function host(code: string) {
  clearInterval(hostTick);
  hostCode = code;
  if (!code) return;
  hostBeat();
  hostTick = window.setInterval(hostBeat, BEAT);
}
document.addEventListener('visibilitychange', () => document.visibilityState === 'visible' && hostBeat());

// ---- the student: the time itself ----
let code = '';
let stop: (() => void) | null = null;
function count(b: Impl, c: string, tutorUid: string, tutorName: string, name: string) {
  let ready = false;
  let asking = false;
  let sec = 0;
  let last = 0; // own clock: counted up to here
  let n = 0; // the tutor's latest sign of life (server time)
  const save = () => b.timeBeat(c, Math.round(sec)).catch(() => {});
  const off = b.watchHost(c, (now) => {
    if (!now || now === n) return;
    const pause = n ? now - n : 0;
    n = now;
    if (!ready) {
      if (asking) return;
      asking = true;
      b.timeStart(c, tutorUid, tutorName, name)
        .then((s) => ((sec = s), (last = Date.now()), (ready = true)))
        .catch(() => {}) // the tutor is not there yet: tried again at the next sign
        .finally(() => (asking = false));
      return;
    }
    const mine = Date.now() - last;
    last = Date.now();
    if (mine <= GAP && pause <= GAP) sec += Math.min(mine, pause) / 1000;
    save();
  });
  return () => {
    off();
    if (!ready) return;
    const rest = Date.now() - last;
    if (rest < BEAT * 2) sec += rest / 1000;
    save();
  };
}
function onLive() {
  const { hosting, following } = liveNow();
  if ((hosting?.code ?? '') !== hostCode) host(hosting?.code ?? '');
  if ((following?.code ?? '') === code) return;
  stop?.();
  stop = null;
  code = following?.code ?? '';
  if (!following) return;
  const mine = code;
  Promise.all([backend(), accountReady()]).then(([b, u]) => {
    if (mine === code && u?.role === 'student') stop = count(b, mine, following.tutorUid, following.tutorName, u.name);
  });
}
subscribeLive(onLive);
onLive();
