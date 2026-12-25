// Homework "write in the window": what the app accepts as done. Vowel marks never matter.
//  - every task: Arabic text;
//  - "N sentences": N different Arabic sentences (two words or more each);
//  - "N words": N different Arabic words;
//  - "... with the new words": at least one word of the lesson's word list;
//  - "each letter in all its forms": every form of every letter really written (بـ ـبـ ـب; ببب has all three);
//  - "the lesson's words 3 times each": every word of the lesson's copying exercises 3 times;
//  - "copy the table": most of the table's words; "2 sentences for each row": 6 sentences;
//  - answers to the lesson's questions: one sentence per question.
import { stripMarks } from '../script';
import type { L, Step } from '../types';

const AR = /[\u0621-\u064A]/;
const norm = (s: string) =>
  stripMarks(s)
    .replace(/\u0640/g, '') // tatweel
    .replace(/[أإآٱ]/g, 'ا')
    .replace(/ى/g, 'ي')
    .replace(/ة/g, 'ه')
    .replace(/[^\u0621-\u064A\s]/g, ' ')
    .replace(/\s+/g, ' ')
    .trim();
const arWords = (s: string) => norm(s).split(' ').filter((w) => w && AR.test(w));
const bare = (w: string) => w.replace(/^(و|ف|ب|ك|ل)?(ال)/, '').replace(/^(و|ف)(?=..)/, '');

// ---- letter forms: which shape a letter has where it stands ----
export interface LetterForms {
  letter: string;
  forms: string[]; // as in the letter table: ["بـ", "ـبـ", "ـب"]
}
const TAT = '\u0640';
const NO_LEFT = 'اأإآٱدذرزوؤةىء'; // never join the next letter
const isLetter = (c?: string) => !!c && AR.test(c);
const joinsLeft = (c?: string) => c === TAT || (isLetter(c) && !NO_LEFT.includes(c!));
const joinsRight = (c?: string) => c === TAT || (isLetter(c) && c !== 'ء');
const foldAlef = (s: string) => s.replace(/[أإآٱ]/g, 'ا');
const keepShape = (s: string) => stripMarks(s).replace(/[^\u0621-\u064A]/g, ' ');
/** Is this form ("ـبـ") written somewhere in the text? */
function hasForm(text: string, form: string): boolean {
  let core = form.replace(/\u0640/g, '');
  let flat = text;
  if (core.length === 1) (core = foldAlef(core)), (flat = foldAlef(text)); // أ and ا are one shape
  const before = form.startsWith(TAT);
  const after = form.endsWith(TAT);
  for (let i = flat.indexOf(core); i >= 0; i = flat.indexOf(core, i + 1)) {
    const prev = joinsLeft(flat[i - 1]) && joinsRight(core[0]);
    const next = joinsLeft(core[core.length - 1]) && joinsRight(flat[i + core.length]);
    if (prev === before && next === after) return true;
  }
  return false;
}
/** All the forms of a letter that has no table in the lesson. */
const formsOf = (c: string) => (c === 'ء' ? [c] : NO_LEFT.includes(c) ? [c, TAT + c] : [c + TAT, TAT + c + TAT, TAT + c]);

