import { cleanAnswer } from './script';
// Loads the content index and unit files (cached in memory; the service worker caches them offline).
import { useEffect, useState, useSyncExternalStore } from 'react';
import { useI18n } from './i18n';
import type { ContentIndex, L, Lesson, LessonMeta, UnitContent, UnitMeta } from './types';
import { addedTo, baseOf, isCustomUnit, lessonNo, toIndex, toUnit, type CLevel } from './custom';

/** Units still being checked are listed in content/draft (build.py CHECK=1): the admin and the co-admin load it,
 *  and a student while in a live lesson led by one of them. */
const checker = () => import('./backend').then(async ({ accountReady, isBoss, liveNow }) => isBoss(await accountReady()) || !!liveNow().following?.dr);
async function loadList<T>(name: string): Promise<T> {
  const forAll = fetch(`content/${name}.json`);
  if (await checker()) {
    // no such folder once every unit is out: the hosting then answers with an error
    const own = await fetch(`content/draft/${name}.json`).then((r) => (r.ok ? (r.json() as Promise<T>) : null)).catch(() => null);
    if (own) return own;
  }
  return (await forAll).json();
}

let staticP: Promise<ContentIndex> | null = null;
let indexP: Promise<ContentIndex> | null = null;
let customP: Promise<CLevel[]> | null = null;
export const loadStatic = () => (staticP ??= fetch('content/index.json').then((r) => r.json() as Promise<ContentIndex>));
/** Tutor-made levels this person may see: tutors see drafts too, students only published ones. */
export const loadCustom = () =>
  (customP ??= import('./backend').then(async ({ accountReady, backend }) => {
    const u = await accountReady();
    try {
      return await (await backend()).listLevels(u);
    } catch {
      return [];
    }
  }));
/** Lessons added to the main levels: by this tutor, or by this student's tutor. */
const loadAdds = () =>
  loadCustom().then(async (cl) => {
    const { accountReady } = await import('./backend');
    const u = await accountReady();
    return cl.filter((l) => baseOf(l) && u && (l.ownerUid === u.uid || l.ownerUid === u.tutorUid));
  });
export const loadIndex = (): Promise<ContentIndex> =>
  (indexP ??= Promise.all([loadList<ContentIndex>('index'), loadCustom(), loadAdds()]).then(async ([ix0, cl, adds]) => {
    const ix = await withExtras(ix0);
    if (adds.length) ix.units = ix.units.map((u) => ({ ...u, lessons: [...u.lessons, ...lessonMeta(addedTo(adds, u.id))] }));
    const c = toIndex(cl.filter((l) => !baseOf(l)), Math.max(...ix.books.map((b) => b.n)) + 1);
    // a tutor's level without a single unit is not shown (it can be filled or deleted in the Tutor area)
    return { books: [...ix.books, ...c.books.filter((b) => c.units.some((u) => u.book === b.n))], units: [...ix.units, ...c.units] };
  }));

// ---- The admin's additions to a ready-made level (Tutor area): overrides/_b<n> ----
/** New units (ids b1x01…) with their lessons, and the lesson lists of changed built-in units. */
export interface BookExtra {
  units: { id: string; title: L; lessons: Lesson[] }[];
  meta: Record<string, LessonMeta[]>;
}
const extras = new Map<number, Promise<BookExtra>>();
export const isExtraUnit = (id: string) => /^b\d+x/.test(id);
export const loadExtra = (book: number): Promise<BookExtra> => {
  if (!extras.has(book))
    extras.set(
      book,
      import('./backend').then(async ({ backend }) => {
        try {
          const x = await (await backend()).getOverride<BookExtra>('_b' + book);
          return { units: x?.units ?? [], meta: x?.meta ?? {} };
        } catch {
          return { units: [], meta: {} };
        }
      }),
    );
  return extras.get(book)!;
};
export const lessonMeta = (ls: Lesson[]): LessonMeta[] =>
  ls.map((l) => ({ n: l.n, kind: l.kind, title: l.title, steps: l.steps.length, mins: l.mins ?? null }));
