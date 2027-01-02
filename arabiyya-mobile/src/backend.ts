// Accounts, roles, payments and live lessons.
//
// Roles: admin (the app owner), tutor (approved by the admin), student (anyone who signs up).
//   Firebase: users/{uid} profile, tutors/{uid} and admins/{uid} mark the roles (see firestore.rules).
//   Demo (no Firebase config): everything lives in this browser's localStorage; the first account
//   created becomes the admin, so the owner can try every screen.
// Live lesson: the tutor starts a lesson and gets a 6-letter code; students type the code and their
//   screen follows the tutor's (the tutor's page address is shared through liveSessions/{code}).
import type { LevelHow } from './level';
import type { Signup, SignupForm, SignupMarks, SignupPage } from './signup';
import { setSetting } from './store';
import { useSyncExternalStore } from 'react';
import { PRICING, TUTOR } from './config';
import type { Progress } from './store';
import type { Lesson } from './types';
import type { CLevel } from './custom';
import type { L } from './types';

export type Role = 'student' | 'tutor' | 'admin';
export type Plan = 'self' | 'tutor';
export interface Profile {
  uid: string;
  name: string;
  email: string;
  role: Role;
  co: boolean; // co-administrator: sees everyone, confirms payments; appointed by the admin
  tutorRequest: boolean; // an old request for the tutor role (nobody can send new ones)
  createdAt: number; // ms
  accessUntil: number | null; // ms; paid access switched on by a tutor / the admin
  free: number | null; // ms; access given free by the admin. Counts only while it equals accessUntil, so a confirmed payment ends it by itself
  paid: { at: number; note: string } | null; // an old "I've paid" notice (no longer sent)
  plan: Plan | null; // chosen on the Pricing page; choosing never opens access
  planAt: number | null;
  payAt: number | null; // pressed "Pay": waiting until a payment is confirmed
  planLog: { p: Plan; at: number }[]; // every choice, oldest first
  openTo: string; // "b1u03/2": open up to this lesson without payment ('' = only the free lessons)
  cutFrom: string | null; // the tutor who replaced the code: the student is disconnected until the new code is entered
  level: number | null; // 0 = alphabet, 1–4; -1 = «репетитор знает»; null = not asked yet (level.ts)
  levelHow: LevelHow | '';
  levelAt: number | null;
  startAt: string; // "b1u03/2": the lesson a tutor told the student to begin with
  tutorUid: string | null; // the student's tutor: set by the tutor's invitation link (or a lesson by code)
  groups: string[]; // ids of the tutor's groups the student is in
  hwRequired: boolean; // homework must be done before the next lesson opens (default: no)
  openLessons: string[]; // opened by the tutor in spite of that: "b1u05" (unit) or "b1u05/3"
}
/** One confirmed payment. Never deleted, only cancelled with a mark. */
export interface Payment {
  id: string;
  studentUid: string;
  studentName: string;
  tutorUid: string; // the student's tutor at that moment ('' = none)
  by: string;
  byName: string; // who confirmed it
  amount: number; // ₽
  prev: number | null; // access before the payment, put back when it is cancelled
  until: number;
  at: number;
  cancelled: boolean;
  cancelledName: string;
}
/** App-wide settings the admin changes in the app (settings/app). */
export interface AppInfo {
  payDetails: string; // where to transfer the money ('' = not filled in yet)
  rule: boolean; // the access rule is on: without payment only the first lessons are open
}
/** A tutor's invitation: a student who opens #/invite/<code> is tied to this tutor (and the group). */
export interface Invite {
  code: string;
  tutorUid: string;
  tutorName: string;
  groupId: string; // '' = personal invitation
  groupName: string;
}
/** A tutor's group of students; live = code of its running lesson ('' when none). */
export interface Group {
  id: string;
  tutorUid: string;
  name: string;
  invite: string;
  live: string;
}
/** A video a tutor added to a lesson (owner 2026-12-23): a link (YouTube, VK, Rutube, Drive…) or an
 *  uploaded file; thumb = picture URL or small data URL; all = shown to everyone (admin only). */
export interface LessonVideo {
  id: string;
  tutorUid: string;
  tutorName: string;
  unit: string;
  lesson: number;
  title: string;
  kind: 'link' | 'file';
  url: string;
  path: string; // storage path of an uploaded file ('' for links)
  thumb: string;
  questions: string[];
  all: boolean;
  at: number;
}
/** A planned lesson in the calendar. start = first time (ms, UTC); weekly lessons repeat every 7 days
 *  until "until" (0 = no end); "skip" = starts of single cancelled times. members = students who see it. */
