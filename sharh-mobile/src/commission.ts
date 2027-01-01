// The owner's commission from tutors (2026-12-30): money goes from the student to the tutor, the app
// counts how much of it the tutor owes. One lesson = one student's time in one live lesson.
import type { Bill, ClassPlan, LessonAnswer, LessonTime, Terms } from './backend';
import { times as planTimes } from './classes';

export const START_PCT = 10; // what the form offers for a tutor without terms
export const MIN_SEC = 300; // shorter connections do not count
const H = 3600000;
const D = 24 * H;
/** Days and months are counted in Moscow time for everyone, so that both sides see the same sums. */
export const dayStart = (t: number) => Math.floor((t + 3 * H) / D) * D - 3 * H;
export const monthOf = (t: number) => new Date(t + 3 * H).toISOString().slice(0, 7);

/** The terms of the lesson's day: a later change does not touch earlier lessons. */
export function termsAt(log: Terms[], t: number): Terms | null {
  const past = log.filter((x) => x.from <= t);
  return past[past.length - 1] ?? log[0] ?? null;
}
/** New terms from today on (a second change on the same day replaces the first). */
export const withTerms = (log: Terms[], price: number, pct: number): Terms[] => {
  const from = dayStart(Date.now());
  return [...log.filter((x) => x.from < from), { from, price, pct }];
};
export const minutes = (l: LessonTime) => Math.floor(l.sec / 60);
export interface Row {
  uid: string;
  name: string;
  n: number;
  min: number;
  sum: number; // the commission
  full: number; // what the student paid the tutor
}
export interface Account {
  rows: Row[];
  n: number;
  min: number;
  sum: number;
  full: number;
}
export function account(list: LessonTime[], log: Terms[], month: string): Account {
  const by = new Map<string, Row>();
  for (const l of list) {
    if (l.sec < MIN_SEC || monthOf(l.from) !== month) continue;
    const r = by.get(l.studentUid) ?? { uid: l.studentUid, name: l.studentName, n: 0, min: 0, sum: 0, full: 0 };
    const t = termsAt(log, l.from);
    const full = t ? (minutes(l) / 60) * t.price : 0;
    by.set(l.studentUid, { ...r, n: r.n + 1, min: r.min + minutes(l), full: r.full + full, sum: r.sum + (full * (t?.pct ?? 0)) / 100 });
  }
  const rows = [...by.values()].sort((x, y) => y.min - x.min);
  const all = (k: 'n' | 'min' | 'sum' | 'full') => rows.reduce((a, r) => a + r[k], 0);
  return { rows, n: all('n'), min: all('min'), sum: Math.round(all('sum')), full: Math.round(all('full')) };
}
export const paidFor = (bills: Bill[], tutorUid: string, month: string) => bills.find((x) => x.tutorUid === tutorUid && x.month === month)?.amount ?? 0;

/** Was there a lesson in Sharh around the planned time? */
const held = (list: LessonTime[], c: ClassPlan, at: number, student: string) =>
  list.some((l) => l.studentUid === student && l.tutorUid === c.tutorUid && l.sec >= MIN_SEC && l.from > at - 2 * H && l.from < at + c.minutes * 60000 + 2 * H);
export const planKey = (c: ClassPlan, at: number) => `${c.id}-${at}`;

/** What the inbox asks a student about the last seven days. */
export interface Question {
  id: string; // of the answer
  kind: 'time' | 'plan';
  tutorUid: string;
  tutorName: string;
  on: number;
  min: number;
  classId: string;
}
export function questions(me: string, list: LessonTime[], answers: LessonAnswer[], classes: ClassPlan[], since: number, admins: string[]): Question[] {
  const now = Date.now();
  const from = Math.max(since, now - 7 * D);
  const done = new Set(answers.map((x) => x.id));
  const out: Question[] = [];
  for (const l of list)
    if (l.sec >= MIN_SEC && l.from >= from && now - l.at > 10 * 60000 && !admins.includes(l.tutorUid))
      out.push({ id: `${l.code}_${me}`, kind: 'time', tutorUid: l.tutorUid, tutorName: l.tutorName, on: l.from, min: minutes(l), classId: '' });
  for (const c of classes) {
    if (admins.includes(c.tutorUid) || !c.members.includes(me)) continue;
    for (const at of planTimes(c, from, now - H - c.minutes * 60000))
      if (at >= from && at + c.minutes * 60000 < now - H && !held(list, c, at, me))
        out.push({ id: `${planKey(c, at)}_${me}`, kind: 'plan', tutorUid: c.tutorUid, tutorName: c.tutorName, on: at, min: 0, classId: c.id });
  }
  return out.filter((q) => !done.has(q.id)).sort((x, y) => y.on - x.on);
}

/** What the admin should look at, one line per tutor and student. */
export interface Note {
  tutorUid: string;
  studentUid: string;
  name: string;
  no: number[]; // days the student said the recorded lesson was not right
  other: number; // planned, held elsewhere (the student's words)
  none: number; // planned, not held (the student's words)
  open: number; // planned, not in Sharh, no answer yet
  quiet: number; // days without lessons after regular ones (0 = fine)
}
export function notes(list: LessonTime[], answers: LessonAnswer[], classes: ClassPlan[], month: string, admins: string[], names: Map<string, string>): Note[] {
  const by = new Map<string, Note>();
  const now = Date.now();
  const at = (t: string, s: string, name: string) => {
    const k = `${t}_${s}`;
    if (!by.has(k)) by.set(k, { tutorUid: t, studentUid: s, name: names.get(s) || name, no: [], other: 0, none: 0, open: 0, quiet: 0 });
    return by.get(k)!;
  };
  for (const x of answers) {
    if (monthOf(x.on) !== month || admins.includes(x.tutorUid)) continue;
    if (x.ans === 'no') at(x.tutorUid, x.studentUid, x.studentName).no.push(x.on);
    if (x.ans === 'other') at(x.tutorUid, x.studentUid, x.studentName).other++;
    if (x.ans === 'none') at(x.tutorUid, x.studentUid, x.studentName).none++;
  }
  // the time is being recorded since the first recorded lesson: nothing can be said about earlier plans
  const start = list.reduce((m, l) => Math.min(m, l.from), Infinity);
  const done = new Set(answers.map((x) => x.id));
  if (start < now)
    for (const c of classes) {
      if (admins.includes(c.tutorUid)) continue;
      for (const t of planTimes(c, Math.max(start, now - 62 * D), now)) {
        if (t < start || monthOf(t) !== month || t + c.minutes * 60000 > now - H) continue;
        for (const s of c.members) if (!done.has(`${planKey(c, t)}_${s}`) && !held(list, c, t, s)) at(c.tutorUid, s, '').open++;
      }
    }
  if (month === monthOf(now)) {
    const pairs = new Map<string, LessonTime[]>();
    for (const l of list) if (l.sec >= MIN_SEC && !admins.includes(l.tutorUid)) pairs.set(`${l.tutorUid}_${l.studentUid}`, [...(pairs.get(`${l.tutorUid}_${l.studentUid}`) ?? []), l]);
    for (const ls of pairs.values()) {
      const end = Math.max(...ls.map((l) => l.from));
      const days = Math.floor((now - end) / D);
      if (days >= 14 && days <= 60 && ls.filter((l) => l.from > end - 30 * D).length >= 2) at(ls[0].tutorUid, ls[0].studentUid, ls[0].studentName).quiet = days;
    }
  }
  return [...by.values()].filter((x) => x.no.length || x.other || x.open || x.quiet);
}
