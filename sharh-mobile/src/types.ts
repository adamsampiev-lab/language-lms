// Content types. Lesson content lives in public/content/<book>/<unit>.json (built from content-src/).
// Arabic text is stored fully vowelled; the vowel-marks switch strips marks on screen.

export type Lang = 'ar' | 'ru'; // the interface; lesson data also keeps English, which is not shown
/** Text in the interface languages; `ar` is the original book wording. */
export type L = { ar?: string; en?: string; ru?: string };
/** Picture id: a file in public/img/<book>/<unit>/<id>.webp */
export type Img = string;

export interface Word {
  ar: string;
  tr?: L; // meaning in en/ru
  img?: Img;
}

interface StepBase {
  title: L; // the exercise instruction, as in the book + translations
  page?: number; // PDF page of the scan this step comes from (for "Book page")
  note?: L; // help text for self-study
  alone?: boolean; // a section of its own, not joined with the other steps of its kind (questions before a text)
}

export type ChoiceItem = {
  q?: string; // Arabic prompt shown on screen
  say?: string; // Arabic played as audio (listening tasks); falls back to q
  hideText?: boolean; // listening: hide q until answered
  img?: Img; // picture prompt
  opts: { ar?: string; img?: Img }[];
  a: number; // index of the right option
};

/** A homework item that the app checks itself: dialogues heard 3×, words practised, text written. */
export type HwDo = 'listen' | 'words' | 'write';

export type Step =
  | (StepBase & { t: 'dialogue'; img?: Img; lines: { s: string; ar: string; tr?: L }[] })
  | (StepBase & { t: 'vocab'; items: Word[] })
  | (StepBase & { t: 'choice'; items: ChoiceItem[]; text?: string; img?: string })
  | (StepBase & { t: 'match'; pairs: { ar: string; img?: Img; b?: string; bt?: L }[] })
  | (StepBase & { t: 'order'; items: string[]; start?: string[]; img?: string })
  | (StepBase & {
      t: 'drill';
      example: string[];
      items: { img?: Img; cue?: string; model: string[] }[];
    })
  | (StepBase & { t: 'table'; rows: string[][][] })
  | (StepBase & { t: 'sounds'; pairs: { a: string; b: string; words: [string, string][] }[] })
  | (StepBase & { t: 'repeat'; items: { ar: string; ref?: string; img?: Img; tr?: L }[]; big?: boolean })
  | (StepBase & { t: 'answer'; text?: string; img?: string; items: { q: string; a: string }[] })
  | (StepBase & { t: 'letters'; groups: { letter: string; forms: string[]; words: string[] }[] })
  | (StepBase & { t: 'trace'; items: string[]; copy?: boolean; hand?: 'ruqaa' })
  | (StepBase & { t: 'lines' })
  | (StepBase & { t: 'pick'; items: { q?: string; opts: string[]; a: number[] }[] })
  | (StepBase & { t: 'media'; kind: 'audio' | 'video'; src?: string })
  | (StepBase & { t: 'homework'; items: (L & { do?: HwDo })[] })
  // view only: all dialogues of a lesson on one page (LessonPage builds it)
  | (StepBase & { t: 'dialogues'; items: (StepBase & { t: 'dialogue'; img?: Img; lines: { s: string; ar: string; tr?: L }[] })[] })
  // view only: the lesson's extra files (PDF, Word) that tutors upload
  | (StepBase & { t: 'files' })
  // view only: a video a tutor added to the lesson
  | (StepBase & { t: 'video'; vid: import('./backend').LessonVideo })
  // a video placed by a tutor as a lesson block (owner 2026-12-24): the id of videos/{id}
  | (StepBase & { t: 'vblock'; vid: string })
  // a reading text, or extra material made by a tutor: Arabic text, translation, picture, link
  // (listen = a listening text: the words stay hidden until the student opens them)
  // the alphabet lesson (lesson 0): letter cards, notes with examples, reading aloud, a quiz
  | (StepBase & { t: 'abc'; part: AbcPart; letters?: AbcLetter[]; notes?: { h: L; p: L; x: { ar: string; rd: L }[] }[]; reads?: { ar: string; sy: string; rd: L; m?: L }[]; quiz?: AbcQuiz[] })
  | (StepBase & { t: 'text'; listen?: boolean; ar?: string; tr?: L; img?: Img; link?: string; linkLabel?: string });

export type AbcPart = 'table' | 'how' | 'letters' | 'marks' | 'read' | 'check';
export interface AbcLetter {
  l: string;
  say: string; // the letter's name, as it is recorded
  name: L;
  snd: L; // how it sounds
  forms: string[]; // alone, at the start, in the middle, at the end
  word: { ar: string; m: L; img: Img };
}
/** ql = the question in the interface language, q = the Arabic it is about; an option is Arabic or a reading. */
export type AbcQuiz = { ql: L; q?: string; say?: string; opts: { ar?: string; l?: L }[]; a: number };

export type LessonKind =
  | 'alphabet'
  | 'dialogue'
  | 'vocab'
  | 'grammar'
  | 'sounds'
  | 'listening'
  | 'speaking'
  | 'reading'
  | 'writing'
  | 'video'
  | 'test';

/** One part of a grammar lesson's explanation («Правило»), shown before the practice. */
export interface RulePart {
  x: number[]; // numbers of the lesson's steps (from 1) this part explains
  h: L;
  p: L;
  f: [L, string][]; // word-order scheme: caption, Arabic word
  e: { ar: string; tr: L; say?: string }[]; // examples; say = the recorded wording when it differs
  w: L; // common mistake
}

export interface Lesson {
  n: number;
  kind: LessonKind;
  title: L;
  steps: Step[];
  rule?: RulePart[]; // kept outside steps: step numbers are saved in students' progress
  mins?: number; // rough lesson length in minutes
}

export interface UnitContent {
  id: string; // b1u01
  lessons: Lesson[];
}

// ---- Index (generated by content-src/build.py) ----
export interface LessonMeta {
  n: number;
  kind: LessonKind;
  title: L;
  steps: number; // 0 = not yet interactive
  mins?: number | null;
}
export interface UnitMeta {
  id: string;
  book: number;
  n: number;
  title: L;
  ready: boolean; // interactive content exists
  draft?: boolean; // still being checked: listed only for the admin and the co-admin
  lessons: LessonMeta[];
}
export interface BookMeta {
  n: number;
  custom?: boolean; // made by a tutor in the Tutor area
  draft?: boolean; // not published yet: only tutors see it
  level: L;
}
export interface ContentIndex {
  books: BookMeta[];
  units: UnitMeta[];
}
