// Arabic script helpers. Text is stored fully vowelled; marks are removed on the fly when the learner
// switches "Vowel marks" off. Answer checking ignores marks and folds look-alike letters.

/** Fatha, damma, kasra, tanween, shadda, sukun, dagger alif and Quranic marks. */
const MARKS = /[ً-ٰٟۖ-ۭ]/g;
const TATWEEL = /ـ/g;

export const stripMarks = (s: string) => s.replace(MARKS, '');

/** Letters that beginners often confuse; treating them as equal gives "almost right" instead of "wrong". */
const FOLD: Record<string, string> = { 'أ': 'ا', 'إ': 'ا', 'آ': 'ا', 'ٱ': 'ا', 'ى': 'ي', 'ة': 'ه', 'ؤ': 'و', 'ئ': 'ي' };
const fold = (s: string) => s.replace(/[أإآٱىةؤئ]/g, (c) => FOLD[c]);

const PUNCT = /[.,!?;:"“”'‘’()؟،؛«»\-–—]/g;

export function cleanAnswer(s: string): string {
  return stripMarks(s).replace(TATWEEL, '').replace(PUNCT, '').replace(/\s+/g, ' ').trim().toLowerCase();
}

/** 'exact' = same letters (marks ignored), 'almost' = only hamza seats / ta marbuta / alif maqsura differ. */
export function compareAnswer(given: string, expected: string): 'exact' | 'almost' | 'wrong' {
  const a = cleanAnswer(given);
  const b = cleanAnswer(expected);
  if (!a) return 'wrong';
  if (a === b) return 'exact';
  return fold(a) === fold(b) ? 'almost' : 'wrong';
}

const RTL = /[֐-ࣿיִ-﷿ﹰ-﻿]/;
export const hasArabic = (s: string) => RTL.test(s);
