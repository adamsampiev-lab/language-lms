// «Запись на обучение» (owner, 2027-01-02): a new student applies by the tutor's link, without an
// account; the app finds the level, proposes groups of 2–3 and the tutor confirms them.
// A slot is "DHHMM": day of the week (0 = Monday) and the Moscow time, e.g. "01700".
import { stepOf, times, DAY } from './classes';
import type { ClassPlan } from './backend';

export interface SignupPage {
  tutorUid: string;
  tutorName: string;
  on: boolean; // requests are taken
  open: string[]; // slots the tutor can teach in
  busy: string[]; // … of them taken by weekly lessons of the calendar
}
export interface SignupForm {
  name: string;
  age: number; // 0 = an adult
  parent: string;
  tel: string;
  goal: number; // 0–3, see suGoal0…3
  freq: number; // lessons a week, 1–3
  level: number; // 0 = alphabet, 1–4, -1 = the tutor will set it
  how: 'test' | 'zero' | 'tutor'; // where the level came from: the test, «с нуля», «репетитор знает»
  slots: string[];
}
export interface Signup extends SignupForm {
  id: string;
  tutorUid: string;
  at: number;
  // the tutor's marks
  start: string; // the lesson to begin with, "b1u03/2"
  paid: boolean;
  solo: boolean; // taken out of the proposals
  gid: string; // the app's group
  gslots: string[];
}
export type SignupMarks = Partial<Pick<Signup, 'level' | 'start' | 'paid' | 'solo' | 'gid' | 'gslots'>>;

export const MAX = 3; // people in a group
export const AGE_GAP = 3; // years between children of one group
export const HOURS = ['1000', '1200', '1700', '1830', '2000'];
export const dayOf = (s: string) => Number(s[0]);
export const hm = (t: string) => `${t.slice(0, 2)}:${t.slice(2)}`;
export const timeOf = (s: string) => hm(s.slice(1));
/** Rows of the time grid: the usual hours and the ones the tutor added. */
export const rowsOf = (open: string[]) => [...new Set([...HOURS, ...open.map((s) => s.slice(1))])].sort();
export const freeSlots = (p: Pick<SignupPage, 'open' | 'busy'>) => p.open.filter((s) => !p.busy.includes(s)).sort();
export const days = (l: string[]) => new Set(l.map(dayOf)).size;
/** Those who already speak and want practice meet in a talking group of their own. */
export const isTalk = (x: Pick<Signup, 'goal' | 'level'>) => x.goal === 3 && x.level > 1;

const MSK = 3 * 3600000;
const LESSON = 60; // minutes
const weekMin = (ms: number) => {
  const d = new Date(ms + MSK);
  return ((d.getUTCDay() + 6) % 7) * 1440 + d.getUTCHours() * 60 + d.getUTCMinutes();
};
const slotMin = (s: string) => dayOf(s) * 1440 + Number(s.slice(1, 3)) * 60 + Number(s.slice(3));
/** The first lesson in this slot, at least half a day from now. */
export function firstAt(slot: string, now: number) {
  const from = now + DAY / 2;
  const d = new Date(from + MSK);
  const midnight = Date.UTC(d.getUTCFullYear(), d.getUTCMonth(), d.getUTCDate()) - MSK;
  const t = midnight + (((dayOf(slot) - ((d.getUTCDay() + 6) % 7) + 7) % 7) * 1440 + (slotMin(slot) % 1440)) * 60000;
  return t < from ? t + 7 * DAY : t;
}
/** Slots covered by the tutor's repeating lessons. */
export function busySlots(slots: string[], plans: ClassPlan[], now: number) {
  const taken = plans.filter((c) => stepOf(c)).flatMap((c) => {
    const from = Math.max(now, c.start);
    return times(c, from, from + 14 * DAY).map((t) => [weekMin(t), weekMin(t) + c.minutes]);
  });
  return slots.filter((s) => taken.some(([a, b]) => slotMin(s) < b && a < slotMin(s) + LESSON)).sort();
}

export interface Proposal {
  people: Signup[];
  slots: string[];
}
const key = (x: Signup) => [x.age ? 'child' : 'adult', isTalk(x) ? 'talk' : x.level, x.freq].join('/');
/** One slot a day, as many as lessons a week; null = not enough common time. */
export function pickSlots(people: Signup[], free: string[]): { slots: string[]; common: number } | null {
  const common = free.filter((s) => people.every((p) => p.slots.includes(s)));
  const slots = common.filter((s, i) => common.findIndex((x) => dayOf(x) === dayOf(s)) === i).slice(0, people[0].freq);
  return slots.length < people[0].freq ? null : { slots, common: common.length };
}
/** Same level, same number of lessons, children (of close age) apart from adults, a common free time;
 *  the fullest group first. */
