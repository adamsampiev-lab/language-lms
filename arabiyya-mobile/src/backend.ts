// Accounts, roles, payments and live lessons.
//
// Roles: admin (the app owner), tutor (approved by the admin), student (anyone who signs up).
//   Firebase: users/{uid} profile, tutors/{uid} and admins/{uid} mark the roles (see firestore.rules).
//   Demo (no Firebase config): everything lives in this browser's localStorage; the first account
//   created becomes the admin, so the owner can try every screen.
// Live lesson: the tutor starts a lesson and gets a 6-letter code; students type the code and their
//   screen follows the tutor's (the tutor's page address is shared through liveSessions/{code}).
import { useSyncExternalStore } from 'react';
import { USES_FIREBASE } from './firebase-config';
import { PRICING } from './config';

export type Role = 'student' | 'tutor' | 'admin';
export interface Profile {
  uid: string;
  name: string;
  email: string;
  role: Role;
  tutorRequest: boolean; // asked to be a tutor at sign-up, waiting for the admin
  createdAt: number; // ms
  accessUntil: number | null; // ms; paid access switched on by a tutor / the admin
  paid: { at: number; note: string } | null; // the student's "I've paid" notice
}
export interface LiveDoc {
  code: string;
  tutorUid: string;
  tutorName: string;
  route: string;
  meetingUrl: string;
  active: boolean;
}

export interface Impl {
  watchAuth(cb: (p: Profile | null) => void): void;
  signUp(name: string, email: string, password: string, tutor: boolean): Promise<void>;
  signIn(email: string, password: string): Promise<void>;
  signOut(): Promise<void>;
  resetPassword(email: string): Promise<void>;
  refresh(): Promise<void>;
  sendPaid(note: string): Promise<void>;
  listUsers(): Promise<Profile[]>;
  setAccess(uid: string, until: number | null): Promise<void>;
  setTutor(uid: string, yes: boolean): Promise<void>;
  liveCreate(doc: LiveDoc): Promise<void>;
  liveUpdate(code: string, data: Partial<LiveDoc>): Promise<void>;
  liveWatch(code: string, cb: (d: LiveDoc | null) => void): () => void;
  liveGet(code: string): Promise<LiveDoc | null>;
}

// ---- account state -------------------------------------------------------------------------
let impl: Promise<Impl> | null = null;
export const backend = () =>
  (impl ??= (USES_FIREBASE ? import('./backend-firebase') : import('./backend-demo')).then((m) => {
    const i = m.create();
    i.watchAuth((p) => setAcc({ ready: true, user: p }));
    return i;
  }));

interface Acc {
  ready: boolean;
  user: Profile | null;
}
let acc: Acc = { ready: false, user: null };
const subs = new Set<() => void>();
const setAcc = (a: Acc) => {
  acc = a;
  subs.forEach((l) => l());
};
const sub = (l: () => void) => {
  subs.add(l);
  backend();
  return () => subs.delete(l);
};
export const useAccount = () => useSyncExternalStore(sub, () => acc);

export const DAY = 86400000;
export function accessInfo(p: Profile | null) {
  if (!p) return { has: false, trial: false, until: 0 };
  if (p.role !== 'student') return { has: true, trial: false, until: Infinity };
  const now = Date.now();
  if (p.accessUntil && p.accessUntil > now) return { has: true, trial: false, until: p.accessUntil };
  const trialEnd = p.createdAt + PRICING.trialDays * DAY;
  if (trialEnd > now) return { has: true, trial: true, until: trialEnd };
  return { has: false, trial: false, until: Math.max(p.accessUntil ?? 0, trialEnd) };
}

/** Error code (auth/...) to a short key for the interface. */
export function errKey(e: unknown): string {
  const c = String((e as { code?: string })?.code ?? (e as Error)?.message ?? '');
  if (/email-already|exists/.test(c)) return 'errExists';
  if (/invalid-email/.test(c)) return 'errEmail';
  if (/weak-password/.test(c)) return 'errWeak';
  if (/wrong-password|invalid-credential|user-not-found|invalid-login/.test(c)) return 'errLogin';
  if (/too-many/.test(c)) return 'errTooMany';
  if (/network/.test(c)) return 'errNetwork';
  return 'errUnknown';
}

// ---- live lesson -----------------------------------------------------------------------------
export const newCode = () => {
  const chars = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
  const r = crypto.getRandomValues(new Uint32Array(6));
  return Array.from(r, (n) => chars[n % chars.length]).join('');
};
export const normCode = (c: string) => c.toUpperCase().replace(/[^A-Z0-9]/g, '').slice(0, 6);

interface LiveState {
  hosting: LiveDoc | null; // this device leads
  following: LiveDoc | null; // this device follows
  ended: boolean; // the followed lesson was ended by the tutor
}
let live: LiveState = { hosting: null, following: null, ended: false };
const lsubs = new Set<() => void>();
const setLive = (s: Partial<LiveState>) => {
  live = { ...live, ...s };
  sessionStorage.setItem('yusr.live', JSON.stringify({ h: live.hosting?.code, f: live.following?.code }));
  lsubs.forEach((l) => l());
};
export const useLive = () =>
  useSyncExternalStore(
    (l) => (lsubs.add(l), () => lsubs.delete(l)),
    () => live,
  );

const route = () => location.hash.replace(/^#/, '') || '/';
let unwatch: (() => void) | null = null;

function onHash() {
  if (live.hosting) {
    const r = route();
    if (r !== live.hosting.route) {
      live.hosting = { ...live.hosting, route: r };
      backend().then((b) => b.liveUpdate(live.hosting!.code, { route: r }));
    }
  }
}
window.addEventListener('hashchange', onHash);

export async function startLive(meetingUrl: string) {
  const b = await backend();
  const u = acc.user;
  if (!u) throw new Error('not-signed-in');
  const doc: LiveDoc = { code: newCode(), tutorUid: u.uid, tutorName: u.name, route: route(), meetingUrl, active: true };
  await b.liveCreate(doc);
  setLive({ hosting: doc, following: null });
  return doc.code;
}
export async function setLiveMeeting(meetingUrl: string) {
  if (!live.hosting) return;
  setLive({ hosting: { ...live.hosting, meetingUrl } });
  (await backend()).liveUpdate(live.hosting.code, { meetingUrl });
}
export async function endLive() {
  if (!live.hosting) return;
  const code = live.hosting.code;
  setLive({ hosting: null });
  (await backend()).liveUpdate(code, { active: false });
}
export async function joinLive(raw: string): Promise<boolean> {
  const code = normCode(raw);
  const b = await backend();
  const d = await b.liveGet(code);
  if (!d || !d.active) return false;
  unwatch?.();
  setLive({ following: d, hosting: null, ended: false });
  unwatch = b.liveWatch(code, (doc) => {
    if (!doc || !doc.active) {
      unwatch?.();
      unwatch = null;
      setLive({ following: null, ended: true });
      return;
    }
    setLive({ following: doc });
    if (doc.route && doc.route !== route()) location.hash = doc.route;
  });
  if (d.route !== route()) location.hash = d.route;
  return true;
}
export function leaveLive() {
  unwatch?.();
  unwatch = null;
  setLive({ following: null });
}
export const clearEnded = () => setLive({ ended: false });

// Re-attach after a page reload in the same tab.
try {
  const s = JSON.parse(sessionStorage.getItem('yusr.live') || '{}');
  if (s.f) joinLive(s.f);
  if (s.h)
    backend().then(async (b) => {
      const d = await b.liveGet(s.h);
      if (d?.active) setLive({ hosting: d });
    });
} catch {
  /* nothing to restore */
}
