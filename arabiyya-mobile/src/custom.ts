// Levels made by tutors in the Tutor area (/studio). Stored in the database (clevels/{id}) and
// shown next to the built-in levels: Level 5, 6, ... Lessons use the same step types, so they look
// exactly like the built-in ones. Pictures are stored separately (cimages/{id}) and referenced as "cimg:<id>".
import type { BookMeta, LessonKind, Step, UnitContent, UnitMeta } from './types';

export interface CLesson {
  key: string;
  ar: string; // Arabic title (optional)
  title: string; // title in the tutor's language
  kind: LessonKind;
  steps: Step[];
}
export interface CUnit {
  key: string;
  ar: string;
  title: string;
  lessons: CLesson[];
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
export const unitId = (lv: CLevel, u: CUnit) => `x-${lv.id}-${u.key}`;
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
      books.push({ n, level: { ar: lv.title, ...both(lv.title + (lv.sub ? ` · ${lv.sub}` : '')) }, parts: [], custom: true, draft: !lv.published });
      lv.units.forEach((u, k) => {
        const ls = shownLessons(u);
        units.push({
          id: unitId(lv, u),
          book: n,
          n: k + 1,
          title: { ar: u.ar, ...both(u.title || u.ar) },
          part: '',
          ready: ls.length > 0,
          lessons: ls.map((l, j) => ({ n: j + 1, kind: l.kind, title: { ar: l.ar, ...both(l.title) }, pages: [], steps: l.steps.length })),
        });
      });
    });
  return { books, units };
}

export function toUnit(levels: CLevel[], id: string): UnitContent | null {
  for (const lv of levels)
    for (const u of lv.units)
      if (unitId(lv, u) === id)
        return {
          id,
          part: '',
          lessons: shownLessons(u).map((l, j) => ({ n: j + 1, kind: l.kind, title: { ar: l.ar, ...both(l.title) }, pages: [], steps: l.steps })),
        };
  return null;
}