export function propose(list: Signup[], free: string[]): Proposal[] {
  let left = list.filter((p) => !p.gid && !p.solo && p.level >= 0);
  let open = [...free].sort();
  const out: Proposal[] = [];
  for (;;) {
    let best: (Proposal & { score: number }) | null = null;
    const look = (people: Signup[]) => {
      if (people.some((p) => key(p) !== key(people[0]))) return;
      const ages = people.map((p) => p.age);
      if (Math.max(...ages) - Math.min(...ages) > AGE_GAP) return;
      const r = pickSlots(people, open);
      if (!r) return;
      const score = people.length * 1000 + r.common;
      if (!best || score > best.score) best = { people, slots: r.slots, score };
    };
    for (let i = 0; i < left.length; i++)
      for (let j = i + 1; j < left.length; j++) {
        if (key(left[i]) !== key(left[j])) continue;
        look([left[i], left[j]]);
        for (let k = j + 1; k < left.length; k++) look([left[i], left[j], left[k]]);
      }
    if (!best) return out;
    const { people, slots } = best as Proposal;
    out.push({ people, slots });
    left = left.filter((p) => !people.includes(p));
    open = open.filter((s) => !slots.includes(s));
  }
}

/** 8 900 … and +7 900 … → 7900…, for wa.me */
export const waPhone = (tel: string) => tel.replace(/\D/g, '').replace(/^8(?=\d{10}$)/, '7');

// ---- the test: two questions for each stage; a stage not passed = the level. The right answer is first. ----
export interface Question {
  kind: 'letter' | 'reply' | 'gap';
  q: string;
  a: string[];
  order: number[];
}
export const TEST: Question[] = [
  { kind: 'letter', q: 'ب', a: ['b', 't', 'n'], order: [1, 0, 2] },
  { kind: 'letter', q: 'م', a: ['m', 'k', 's'], order: [2, 1, 0] },
  { kind: 'reply', q: 'أَيْنَ الْكِتابُ؟', a: ['عَلى الطّاوِلَةِ', 'اِسْمي خالِدٌ', 'أَنا بِخَيْرٍ'], order: [0, 2, 1] },
  { kind: 'gap', q: 'هٰذِهِ … جَديدَةٌ', a: ['سَيّارَةٌ', 'كِتابٌ', 'قَلَمٌ'], order: [1, 2, 0] },
  { kind: 'gap', q: 'لَمْ … الطّالِبُ الدَّرْسَ', a: ['يَكْتُبِ', 'كَتَبَ', 'يَكْتُبُ'], order: [2, 0, 1] },
  { kind: 'gap', q: 'الطُّلّابُ … إِلى الْمَدْرَسَةِ غَدًا', a: ['سَيَذْهَبونَ', 'ذَهَبوا', 'سَيَذْهَبُ'], order: [0, 1, 2] },
  { kind: 'gap', q: 'إِنَّ … مُجْتَهِدونَ', a: ['الْمُعَلِّمينَ', 'الْمُعَلِّمونَ', 'الْمُعَلِّمانِ'], order: [1, 0, 2] },
  { kind: 'gap', q: 'حَضَرَ الطُّلّابُ إِلّا …', a: ['طالِبًا', 'طالِبٌ', 'طالِبٍ'], order: [2, 1, 0] },
];
export const LETTERS: Record<string, Record<string, string>> = {
  ru: { b: 'Б', t: 'Т', n: 'Н', m: 'М', k: 'К', s: 'С' },
  en: { b: 'B', t: 'T', n: 'N', m: 'M', k: 'K', s: 'S' },
  ar: { b: 'باءٌ', t: 'تاءٌ', n: 'نونٌ', m: 'ميمٌ', k: 'كافٌ', s: 'سينٌ' },
};
/** After question q with `hits` right answers in its pair: the level, or -1 = go on. */
export const levelAfter = (q: number, hits: number) => (q % 2 === 0 ? -1 : hits < 2 ? (q - 1) / 2 : q === TEST.length - 1 ? 4 : -1);
