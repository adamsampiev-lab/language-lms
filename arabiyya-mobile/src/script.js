// Arabic script helpers (from the Arabic MSA app).
const MARKS = /[ً-ْٰٖ-ٟۖ-ۭ]/g;
export const stripMarks = (s) => s.replace(MARKS, '');
const PUNCT = /[.,!?;:"“”'‘’()؟،؛«»\-–—]/g;
const FOLD = { 'أ': 'ا', 'إ': 'ا', 'آ': 'ا', 'ٱ': 'ا', 'ى': 'ي', 'ة': 'ه' };
export const cleanAnswer = (s) => stripMarks(s).replace(/ـ/g, '').replace(PUNCT, '').replace(/[أإآٱىة]/g, (c) => FOLD[c]).replace(/\s+/g, ' ').trim();