export interface ClassPlan {
  id: string;
  tutorUid: string;
  tutorName: string;
  title: string; // e.g. "Мадина" or group name
  members: string[];
  groupId: string;
  start: number;
  minutes: number;
  weekly: boolean; // repeats (kept for old plans: weekly without every = 7 days)
  every?: number; // repeat step in days: 1–6, 7, 14; 0 = once
  until: number;
  skip: number[];
  route: string; // course lesson to open, e.g. "/lesson/b1u03/2" ('' = none)
  note: string;
  live: string; // live-lesson code while it runs
  liveAt?: number; // which date of a repeating lesson was started (its planned start, ms)
}
/** Homework a student sent to own tutor (the tutor's inbox). */
export interface Submission {
  id: string;
  tutorUid: string;
  studentUid: string;
  studentName: string;
  unit: string;
  lesson: number;
  title: string;
  // text and note are as the student saw them; i/heard/ws/vt/pct let every reader see them in their own language
  items: { text: string; done: boolean; note?: string; written?: string; i?: number; heard?: number[]; ws?: { speed?: number; type?: number }; vt?: string; pct?: number }[];
  at: number;
  status: 'new' | 'checked';
  comment: string;
  grade: string;
  checkedAt: number | null;
}
/** How students reach a tutor. The tutor fills it in at sign-up or on the Account page; empty = hidden. */
export interface TutorCard {
  name: string;
  telegram: string; // user name, without @
  whatsapp: string; // phone, digits only
  email: string;
  room?: string; // the tutor's standing video-call link (Zoom personal room, Telemost, Telegram…)
}
/** Homework a tutor gave one student: a lesson's homework step, with a due date. The ticks are the
 *  student's own homework ticks (progress.hw), so the tutor sees them without anything being sent. */
export interface Assignment {
  id: string;
  tutorUid: string;
  tutorName: string;
  studentUid: string;
  studentName: string;
  unit: string;
  lesson: number;
  step: number; // the homework step in that lesson
  title: string; // "Level 1 · Unit 2 · Lesson 3"
  items: L[]; // the tasks, copied so the inbox shows them without loading the lesson
  due: number | null; // ms, end of the due day
  note: string;
  createdAt: number;
}
export interface LiveDoc {
  code: string;
  tutorUid: string;
  tutorName: string;
  route: string;
  meetingUrl: string;
  active: boolean;
  groupId?: string; // a group's lesson: its members get "Join" without the code
  classId?: string; // the calendar lesson it was started from
  title?: string; // who the lesson is with: the student's or the group's name ('' = not known yet)
  inv?: string; // the tutor's invitation code: a student without a tutor gets this one
  startedAt?: number; // ms
  at?: number; // ms, the last change
  dr?: boolean; // the tutor may open levels that are still being checked: in this lesson the student sees them too
  act?: LiveActs; // the tutor's latest actions (play, flip, pick…)
  sact?: LiveActs; // the students' latest actions
}
/** A tutor's invitation to a lesson in a student's inbox (messages/{code}_{studentUid}). */
export interface Message {
  id: string;
  tutorUid: string;
  tutorName: string;
  studentUid: string;
  code: string; // the lesson
  at: number;
  readAt: number | null;
}
/** A student in a live lesson (liveSessions/{code}/who/{uid}); only the lesson's tutor reads it. */
export interface LiveWho {
  uid: string;
  name: string;
  on: boolean;
  n: number; // grows with every sign of life
}
/** One student's time in one live lesson (lessonTime/{code}_{studentUid}); written by the student's app. */
export interface LessonTime {
  code: string;
  tutorUid: string;
  tutorName: string;
  studentUid: string;
  studentName: string;
  from: number;
  at: number; // the last addition
  sec: number; // seconds both were there
}
/** A tutor's price of an hour (₽) and the owner's percentage, from a day on; only the admin writes it. */
export interface Terms {
  from: number;
  price: number;
  pct: number;
}
/** The commission a tutor has paid for a month ("2026-12"). */
export interface Bill {
  tutorUid: string;
  month: string;
  amount: number;
}
/** A student's answer about a lesson: only the admin reads it, never the tutor. */
export interface LessonAnswer {
  id: string; // {code}_{studentUid} or {classId}-{start}_{studentUid}
  kind: 'time' | 'plan';
  classId: string;
  tutorUid: string;
  studentUid: string;
  studentName: string;
  ans: 'yes' | 'no' | 'other' | 'none'; // recorded lesson: yes / no; planned one: held elsewhere / not held
  on: number; // the lesson
}
/** One action: k = route-scoped key (or *name for the whole app), v = JSON value, s = it is a state (only
 *  its latest value matters), not an event. */
export interface LiveAct {
  id: string;
  k: string;
  v: string;
  s?: 1;
}
/** Who sent the actions (uid, device, from the tutor's side) and the sender's last few. */
export interface LiveActs {
  by: string;
  d: string;
  t: boolean;
  l: LiveAct[];
}

/** «Записаться на пробный урок»: one request per person, read by the admin. */
export interface TrialRequest {
  uid: string;
  name: string;
  contact: string;
  when: string;
  at: number;
  done: boolean; // the admin has got in touch
}

