// Levels made by tutors in the Tutor area (/studio). Stored in the database (clevels/{id}) and
// shown next to the built-in levels: Level 5, 6, ... Lessons use the same step types, so they look
// exactly like the built-in ones. Pictures are stored separately (cimages/{id}) and referenced as "cimg:<id>".
import type { BookMeta, Lesson, LessonKind, Step, UnitContent, UnitMeta } from './types';

export interface CLesson {
  key: string;
  ar: string; // Arabic title (optional)
  title: string; // title in the tutor's language
  kind: LessonKind;
  steps: Step[];
  n?: number; // only in additions to a main level: the lesson's own number, never given twice
}
export interface CUnit {
  key: string;
  ar: string;
  title: string;
  lessons: CLesson[];
  next?: number; // additions: the number of the next lesson
}
export interface CLevel {
  id: string;
  ownerUid: string;
  ownerName: string;
  title: string;
  sub: string; // short description
  published: boolean;
  common?: boolean; // made by the admin: every student with access sees it; others only their own tutor's
  order: number; // ms when created: older levels first
  units: CUnit[];
}

export const newKey = () => Math.random().toString(36).slice(2, 8);
/** A tutor's own lessons added to a main level (owner 2027-01-01) are kept as one more level of that tutor:
 *  sub = "+b1", a unit's key = the id of the main unit. They open inside the main units, for the tutor and
 *  the tutor's students only; the main lessons themselves are changed by nobody but the admin. */
export const baseOf = (lv: CLevel) => Number(/^\+b(\d+)$/.exec(lv.sub)?.[1] ?? 0);
export const ADD_FROM = 51; // added lessons are numbered from here, so that new main lessons never meet them
/** The number people see: added lessons go on after the last main one. */
export const lessonNo = (n: number, lessons?: { n: number }[]) => (n < ADD_FROM ? n : Math.max(0, ...(lessons ?? [{ n: 9 }]).map((l) => l.n).filter((x) => x < ADD_FROM)) + n - ADD_FROM + 1);
export const unitId = (lv: CLevel, u: CUnit) => (baseOf(lv) ? u.key : `x-${lv.id}-${u.key}`);
export const isCustomUnit = (id: string) => id.startsWith('x-');
const both = (s: string) => ({ ru: s, en: s });
/** What students get: empty rows dropped, half-filled blocks hidden, answer options mixed up
 *  (a tutor usually types the right answer first). */
export function cleanStep(st: Step): Step | null {
  const has = (x?: string) => !!x && !!x.trim();
  switch (st.t) {
    case 'vocab': {
      const items = st.items.filter((w) => has(w.ar));
      return items.length ? { ...st, items } : null;
    }
    case 'dialogue': {
      const lines = st.lines.filter((l) => has(l.ar));
      return lines.length ? { ...st, lines } : null;
    }
    case 'match': {
      const pairs = st.pairs.filter((p) => has(p.ar) && (p.img || has(p.bt?.ru)));
      return pairs.length >= 2 ? { ...st, pairs } : null;
    }
    case 'choice': {
      const items = st.items
        .map((q) => {
          const opts = q.opts.map((o, i) => ({ o, i })).filter(({ o }) => has(o.ar));
          const a = opts.findIndex(({ i }) => i === q.a);
          return { ...q, opts: opts.map(({ o }) => o), a };
        })
        .filter((q) => (has(q.q) || q.img) && q.opts.length >= 2 && q.a >= 0)
        .map((q, k) => {
          const r = (k * 2 + 1) % q.opts.length; // rotate so the right answer is not always first
          const opts = [...q.opts.slice(r), ...q.opts.slice(0, r)];
          return { ...q, opts, a: (q.a - r + q.opts.length) % q.opts.length };
        });
      return items.length ? { ...st, items } : null;
    }
    case 'homework': {
      const items = st.items.filter((x) => has(x.ru));
      return items.length ? { ...st, items } : null;
    }
    case 'vblock':
      return st.vid ? st : null;
    case 'text':
      return has(st.ar) || has(st.tr?.ru) || st.img || has(st.link) ? st : null;
    default:
      return st;
  }
}
const cleanSteps = (l: CLesson) => l.steps.map(cleanStep).filter((x): x is Step => !!x);
/** Lessons without blocks are not shown to students. */
export const shownLessons = (u: CUnit) => u.lessons.map((l) => ({ ...l, steps: cleanSteps(l) })).filter((l) => l.steps.length > 0);

export function toIndex(levels: CLevel[], firstN: number): { books: BookMeta[]; units: UnitMeta[] } {
  const books: BookMeta[] = [];
  const units: UnitMeta[] = [];
  [...levels]
    .sort((a, b) => a.order - b.order)
    .forEach((lv, i) => {
      const n = firstN + i;
      books.push({ n, level: { ar: lv.title, ...both(lv.title + (lv.sub ? ` · ${lv.sub}` : '')) }, custom: true, draft: !lv.published });
      lv.units.forEach((u, k) => {
        const ls = shownLessons(u);
        units.push({
          id: unitId(lv, u),
          book: n,
          n: k + 1,
          title: { ar: u.ar, ...both(u.title || u.ar) },
          ready: ls.length > 0,
          lessons: ls.map((l, j) => ({ n: j + 1, kind: l.kind, title: { ar: l.ar, ...both(l.title) }, steps: l.steps.length })),
        });
      });
    });
  return { books, units };
}

/** Tutor's lessons added to one main unit, as students get them. */
export const addedTo = (adds: CLevel[], id: string): Lesson[] =>
  adds.flatMap((lv) => lv.units.filter((u) => u.key === id).flatMap((u) => shownLessons(u).map((l) => ({ n: l.n ?? ADD_FROM, kind: l.kind, title: { ar: l.ar, ...both(l.title) }, steps: l.steps }))));

export function toUnit(levels: CLevel[], id: string): UnitContent | null {
  for (const lv of levels)
    for (const u of lv.units)
      if (unitId(lv, u) === id)
        return {
          id,
          lessons: shownLessons(u).map((l, j) => ({ n: j + 1, kind: l.kind, title: { ar: l.ar, ...both(l.title) }, steps: l.steps })),
        };
  return null;
}