export type WriteNeed = 'arabic' | 'sentences' | 'distinct' | 'words' | 'newWord' | 'letters' | 'each' | 'copy';
export interface WriteRule {
  sentences?: number;
  words?: number;
  newWord?: boolean;
  letters?: LetterForms[]; // "each letter in all its forms"
  each?: { n: number; words: string[] }; // "the lesson's words N times each"
  copy?: string[]; // "copy the table": its Arabic words
}
/** What the lesson itself offers the checks: its words, letters, table and questions. */
export interface LessonInfo {
  vocab: string[];
  letters: LetterForms[];
  practised: string[]; // words of the copying (trace) exercises
  rows: number;
  tableWords: string[];
  ownQuestions: number; // questions about yourself (answer steps)
  textQuestions: number; // questions about the texts (pick steps)
}
export function lessonInfo(steps: Step[]): LessonInfo {
  const info: LessonInfo = { vocab: [], letters: [], practised: [], rows: 0, tableWords: [], ownQuestions: 0, textQuestions: 0 };
  for (const s of steps) {
    if (s.t === 'vocab') info.vocab.push(...s.items.map((w) => w.ar));
    if (s.t === 'letters') info.letters.push(...s.groups.map((g) => ({ letter: g.letter, forms: g.forms.length ? g.forms : formsOf(g.letter) })));
    if (s.t === 'trace') for (const x of s.items) if (!/\u0640/.test(x)) for (const w of x.split(/\s+/)) if (arWords(w).join('').length >= 2) info.practised.push(w);
    if (s.t === 'table') {
      info.rows += s.rows.length;
      info.tableWords.push(...s.rows.flat(2).flatMap((c) => arWords(c)));
    }
    if (s.t === 'answer') info.ownQuestions += s.items.length;
    if (s.t === 'pick') info.textQuestions += s.items.filter((x) => x.q).length;
  }
  info.practised = info.practised.filter((w, i, all) => all.findIndex((x) => bare(norm(x)) === bare(norm(w))) === i);
  info.tableWords = [...new Set(info.tableWords.map(bare))];
  return info;
}
/** The rule from the task text (English version of the homework item) and the lesson. */
export function writeRule(item: L, info?: LessonInfo): WriteRule {
  const en = (item.en ?? '').toLowerCase();
  const n = Number(/(\d+)/.exec(en)?.[1] ?? 0);
  if (/each letter.*forms/.test(en) && info) {
    if (info.letters.length) return { letters: info.letters };
    // no letter table in this lesson: the letters of its copying words
    const ls = [...new Set(info.practised.flatMap((w) => [...foldAlef(keepShape(w)).replace(/\s/g, '')]))];
    if (ls.length) return { letters: ls.map((letter) => ({ letter, forms: formsOf(letter) })) };
  }
  const times = /(\d+) times each/.exec(en);
  if (times) {
    const words = info?.practised.length ? info.practised : info?.vocab ?? [];
    return words.length ? { each: { n: Number(times[1]), words } } : { words: 1 };
  }
  if (/copy .*table/.test(en) && info?.tableWords.length) return { copy: info.tableWords };
  // "2 sentences for each row": the tables have 6–11 rows, so not literally (owner 2026-12-24: too many): 6 sentences
  if (/for each row/.test(en) && info?.rows) return { sentences: Math.min(6, Math.max(1, n) * info.rows) };
  if (/questions about yourself/.test(en)) return { sentences: Math.max(1, info?.ownQuestions ?? 1) };
  if (/questions about the texts?/.test(en)) return { sentences: Math.max(1, info?.textQuestions || 3) };
  return {
    sentences: /sentence/.test(en) ? Math.max(1, n) : undefined,
    words: !/sentence/.test(en) && /\bwords?\b/.test(en) && n ? n : undefined,
    newWord: /new words/.test(en),
  };
}
/** What is still missing ([] = accepted); x = what exactly (letters, words). */
export function writeMissing(text: string, rule: WriteRule, lessonWords: string[]): { need: WriteNeed; n?: number; x?: string }[] {
  const out: { need: WriteNeed; n?: number; x?: string }[] = [];
  if (arWords(text).length === 0) return [{ need: 'arabic' }];
  if (rule.letters) {
    const flat = keepShape(text);
    const short = [...new Set(rule.letters.flatMap((l) => l.forms))].filter((f) => !hasForm(flat, f));
    if (short.length) out.push({ need: 'letters', x: short.join('، ') });
  }
  if (rule.each) {
    const mine = arWords(text).map(bare);
    const short = rule.each.words.filter((w) => mine.filter((m) => m === bare(norm(w))).length < rule.each!.n);
    if (short.length) out.push({ need: 'each', n: rule.each.n, x: short.join('، ') });
  }
  if (rule.copy) {
    const mine = new Set(arWords(text).map(bare));
    const lack = rule.copy.filter((w) => !mine.has(w)).length;
    // most of the table: small slips are fine
    if (lack > Math.floor(rule.copy.length * 0.2)) out.push({ need: 'copy', n: lack });
  }
  if (rule.sentences) {
    const parts = text.split(/[.!?؟\n؛;]+/).map((x) => arWords(x)).filter((w) => w.length >= 2);
    const uniq = new Set(parts.map((w) => w.join(' ')));
    if (parts.length < rule.sentences) out.push({ need: 'sentences', n: rule.sentences - parts.length });
    else if (uniq.size < rule.sentences) out.push({ need: 'distinct', n: rule.sentences });
  }
  if (rule.words) {
    const uniq = new Set(arWords(text).map(bare));
    if (uniq.size < rule.words) out.push({ need: 'words', n: rule.words - uniq.size });
  }
  if (rule.newWord && lessonWords.length) {
    const mine = new Set(arWords(text).map(bare));
    const flat = ` ${norm(text)} `;
    const hit = lessonWords.some((lw) => {
      const ws = arWords(lw);
      if (ws.length > 1 && flat.includes(` ${ws.join(' ')} `)) return true;
      return ws.some((w) => bare(w).length >= 3 && mine.has(bare(w)));
    });
    if (!hit) out.push({ need: 'newWord' });
  }
  return out;
}