/** Lesson 0 (the alphabet) stays when the admin's saved correction of the unit is older than it. */
const withAlphabet = (own: LessonMeta[], shipped: LessonMeta[]) => [...shipped.filter((x) => x.n === 0 && !own.some((l) => l.n === 0)), ...own];
/** Lessons that count in progress: lesson 0 (the alphabet) is optional. */
export const counted = <T extends { n: number }>(ls: T[]) => ls.filter((l) => l.n > 0);
async function withExtras(ix: ContentIndex): Promise<ContentIndex> {
  const units: UnitMeta[] = [];
  for (const b of ix.books) {
    const x = await loadExtra(b.n);
    const own = ix.units.filter((u) => u.book === b.n).map((u) => (x.meta[u.id] ? { ...u, lessons: withAlphabet(x.meta[u.id], u.lessons) } : u));
    const last = Math.max(0, ...own.map((u) => u.n));
    const added = x.units.map((u, i) => ({ id: u.id, book: b.n, n: last + i + 1, title: u.title, part: '', ready: true, lessons: lessonMeta(u.lessons) }));
    units.push(...own, ...added);
  }
  return { ...ix, units };
}
/** After the admin changes a ready-made level. */
export function refreshExtras() {
  extras.clear();
  indexP = null;
  [...units.keys()].filter((k) => !isCustomUnit(k)).forEach((k) => units.delete(k));
}
/** After a tutor saves, or someone signs in or out. */
export function refreshCustom() {
  customP = null;
  indexP = null;
  wordsP = null;
  formsP = undefined;
  units.clear(); // a main unit may hold the tutor's own lessons too
}

/** Grows when this person starts or stops seeing the units that are being checked: the page is drawn anew. */
let version = 0;
const vsubs = new Set<() => void>();
export const useContentVersion = () => useSyncExternalStore((f) => (vsubs.add(f), () => vsubs.delete(f)), () => version);
export function draftsChanged() {
  refreshCustom();
  version++;
  vsubs.forEach((f) => f());
}
/** Is the unit out for everyone? */
export const isOut = async (id: string) => (await loadStatic()).units.find((u) => u.id === id)?.ready !== false;

const units = new Map<string, Promise<UnitContent>>();
async function mayOpen(id: string) {
  if ((await loadStatic()).units.find((u) => u.id === id)?.ready !== false) return true;
  return checker();
}
export function loadUnit(id: string): Promise<UnitContent> {
  if (isCustomUnit(id)) return loadMain(id);
  return Promise.all([loadMain(id), loadAdds()]).then(([u, adds]) => {
    const own = addedTo(adds, id);
    return own.length && u.lessons.length ? { ...u, lessons: [...u.lessons, ...own] } : u;
  });
}
function loadMain(id: string): Promise<UnitContent> {
  if (isCustomUnit(id)) {
    if (!units.has(id)) units.set(id, loadCustom().then((cl) => toUnit(cl, id) ?? { id, part: '', lessons: [] }));
    return units.get(id)!;
  }
  if (isExtraUnit(id)) {
    if (!units.has(id))
      units.set(
        id,
        loadExtra(Number(id.slice(1, id.indexOf('x')))).then((x) => {
          const u = x.units.find((y) => y.id === id);
          return { id, part: '', lessons: u?.lessons ?? [] };
        }),
      );
    return units.get(id)!;
  }
  if (!units.has(id))
    units.set(
      id,
      mayOpen(id).then(async (ok) => {
        if (!ok) return { id, part: '', lessons: [] };
        const [u, o] = await Promise.all([loadBuiltIn(id), loadOverride(id)]);
        return o ? { ...u, lessons: withRules(o, u.lessons) } : u;
      }),
    );
  return units.get(id)!;
}
/** A unit corrected by the admin was saved without the explanations (or with old ones): take the shipped ones. */
const withRules = (own: Lesson[], shipped: Lesson[]) =>
  [...shipped.filter((x) => x.n === 0 && !own.some((l) => l.n === 0)), ...own].map((l) => ({ ...l, rule: l.kind === 'grammar' ? shipped.find((x) => x.n === l.n && x.kind === 'grammar')?.rule : undefined }));