export const GONE = 'yusr.gone'; // sessionStorage: this login belonged to a deleted account
export interface Impl {
  watchAuth(cb: (p: Profile | null) => void): void;
  signUp(name: string, email: string, password: string): Promise<void>;
  signIn(email: string, password: string): Promise<void>;
  signOut(): Promise<void>;
  resetPassword(email: string): Promise<void>;
  refresh(): Promise<void>;
  choosePlan(plan: Plan, pay: boolean): Promise<void>; // the signed-in student
  confirmPayment(u: Profile, amount: number, until: number): Promise<void>; // opens access
  cancelPayment(p: Payment): Promise<void>;
  listPayments(studentUid?: string): Promise<Payment[]>; // newest first; tutor: own students'
  getAppInfo(): Promise<AppInfo>;
  saveAppInfo(d: Partial<AppInfo>): Promise<void>; // the admin
  setCoAdmin(uid: string, yes: boolean): Promise<void>; // the admin
  saveMyLevel(level: number, how: 'test' | 'zero' | 'tutor'): Promise<void>; // the signed-in student
  setLevel(uid: string, level: number, startAt: string): Promise<void>; // the student's tutor, the (co-)admin
  deleteUser(uid: string): Promise<void>; // the admin: a student with everything of theirs (not payments and lesson time)
  setOpenTo(uid: string, where: string): Promise<void>; // the student's tutor, the (co-)admin
  listUsers(all?: boolean): Promise<Profile[]>; // own students; the admin (and with all = true the co-admin): everyone
  setAccess(uid: string, until: number | null): Promise<void>;
  setFree(uid: string, until: number): Promise<void>; // the admin: free access, never counted as a payment
  setTutor(uid: string, yes: boolean): Promise<void>;
  setHwRequired(uid: string, on: boolean): Promise<void>; // the student's tutor or the admin
  openLesson(uid: string, where: string, open: boolean): Promise<void>; // one lesson or unit out of turn
  liveCreate(doc: LiveDoc): Promise<void>;
  liveUpdate(code: string, data: Partial<LiveDoc>): Promise<void>;
  liveWatch(code: string, cb: (d: LiveDoc | null) => void): () => void;
  liveGet(code: string): Promise<LiveDoc | null>;
  liveHere(code: string, on: boolean, name: string): Promise<void>; // the student: I'm in this lesson / I left
  liveWatchWho(code: string, cb: (w: LiveWho[]) => void): () => void; // the lesson's tutor
  // The time of lessons and the owner's commission (lessontime.ts, commission.ts)
  hostBeat(code: string): Promise<void>; // the lesson's tutor: I'm here
  watchHost(code: string, cb: (at: number) => void): () => void; // the student: the tutor's last sign (0 = none)
  timeStart(code: string, tutorUid: string, tutorName: string, name: string): Promise<number>; // seconds counted so far
  timeBeat(code: string, sec: number): Promise<void>;
  lessonTimes(): Promise<LessonTime[]>; // the admin: all; a tutor and a student: own
  lessonAnswers(): Promise<LessonAnswer[]>; // the admin: all; a student: own
  answerLesson(x: Omit<LessonAnswer, 'studentUid' | 'studentName'>): Promise<void>;
  isAdminUid(uid: string): Promise<boolean>;
  listTerms(): Promise<Record<string, Terms[]>>; // by tutor; a tutor: only own
  saveTerms(tutorUid: string, log: Terms[]): Promise<void>; // the admin
  listBills(): Promise<Bill[]>; // the admin: all; a tutor: own
  setBill(tutorUid: string, month: string, amount: number): Promise<void>; // the admin; 0 takes the mark off
  sendTrial(contact: string, when: string): Promise<void>; // the signed-in person; a second one replaces the first
  myTrial(): Promise<TrialRequest | null>;
  listTrials(): Promise<TrialRequest[]>; // the admin, newest first
  setTrialDone(uid: string, done: boolean): Promise<void>; // the admin
  // «Запись на обучение» (signup.ts)
  getSignupPage(tutorUid: string): Promise<SignupPage | null>; // anyone with the link
  saveSignupPage(p: Omit<SignupPage, 'tutorUid' | 'tutorName'>): Promise<void>; // the signed-in tutor's own
  sendSignup(tutorUid: string, people: SignupForm[]): Promise<void>; // no account needed
  watchSignups(cb: (l: Signup[]) => void): () => void; // the signed-in tutor's requests, newest first
  markSignups(ids: string[], m: SignupMarks): Promise<void>;
  deleteSignup(id: string): Promise<void>;
  getTutorCard(uid: string): Promise<TutorCard | null>;
  setTutorCard(card: TutorCard): Promise<void>; // the signed-in tutor's own card
  loadProgress(): Promise<Partial<Progress> | null>; // the signed-in user's progress on the server
  saveProgress(p: Progress): Promise<void>;
  // Tutor area: levels made by tutors (students get published ones only) and their pictures
  /** Tutor-made levels this person may see: admin all; tutor own + the admin's published; student (with access) the admin's and own tutor's published. */
  listLevels(p: Profile | null): Promise<CLevel[]>;
  saveLevel(lv: CLevel): Promise<string>; // returns the id (new level: lv.id === '')
  deleteLevel(id: string): Promise<void>;
  // Admin's corrections to the ready-made course: the whole edited lessons list of one unit (null = none)
  // ("_b1" = the level's own additions: new units and the lesson lists of changed units)
  getOverride<T = Lesson[]>(id: string): Promise<T | null>;
  saveOverride(id: string, data: unknown): Promise<void>; // null deletes
  saveImage(dataUrl: string): Promise<string>; // returns "cimg:<id>"
  getImage(id: string): Promise<string | null>; // data URL
  // Homework given to a student
  createAssignment(a: Omit<Assignment, 'id' | 'createdAt'>): Promise<void>;
  listAssignments(studentUid: string): Promise<Assignment[]>;
  deleteAssignment(id: string): Promise<void>;
  progressOf(uid: string): Promise<Partial<Progress> | null>; // tutors: a student's progress
  // Invitations, groups, the tutor's inbox
  setStudentTutor(uid: string, tutorUid: string | null): Promise<void>; // the admin moves a student
  myInvite(): Promise<string>; // the signed-in tutor's personal invitation code (made once)
  newInvite(): Promise<string>; // the tutor's new code: every student is disconnected, old codes (the groups' too) stop working
  listCut(): Promise<Profile[]>; // students who have not entered the new code yet
  getInvite(code: string): Promise<Invite | null>;
  acceptInvite(inv: Invite): Promise<void>; // the signed-in student: this tutor (and group)
  listGroups(): Promise<Group[]>; // own groups (the admin: all)
  saveGroup(g: { id?: string; name: string }): Promise<string>;
  deleteGroup(id: string): Promise<void>;
  setInGroup(studentUid: string, groupId: string, inside: boolean): Promise<void>;
  setGroupLive(groupId: string, code: string): Promise<void>;
  watchGroups(ids: string[], cb: (g: Group[]) => void): () => void;
  // Calendar: a tutor's own plans (admin: all); a student's = where he is a member
  watchClasses(cb: (c: ClassPlan[]) => void): () => void;
  sendInvite(code: string, studentUid: string): Promise<void>; // the lesson's tutor, to an own student
  watchMessages(cb: (m: Message[]) => void, code?: string): () => void; // the student's inbox; with a code: what the tutor sent for that lesson
  readMessage(id: string): Promise<void>;
  inboxSeen(): Promise<number>; // when the student last opened the inbox (0 = never)
  setInboxSeen(): Promise<void>;
  saveClass(c: Omit<ClassPlan, 'id'> & { id?: string }): Promise<string>;
  deleteClass(id: string): Promise<void>;
  /** videos of a lesson that I may see (mine, my tutor's, the ones for everyone) */
  lessonVideos(unit: string, lesson: number): Promise<LessonVideo[]>;
  /** videos I added (admin: all) */
  getVideo(id: string): Promise<LessonVideo | null>; // null = gone or not for me
  saveVideo(v: Omit<LessonVideo, 'id' | 'at'> & { id?: string }): Promise<string>;
  deleteVideo(v: LessonVideo): Promise<void>;
  deleteVideoFile(path: string): Promise<void>;
  /** upload a video file; returns its URL and storage path */
  uploadVideo(file: File, onProgress: (pct: number) => void): Promise<{ url: string; path: string }>;
  setClassLive(id: string, code: string, at?: number): Promise<void>;
  sendSubmission(s: Omit<Submission, 'id' | 'at' | 'status' | 'comment' | 'grade' | 'checkedAt'>): Promise<void>;
  listSubmissions(asTutor: boolean, onlyNew?: boolean): Promise<Submission[]>;
  /** works one student sent (admin: all of them; tutor: those sent to this tutor) */
  submissionsOf(studentUid: string): Promise<Submission[]>;
  checkSubmission(id: string, comment: string, grade: string): Promise<void>;
  // Extra materials of a lesson (PDF, Word) that tutors upload; "lesson" = "b1u01~3"
  listFiles(lesson: string): Promise<LessonFile[]>;
  uploadFile(lesson: string, name: string, type: string, data: string, onPart?: (done: number, all: number) => void, common?: boolean): Promise<void>; // data = base64
  fileData(f: LessonFile): Promise<string>; // base64
  deleteFile(f: LessonFile): Promise<void>;
}

