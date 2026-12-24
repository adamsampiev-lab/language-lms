// Homework "write in the window": what the app accepts as done. Vowel marks never matter.
//  - every task: Arabic text;
//  - "N sentences": N different Arabic sentences (two words or more each);
//  - "N words": N different Arabic words;
//  - "... with the new words": at least one word of the lesson's word list.
import { stripMarks } from '../script';
import type { L } from '../types';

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

export type WriteNeed = 'arabic' | 'sentences' | 'distinct' | 'words' | 'newWord';
export interface WriteRule {
  sentences?: number;
  words?: number;
  newWord?: boolean;
}
/** The rule from the task text (English version of the homework item). */
export function writeRule(item: L): WriteRule {
  const en = (item.en ?? '').toLowerCase();
  const n = Number(/(\d+)/.exec(en)?.[1] ?? 0);
  return {
    sentences: /sentence/.test(en) ? Math.max(1, n) : undefined,
    words: !/sentence/.test(en) && /\bwords?\b/.test(en) && n ? n : undefined,
    newWord: /new words/.test(en),
  };
}
/** What is still missing ([] = accepted). */
export function writeMissing(text: string, rule: WriteRule, lessonWords: string[]): { need: WriteNeed; n?: number }[] {
  const out: { need: WriteNeed; n?: number }[] = [];
  if (arWords(text).length === 0) return [{ need: 'arabic' }];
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