/** The ready-made unit as shipped, without the admin's corrections. */
export const loadBuiltIn = (id: string) =>
  fetch(`content/${id.slice(0, id.indexOf('u'))}/${id}.json`)
    .then((r) => (r.ok ? (r.json() as Promise<UnitContent>) : Promise.reject(new Error(`unit ${id}: ${r.status}`))))
    .catch((): UnitContent => {
      units.delete(id); // try again next time (it may have been a network error)
      return { id, part: '', lessons: [] } as unknown as UnitContent;
    });
/** The admin's corrections to a ready-made unit (Tutor area), if any. */
const loadOverride = (id: string) =>
  import('./backend').then(async ({ backend }) => {
    try {
      return await (await backend()).getOverride(id);
    } catch {
      return null;
    }
  });
/** After the admin saves a correction: the next visit loads the unit again. */
export const forgetUnit = (id: string) => void units.delete(id);

export interface WordEntry {
  ar: string;
  tr?: { en?: string; ru?: string };
  img?: string;
  unit: string;
}
let wordsP: Promise<WordEntry[]> | null = null;
export const loadWords = (): Promise<WordEntry[]> => (wordsP ??= loadList<WordEntry[]>('words'));

export function useLoad<T>(f: () => Promise<T>, deps: unknown[]): T | undefined {
  const [v, setV] = useState<T>();
  useEffect(() => {
    let live = true;
    setV(undefined);
    f().then((x) => live && setV(x));
    return () => {
      live = false;
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, deps);
  return v;
}

/** Unit folder that holds a picture: ids like u9_c_white live in b1u09 even when another unit reuses them. */
const picUnit = (unit: string, img: string) => {
  const m = /^u(\d+)_/.exec(img);
  return m ? `${unit.slice(0, unit.indexOf('u'))}u${m[1].padStart(2, '0')}` : unit;
};
/** Pictures are animated SVG scenes (tools/illustrate/build_svg.py); v = raise it when pictures change. */
// The phone keeps pictures for good: raise v when a picture is redrawn under the same name, or the old one stays.
export const imgUrl = (unit: string, img: string) => {
  const other = /^(b\d+):(.+)$/.exec(img); // "b1:u15_w_medicine": a picture of another level
  if (other) (unit = other[1] + 'u01'), (img = other[2]);
  const u = picUnit(unit, img);
  return `img/${u.slice(0, u.indexOf('u'))}/${u}/${img}.svg?v=10`;
};

/** Word forms (content/forms.json, built by content-src/morph.py). */
export interface FormRef { id: string; keys: string[] }
let formsP: Promise<FormRef[]> | undefined;
export const loadForms = (): Promise<FormRef[]> => (formsP ??= loadList<{ items: FormRef[] }>('forms').then((d) => d.items));
/** Key used to find a vocabulary word in the forms list (no harakat, folded hamza, no ال / tanween). */
export const formKey = (ar: string) => {
  const k = cleanAnswer(ar).replace(/[ٌٍ]/g, '');
  return k.startsWith('ال') ? k.slice(2) : k;
};

/** "Level 1 · Unit 2 · Lesson 3" in the reader's language (stored titles keep the sender's language). */
export function useLessonLabel(unit: string, lesson: number, fallback = ''): string {
  const idx = useLoad(loadIndex, []);
  const { t } = useI18n();
  const u = idx?.units.find((x) => x.id === unit);
  return u ? `${t('book')} ${u.book} · ${t('unit')} ${u.n} · ${t('lesson')} ${lessonNo(lesson, u.lessons)}` : fallback;
}
/** The homework items of a lesson (to show a sent work in the reader's language). */
export function useHwItems(unit: string, lesson: number): L[] | undefined {
  const u = useLoad(() => loadUnit(unit), [unit]);
  const hw = u?.lessons.find((l) => l.n === lesson)?.steps.find((x) => x.t === 'homework');
  return hw && hw.t === 'homework' ? hw.items : undefined;
}