export interface LessonFile {
  id: string;
  lesson: string;
  name: string;
  type: string; // MIME type
  size: number; // bytes
  parts: number;
  by: string;
  at: number;
  common?: boolean; // uploaded by the admin: every student sees it; otherwise only the uploader's students
}

// ---- account state -------------------------------------------------------------------------
let impl: Promise<Impl> | null = null;
export const backend = () =>
  (impl ??= (import.meta.env.VITE_DEMO ? import('./backend-demo') : import('./backend-firebase')).then((m) => {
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
  const other = acc.ready && acc.user?.uid !== a.user?.uid;
  acc = a;
  if (other) dropLive();
  subs.forEach((l) => l());
};
const sub = (l: () => void) => {
  subs.add(l);
  backend();
  return () => subs.delete(l);
};
export const useAccount = () => useSyncExternalStore(sub, () => acc);
/** The account once it is known (null = signed out). */
export const accountReady = () =>
  new Promise<Profile | null>((res) => {
    if (acc.ready) return res(acc.user);
    const l = () => {
      if (!acc.ready) return;
      subs.delete(l);
      res(acc.user);
    };
    subs.add(l);
    backend();
  });
/** Account changes outside React (progress sync). ready = false until the account check answered. */
export function onAccount(f: (p: Profile | null, ready: boolean) => void) {
  const l = () => f(acc.user, acc.ready);
  subs.add(l);
  backend();
  l();
  return () => subs.delete(l);
}

// ---- tutor contacts ---------------------------------------------------------------------------
export const cleanCard = (c: TutorCard): TutorCard => ({
  name: c.name.trim().slice(0, 80),
  telegram: c.telegram.trim().replace(/^(https?:\/\/)?(t\.me\/|telegram\.me\/)?@?/i, '').replace(/[^A-Za-z0-9_]/g, '').slice(0, 40),
  whatsapp: c.whatsapp.replace(/\D/g, '').slice(0, 20),
  email: c.email.trim().slice(0, 100),
  room: (c.room ?? '').trim().slice(0, 300),
});
/** Built-in contacts from config.ts: used when a student has no tutor yet, or the tutor left no card. */
export const DEFAULT_CARD: TutorCard = { name: TUTOR.name, telegram: TUTOR.telegram, whatsapp: TUTOR.whatsapp, email: TUTOR.email };
const cards = new Map<string, Promise<TutorCard | null>>();
export function tutorCard(uid: string, fresh = false) {
  if (fresh || !cards.has(uid)) cards.set(uid, backend().then((b) => b.getTutorCard(uid)).catch(() => null));
  return cards.get(uid)!;
}
export const hasContacts = (c: TutorCard | null) => !!c && !!(c.telegram || c.whatsapp || c.email);

/** The admin or the co-admin: sees every student and payment. */
export const isBoss = (p: Profile | null) => !!p && (p.role === 'admin' || p.co);

export const DAY = 86400000;
/** Free access without an end date. */
export const FOREVER = Date.UTC(2100, 0, 1);
export function accessInfo(p: Profile | null): { has: boolean; trial: boolean; until: number; free?: boolean } {
  if (!p) return { has: false, trial: false, until: 0 };
  if (p.role !== 'student') return { has: true, trial: false, until: Infinity };
  const now = Date.now();
  if (p.accessUntil && p.accessUntil > now) return { has: true, trial: false, until: p.accessUntil, free: p.free === p.accessUntil };
  const trialEnd = p.createdAt + PRICING.trialDays * DAY;
  if (trialEnd > now) return { has: true, trial: true, until: trialEnd };
  return { has: false, trial: false, until: Math.max(p.accessUntil ?? 0, trialEnd) };
}

/** The tutor this student is disconnected from since the code was replaced ('' = none). */
export const cutTutor = (p: Profile | null) => (p?.role === 'student' && p.cutFrom && p.cutFrom !== p.tutorUid ? p.cutFrom : '');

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
  unsent?: boolean; // the invitation did not reach the student: the code has to be sent
}
let live: LiveState = { hosting: null, following: null, ended: false };
const lsubs = new Set<() => void>();
export const subscribeLive = (l: () => void) => (lsubs.add(l), () => lsubs.delete(l));
export const liveNow = () => live;
const HOSTED = 'yusr.hosted'; // the lesson this device leads: offered again after the tab was closed
const setLive = (s: Partial<LiveState>) => {
  live = { ...live, ...s };
  sessionStorage.setItem('yusr.live', JSON.stringify({ h: live.hosting?.code, f: live.following?.code }));
  if (live.hosting) localStorage.setItem(HOSTED, live.hosting.code);
  lsubs.forEach((l) => l());
};
export const useLive = () =>
  useSyncExternalStore(
    (l) => (lsubs.add(l), () => lsubs.delete(l)),
    () => live,
  );
/** A lesson nobody touched for this long is over, even if it was never ended. */
const LIVE_MAX = 12 * 3600000;
export const isRunning = (d: LiveDoc | null | undefined): boolean => !!d && d.active && (!d.at || Date.now() - d.at < LIVE_MAX);

const route = () => location.hash.replace(/^#/, '') || '/';
/** Pages both screens share. The rest (account, students, payments, calendar…) is private: going there
 *  takes nobody along. */
const COMMON = /^\/(\?.*)?$|^\/(course|book|unit|lesson|words|grammar|forms)([/?]|$)/;
const isCommon = (r: string) => COMMON.test(r);
let unwatch: (() => void) | null = null;
let hostUnwatch: (() => void) | null = null;

// ---- one lesson, two screens (owner 2026-12-28: tutor and student fully in step) ----
// One-to-one: pages, actions and scrolling go both ways. In a group the tutor leads: a student's
// actions reach the tutor only, and nobody follows a student's pages.
const DEV = Math.random().toString(36).slice(2, 10); // this tab
const KEEP = 14; // actions kept in the lesson doc, so that a skipped update loses nothing
const MAX = 200000; // characters
let actN = 0;
let sent: LiveAct[] = [];
let flush = 0;
const seen = new Set<string>();
const actSubs = new Map<string, Set<(v: unknown) => void>>();
const recent = new Map<string, { v: unknown; at: number; run?: boolean }>(); // run = take it even without replay
const states = new Map<string, unknown>(); // the lesson's shared states: a page opened again shows them as they were
const liveCode = () => live.hosting?.code ?? live.following?.code ?? '';
export const inLive = () => !!(live.hosting || live.following);
const isGroup = () => !!(live.hosting ?? live.following)?.groupId;
/** Does what this person does show on the other screen? (a student in a group: only answers, to the tutor) */
export const sharesView = () => !!live.hosting || (!!live.following && !live.following.groupId);
/** A student of a group: draws on the common board, the tutor's app passes it on to the others. */
export const isGuest = () => !!live.following?.groupId;
export const leadsGroup = () => !!live.hosting?.groupId;
export const sharedState = (k: string) => (inLive() ? states.get(k) : undefined);
export const hasShared = (k: string) => inLive() && states.has(k);
/** Remembers a state that was sent as separate events (the board), for someone who comes back. */
export const noteState = (k: string, v: unknown) => void (inLive() && (v === null ? states.delete(k) : states.set(k, v)));
function freshActs() {
  sent = [];
  states.clear();
  recent.clear();
  mine.clear();
}
/** Remember the actions already in a lesson doc, so joining does not replay them. */
const seedActs = (d: LiveDoc | null) => [d?.act, d?.sact].forEach((x) => x?.l?.forEach((a) => seen.add(a.id)));
/** Sends an action to the others in the live lesson (does nothing outside one). */
export function sendAct(k: string, v: unknown, state = false) {
  if (!liveCode() || !acc.user) return;
  const a: LiveAct = { id: `${DEV}${++actN}`, k, v: JSON.stringify(v ?? null), ...(state ? { s: 1 as const } : {}) };
  seen.add(a.id);
  if (state) states.set(k, v ?? null);
  sent = [...sent.filter((x) => !(state && x.k === k)), a].slice(-KEEP);
  while (sent.length > 1 && sent.reduce((n, x) => n + x.v.length, 0) > MAX) sent = sent.slice(1);
  if (!flush) flush = window.setTimeout(flushActs, 40); // several actions of one tap go together
}
function flushActs() {
  flush = 0;
  const code = liveCode();
  const u = acc.user;
  if (!code || !u || !sent.length) return;
  const acts: LiveActs = { by: u.uid, d: DEV, t: !!live.hosting, l: sent };
  backend().then((b) => b.liveUpdate(code, live.hosting ? { act: acts } : { sact: acts }).catch(() => {}));
}
/** The page an action belongs to ('' = none). */
const actRoute = (a: LiveAct) => {
  if (a.k === '*nav') return String(JSON.parse(a.v));
  if (a.k.startsWith('*')) return '';
  const [p, q] = a.k.split('|');
  return p + (q ? '?' + q : '');
};
let applied = ''; // the address just opened because the other side is there: not sent back
const mine = new Map<string, number>(); // pages this student has just opened: the tutor's doc repeats them
function goTo(r: string) {
  if (!r || r === route()) return;
  applied = r;
  location.hash = r;
}
function dispatch(k: string, v: unknown, later: boolean) {
  const l = actSubs.get(k);
  if (later && k.includes('|')) recent.set(k, { v, at: Date.now(), run: true });
  else if (l?.size) {
    recent.delete(k);
    l.forEach((f) => f(v));
  } else recent.set(k, { v, at: Date.now() });
}
function take(d: LiveDoc, a: LiveActs | undefined) {
  if (!a || a.d === DEV) return;
  const host = !!live.hosting;
  const weak = !!d.groupId && !a.t; // a student in a group
  if (weak && !host) return;
  const fresh = (a.l ?? []).filter((x) => !seen.has(x.id));
  if (!fresh.length) return;
  fresh.forEach((x) => seen.add(x.id));
  // go where the other one is first; the actions then run there as soon as the page is up
  let to = '';
  if (a.t && !host) to = fresh.some((x) => actRoute(x) === d.route) ? d.route : '';
  else if (host && !weak && isCommon(route())) to = fresh.map(actRoute).filter(Boolean).pop() ?? '';
  const away = !!to && isCommon(to) && to !== route();
  if (away) goTo(to);
  for (const x of fresh) {
    if (x.k === '*nav') continue;
    let v: unknown;
    try {
      v = JSON.parse(x.v);
    } catch {
      continue;
    }
    if (x.k === '*ask') {
      // someone has just come (or reloaded the page): tell what is open on this page
      if (!host && (!a.t || d.groupId)) continue;
      const here = scope();
      const now = [...states].filter(([k]) => k.startsWith(here) || k === '*board');
      if (now.length) sendAct('*state', now);
      continue;
    }
    if (x.k === '*state') {
      if (weak) continue;
      for (const [k, s] of v as [string, unknown][]) {
        if (k !== '*board') states.set(k, s);
        dispatch(k, s, false);
      }
      continue;
    }
    if (weak && x.k.startsWith('*') && x.k !== '*say' && x.k !== '*board') continue;
    if (x.s) states.set(x.k, v);
    dispatch(x.k, v, away);
  }
}
function onActs(d: LiveDoc) {
  take(d, d.act);
  take(d, d.sact);
}
/** The start of every key of the page on the screen. */
export const scope = () => {
  const [p, q = ''] = route().split('?');
  return `${p}|${q}|`;
};
/** Listens for the others' actions on key k. replay: also take one that came in the last 3 s
 *  (it may arrive just before this block opens on the new page). */
export function onAct(k: string, f: (v: unknown) => void, replay = true) {
  if (!actSubs.has(k)) actSubs.set(k, new Set());
  actSubs.get(k)!.add(f);
  const r = recent.get(k);
  if (r && (replay || r.run) && Date.now() - r.at < (r.run ? 8000 : 3000)) {
    if (r.run) recent.delete(k);
    queueMicrotask(() => f(r.v));
  }
  return () => {
    actSubs.get(k)?.delete(f);
  };
}
function watchHost(b: Impl, code: string) {
  hostUnwatch?.();
  hostUnwatch = b.liveWatch(code, (doc) => doc && live.hosting && onActs(doc));
}

function onHash() {
  const r = route();
  const echo = r === applied;
  applied = '';
  if (!isCommon(r)) return;
  if (live.hosting) {
    if (r === live.hosting.route) return;
    live.hosting = { ...live.hosting, route: r };
    backend().then((b) => live.hosting && b.liveUpdate(live.hosting.code, { route: r }).catch(() => {}));
  } else if (live.following && !echo && !isGroup()) {
    mine.set(r, Date.now());
    sendAct('*nav', r);
  }
}
window.addEventListener('hashchange', onHash);

// ---- who is in the lesson ----
let who: LiveWho[] = [];
const seenAt = new Map<string, { n: number; at: number }>(); // when each sign of life arrived (own clock)
const wsubs = new Set<() => void>();
let whoUnwatch: (() => void) | null = null;
let whoTick = 0;
const HERE = 30000; // a student's sign of life, ms
const setWho = (w: LiveWho[]) => ((who = w), wsubs.forEach((l) => l()));
/** Students of the lesson this device leads; on = in the lesson right now. */
export const useLiveWho = () =>
  useSyncExternalStore(
    (l) => (wsubs.add(l), () => wsubs.delete(l)),
    () => who,
  );
function watchWho(b: Impl | null, code = '') {
  whoUnwatch?.();
  whoUnwatch = null;
  clearInterval(whoTick);
  seenAt.clear();
  setWho([]);
  if (!b) return;
  let raw: LiveWho[] = [];
  const show = () => {
    const next = raw.map((w) => ({ ...w, on: w.on && Date.now() - (seenAt.get(w.uid)?.at ?? 0) < HERE * 2.5 }));
    if (JSON.stringify(next.map((w) => [w.uid, w.name, w.on])) !== JSON.stringify(who.map((w) => [w.uid, w.name, w.on]))) setWho(next);
  };
  whoUnwatch = b.liveWatchWho(code, (w) => {
    w.forEach((x) => seenAt.get(x.uid)?.n !== x.n && seenAt.set(x.uid, { n: x.n, at: Date.now() }));
    raw = w;
    show();
  });
  whoTick = window.setInterval(show, 10000);
}
let hereTick = 0;
function here(code: string) {
  clearInterval(hereTick);
  const beat = (on: boolean) => acc.user && backend().then((b) => b.liveHere(code, on, acc.user!.name).catch(() => {}));
  beat(true);
  hereTick = window.setInterval(() => document.visibilityState === 'visible' && beat(true), HERE);
}
function gone(code: string) {
  clearInterval(hereTick);
  if (acc.user) backend().then((b) => b.liveHere(code, false, acc.user!.name).catch(() => {}));
}
document.addEventListener('visibilitychange', () => {
  // back from the call app: the tutor sees it at once
  if (document.visibilityState === 'visible' && live.following) here(live.following.code);
});

/** Someone else signed in (or this person signed out) in this tab: the lesson on the screen is not theirs.
 *  The lesson itself goes on; its tutor comes back to it after signing in. */
function dropLive() {
  unwatch?.();
  unwatch = null;
  hostUnwatch?.();
  hostUnwatch = null;
  clearInterval(hereTick);
  watchWho(null);
  freshActs();
  setLive({ hosting: null, following: null, ended: false });
}
function lead(b: Impl, doc: LiveDoc) {
  freshActs();
  setLive({ hosting: doc, following: null, ended: false, unsent: false });
  watchHost(b, doc.code);
  watchWho(b, doc.code);
  sendAct('*ask', 1);
}
/** Takes the marks of an ended lesson off its calendar card and its group. */
function clearMarks(b: Impl, d: LiveDoc) {
  if (d.groupId) b.setGroupLive(d.groupId, '').catch(() => {});
  if (d.classId) b.setClassLive(d.classId, '').catch(() => {});
}
export interface StartOpts {
  route?: string;
  classId?: string;
  at?: number; // the date of the calendar lesson that is started
  title?: string;
  student?: string; // an own student: gets the invitation at once
  running?: string; // the code on the card: a lesson that still runs goes on instead of a second one
}
export async function startLive(meetingUrl: string, groupId = '', opts: StartOpts = {}) {
  const b = await backend();
  const u = acc.user;
  if (!u) throw new Error('not-signed-in');
  if (opts.running && (await resumeLive(opts.running))) return opts.running;
  if (live.hosting) await endLive(); // one lesson at a time
  if (opts.route && opts.route !== route()) location.hash = opts.route;
  const now = Date.now();
  const inv = await b.myInvite().catch(() => '');
  const doc: LiveDoc = { code: newCode(), tutorUid: u.uid, tutorName: u.name, route: opts.route || (isCommon(route()) ? route() : '/'), meetingUrl, active: true, groupId, classId: opts.classId ?? '', title: opts.title ?? '', inv, startedAt: now, at: now, dr: isBoss(u) };
  await b.liveCreate(doc);
  if (groupId) await b.setGroupLive(groupId, doc.code).catch(() => {});
  if (doc.classId) await b.setClassLive(doc.classId, doc.code, opts.at).catch(() => {});
  lead(b, doc);
  setSetting('mode', 'tutor');
  if (opts.student) await b.sendInvite(doc.code, opts.student).catch(() => setLive({ unsent: true }));
  return doc.code;
}
/** Leads a lesson again that this tutor started earlier (closed tab, another tab). false = it is over. */
export async function resumeLive(code: string) {
  if (live.hosting?.code === code) return true;
  const b = await backend();
  const d = await b.liveGet(code);
  if (!d || !isRunning(d) || d.tutorUid !== acc.user?.uid) return false;
  seedActs(d);
  if (d.route && d.route !== route()) location.hash = d.route;
  lead(b, d);
  return true;
}
/** Ends one's own lesson that this tab does not lead. */
export async function endOther(d: LiveDoc) {
  const b = await backend();
  await b.liveUpdate(d.code, { active: false }).catch(() => {});
  clearMarks(b, d);
  if (localStorage.getItem(HOSTED) === d.code) localStorage.removeItem(HOSTED);
}
export const hostedCode = () => localStorage.getItem(HOSTED) ?? '';
export async function setLiveMeeting(meetingUrl: string) {
  if (!live.hosting) return;
  setLive({ hosting: { ...live.hosting, meetingUrl } });
  (await backend()).liveUpdate(live.hosting.code, { meetingUrl });
}
export async function endLive() {
  const d = live.hosting;
  if (!d) return;
  setLive({ hosting: null });
  hostUnwatch?.();
  hostUnwatch = null;
  watchWho(null);
  await endOther(d);
}
export async function joinLive(raw: string): Promise<boolean> {
  const code = normCode(raw);
  if (live.following?.code === code) return true;
  const b = await backend();
  const d = await b.liveGet(code);
  if (!d || !isRunning(d)) return false;
  if (live.following) gone(live.following.code);
  unwatch?.();
  seedActs(d);
  freshActs();
  setLive({ following: d, hosting: null, ended: false });
  setSetting('mode', 'tutor');
  unwatch = b.liveWatch(code, (doc) => {
    if (!doc || !doc.active) {
      unwatch?.();
      unwatch = null;
      clearInterval(hereTick);
      setLive({ following: null, ended: true });
      return;
    }
    const was = live.following?.route;
    setLive({ following: doc });
    onActs(doc);
    // the tutor opened another page. Only a real move counts: this fires for every change in the lesson
    if (doc.route === was || !isCommon(doc.route)) return;
    const own = mine.get(doc.route);
    mine.delete(doc.route);
    if (own && Date.now() - own < 4000) return; // the tutor's screen came along to a page this student opened
    mine.clear();
    goTo(doc.route);
  });
  here(code);
  goTo(isCommon(d.route) ? d.route : '/');
  sendAct('*ask', 1);
  // a student without a tutor gets this one (another tutor is never replaced)
  const u = acc.user;
  // (after the code was replaced only the new code brings the student back)
  if (u && u.role === 'student' && !u.tutorUid && u.cutFrom !== d.tutorUid && d.inv)
    b.getInvite(d.inv)
      .then(async (i) => {
        if (i?.tutorUid !== d.tutorUid) return;
        await b.acceptInvite(i);
        await b.refresh();
      })
      .catch(() => {});
  return true;
}
export function leaveLive() {
  if (live.following) gone(live.following.code);
  unwatch?.();
  unwatch = null;
  setLive({ following: null });
}
export const clearEnded = () => setLive({ ended: false });

// Re-attach after a page reload in the same tab.
try {
  const s = JSON.parse(sessionStorage.getItem('yusr.live') || '{}');
  if (s.f) accountReady().then(() => joinLive(s.f));
  if (s.h)
    accountReady().then(async (u) => {
      const b = await backend();
      const d = await b.liveGet(s.h);
      if (d && isRunning(d) && d.tutorUid === u?.uid) {
        seedActs(d);
        lead(b, d);
      }
    });
} catch {
  /* nothing to restore */
}
