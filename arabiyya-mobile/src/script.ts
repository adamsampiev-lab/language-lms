// Arabic script helpers (from the Arabic MSA app).
const MARKS = /[ً-ْٰٖ-ٟۖ-ۭ]/g;
export const stripMarks = (s: string) => s.replace(MARKS, '');
const PUNCT = /[.,!?;:"“”'‘’()؟،؛«»\-–—]/g;
const FOLD: Record<string, string> = { 'أ': 'ا', 'إ': 'ا', 'آ': 'ا', 'ٱ': 'ا', 'ى': 'ي', 'ة': 'ه' };
export const cleanAnswer = (s: string) =>
  stripMarks(s).replace(/ـ/g, '').replace(PUNCT, '').replace(/[أإآٱىة]/g, (c) => FOLD[c]).replace(/\s+/g, ' ').trim();

// ---- Full vowel marks on screen ----
// The course texts leave out the vowel that a long vowel or a shadda already implies (حَمّام,
// تَراويح, إِلى) and the sukun of the article's lam. Owner's rule: every letter shows its mark. This
// adds them when Arabic is shown (data and recordings stay as they are; their keys don't change).
const FATHA = '\u064e', DAMMA = '\u064f', KASRA = '\u0650', SUKUN = '\u0652', SHADDA = '\u0651', DAGGER = '\u0670';
const VOWELS = new Set(['\u064b', '\u064c', '\u064d', FATHA, DAMMA, KASRA]);
const IS_MARK = /[\u064b-\u065f\u0670]/;
const SUN_L = new Set([...'تثدذرزسشصضطظلن']);
const BARE: Record<string, string> = {
  'في': 'فِي', 'ماذا': 'مَاذَا', 'لا': 'لَا', 'ما': 'مَا', 'يا': 'يَا', 'لي': 'لِي', 'ذو': 'ذُو', 'ذي': 'ذِي',
  'فيها': 'فِيهَا', 'فيه': 'فِيهِ', 'إلى': 'إِلَى', 'على': 'عَلَى', 'هذا': 'هَذَا', 'هذه': 'هَذِهِ', 'من': 'مِنْ',
  'عن': 'عَنْ', 'أنا': 'أَنَا', 'أنت': 'أَنْتَ', 'هو': 'هُوَ', 'هي': 'هِيَ', 'نعم': 'نَعَمْ', 'شاي': 'شَاي',
};
const hasVowel = (m: string) => [...m].some((c) => VOWELS.has(c));
function fixWord(w: string): string {
  const L: [string, string][] = [];
  for (const c of w) {
    if (IS_MARK.test(c) && L.length) L[L.length - 1][1] += c;
    else L.push([c, '']);
  }
  const n = L.length;
  if (n < 2 || L.some(([c]) => c < '\u0621' || c > '\u064a' || c === 'ـ')) return w; // letter shapes stay
  const plain = L.map(([c]) => c).join('');
  if (!L.some(([, m]) => m)) return BARE[plain] ?? w; // an unvowelled word: only common short words
  if (plain.includes('لله')) // Allah: only the fatha of the shadda
    return L.map(([c, m]) => c + m + (c === 'ل' && m.includes(SHADDA) && !hasVowel(m) ? FATHA : '')).join('');
  const long = new Array<boolean>(n).fill(false); // a bare و/ي that is a long vowel
  const add = new Array<string>(n).fill('');
  for (let i = n - 1; i >= 0; i--) {
    const [c, m] = L[i];
    const nx = i + 1 < n ? L[i + 1] : null;
    const fromNext = () => {
      if (!nx) return '';
      const nc = nx[0];
      if ((nc === 'ا' || nc === 'ى') && !(nc === 'ا' && i === n - 2 && c === 'و')) return FATHA;
      if (nc === 'و' && long[i + 1]) return DAMMA;
      if (nc === 'ي' && long[i + 1]) return KASRA;
      return '';
    };
    if ('اآىٱ'.includes(c) || (c === 'ة' && !m)) continue;
    if (m.includes(SHADDA) && !hasVowel(m)) {
      const v = m.includes(DAGGER) ? FATHA : fromNext();
      if (v) add[i] = v;
      continue;
    }
    if (m) continue;
    // the article's lam: (و/ف/ب/ك/ل +) ال, or لِل
    if (c === 'ل' && ((i >= 1 && L[i - 1][0] === 'ا' && (i === 1 || (i === 2 && 'وفبكل'.includes(L[0][0])))) || (i === 1 && L[0][0] === 'ل' && L[0][1].includes(KASRA)))) {
      if (nx && (nx[1].includes(SHADDA) || SUN_L.has(nx[0]))) continue; // before a sun letter it is silent
      add[i] = SUKUN;
      continue;
    }
    if (c === 'و' || c === 'ي') {
      const v = fromNext();
      const prev = i ? L[i - 1][1] : '';
      if (v === FATHA && !(c === 'و' && i === n - 2 && L[i + 1][0] === 'ا')) {
        add[i] = v;
        continue;
      }
      if (i > 0 && ((c === 'و' && prev.includes(DAMMA)) || (c === 'ي' && prev.includes(KASRA)) || (!prev && !v))) {
        long[i] = true;
        continue;
      }
      if (v) {
        add[i] = v;
        continue;
      }
      if (i > 0 && prev.includes(FATHA) && (i === n - 1 || (nx && nx[1] !== ''))) {
        add[i] = SUKUN; // diphthong ay / aw
        continue;
      }
      long[i] = true;
      continue;
    }
    const v = fromNext();
    if (v) add[i] = v;
  }
  return L.map(([c, m], i) => c + m + add[i]).join('');
}
const cacheFV = new Map<string, string>();
/** Text with every vowel mark shown (see above). */
export function fullVowels(s: string): string {
  let r = cacheFV.get(s);
  if (r === undefined) {
    r = s.replace(/[\u0621-\u065f\u0670]+/g, fixWord);
    if (cacheFV.size > 5000) cacheFV.clear();
    cacheFV.set(s, r);
  }
  return r;
}
/** fullVowels over a word given in coloured parts: the marks stay with their letters' part. */
export function fullVowelsParts(parts: string[]): string[] {
  const full = [...fullVowels(parts.join(''))];
  let p = 0;
  return parts.map((s) => {
    let k = [...s].filter((c) => !IS_MARK.test(c)).length;
    let out = '';
    while (p < full.length && (k > 0 || IS_MARK.test(full[p]))) {
      if (!IS_MARK.test(full[p])) {
        if (k === 0) break;
        k--;
      }
      out += full[p++];
    }
    return out;
  });
}
