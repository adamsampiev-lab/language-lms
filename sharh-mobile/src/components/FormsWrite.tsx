// «Формы слова» › «Написать» (owner 2026-12-25): the app names a form, the student types it. A round
// is 10 forms of one word; wrong letters are marked, right letters with a wrong or missing vowel that
// changes the form count as half. The time runs quietly and is shown only at the end. The best result
// of each word goes with the progress (words["form:<id>"].type), so the tutor sees it.
import { useMemo, useRef, useState } from 'react';
import { useI18n } from '../i18n';
import { scoped, useProgress, wordScore } from '../store';
import { cleanAnswer, fullVowels } from '../script';
import { useSynced } from '../livesync';
import { inLive } from '../backend';
import type { Lang } from '../types';
import { ArKeys } from './ArKeys';
import { Ar, Play } from './ui';

export interface FormTask {
  text: string; // the right form
  ask: string; // what is asked: «Прошедшее время · ты (ж.)»
  ar?: string; // the Arabic pronoun or name of the form
}
type Mark = 'ok' | 'vowel' | 'no';

const T = {
  start: { ru: 'Напишите форму', en: 'Write the form', ar: 'اُكْتُبِ الصِّيغَةَ' },
  check: { ru: 'Проверить', en: 'Check', ar: 'تَحَقَّقْ' },
  next: { ru: 'Дальше', en: 'Next', ar: 'التّالي' },
  finish: { ru: 'К результату', en: 'See the result', ar: 'النَّتيجَةُ' },
  ok: { ru: 'Верно', en: 'Correct', ar: 'صَحيحٌ' },
  vowel: { ru: 'Буквы верные. Проверьте огласовку: она меняет форму.', en: 'The letters are right. Check the vowels: they change the form.', ar: 'الْحُروفُ صَحيحَةٌ. تَحَقَّقْ مِنَ الْحَرَكاتِ: فَهِيَ تُغَيِّرُ الصِّيغَةَ.' },
  slip: { ru: 'Верно, но проверьте огласовку.', en: 'Correct, but check the vowels.', ar: 'صَحيحٌ، لٰكِنْ تَحَقَّقْ مِنَ الْحَرَكاتِ.' },
  no: { ru: 'Ошибка. Правильно:', en: 'Not quite. The right form:', ar: 'خَطَأٌ. الصَّوابُ:' },
  score: { ru: 'Результат', en: 'Result', ar: 'النَّتيجَةُ' },
  half: { ru: 'с неточной огласовкой', en: 'with inexact vowels', ar: 'بِحَرَكاتٍ غَيْرِ دَقيقَةٍ' },
  time: { ru: 'Время', en: 'Time', ar: 'الْوَقْتُ' },
  best: { ru: 'Лучший', en: 'Best', ar: 'الْأَفْضَلُ' },
  last: { ru: 'Прошлый', en: 'Last', ar: 'السّابِقُ' },
  repeat: { ru: 'Повторить ошибки', en: 'Repeat the mistakes', ar: 'أَعِدِ الْأَخْطاءَ' },
  again: { ru: 'Ещё раз', en: 'Again', ar: 'مَرَّةً أُخْرى' },
};
const SIZE = 10;
const MARK = /[\u064b-\u065f\u0670]/;

/** Letters with the vowel signs that stand on them. */
function letters(s: string) {
  const out: [string, string][] = [];
  for (const c of s.replace(/ـ/g, '').replace(/\s+/g, ' ').trim()) {
    if (MARK.test(c)) {
      if (out.length) out[out.length - 1][1] += c;
    } else out.push([c, '']);
  }
  return out;
}
/** Do the typed signs agree with the form? Signs left out are fine. */
const agrees = (typed: string, form: string) => {
  const a = letters(typed);
  const b = letters(fullVowels(form));
  return a.length === b.length && a.every(([, m], i) => [...m].every((x) => b[i][1].includes(x)));
};
export function judge(typed: string, right: string, all: string[]): { mark: Mark; slip: boolean } {
  if (cleanAnswer(typed) !== cleanAnswer(right)) return { mark: 'no', slip: false };
  // other forms of the word written with the same letters
  const twins = all.filter((x) => cleanAnswer(x) === cleanAnswer(right) && fullVowels(x) !== fullVowels(right));
  if (!agrees(typed, right)) return twins.length ? { mark: 'vowel', slip: true } : { mark: 'ok', slip: true };
  return { mark: twins.some((x) => agrees(typed, x)) ? 'vowel' : 'ok', slip: false };
}
/** The typed letters; those that do not belong to the right form are marked (longest common part). */
function Diff({ typed, right }: { typed: string; right: string }) {
  const a = letters(typed);
  const fold = (c: string) => cleanAnswer(c) || c;
  const b = letters(right).map(([c]) => fold(c));
  const L = Array.from({ length: a.length + 1 }, () => new Array<number>(b.length + 1).fill(0));
  for (let i = a.length - 1; i >= 0; i--) for (let j = b.length - 1; j >= 0; j--) L[i][j] = fold(a[i][0]) === b[j] ? L[i + 1][j + 1] + 1 : Math.max(L[i + 1][j], L[i][j + 1]);
  const good = new Set<number>();
  for (let i = 0, j = 0; i < a.length && j < b.length; )
    if (fold(a[i][0]) === b[j]) (good.add(i), i++, j++);
    else if (L[i + 1][j] >= L[i][j + 1]) i++;
    else j++;
  return (
    <span className="ar fw-diff" dir="rtl">
      {a.map(([c, m], i) => (
        <span key={i} className={good.has(i) ? '' : 'bad'}>
          {c + m}
        </span>
      ))}
    </span>
  );
}

const pick = (tasks: FormTask[]) => {
  const l = [...tasks];
  for (let i = l.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [l[i], l[j]] = [l[j], l[i]];
  }
  return l.slice(0, SIZE);
};

export function FormsWrite({ id, meaning, tasks, lang }: { id: string; meaning: string; tasks: FormTask[]; lang: Lang }) {
  const { t } = useI18n();
  const all = useMemo(() => tasks.map((x) => x.text), [tasks]);
  const best = useProgress().words?.[`form:${id}`]?.type;
  const lastKey = scoped(`sharh.formLast.${id}`);
  const [last, setLast] = useState(() => localStorage.getItem(lastKey));
  // in a live lesson both screens show the same form and what is typed
  const [round, setRound] = useSynced(`fwr:${id}`, () => (inLive() ? tasks.slice(0, SIZE) : pick(tasks)));
  const [marks, setMarks] = useSynced<Mark[]>(`fwm:${id}`, []);
  const [text, setText] = useSynced(`fwt:${id}`, '');
  const [res, setRes] = useSynced<ReturnType<typeof judge> | null>(`fwa:${id}`, null);
  const [secs, setSecs] = useSynced(`fws:${id}`, 0);
  const began = useRef(Date.now());
  const redo = useRef(false); // repeating mistakes is practice: the result of the word stays
  const input = useRef<HTMLInputElement>(null);
  const x = (k: keyof typeof T) => T[k][lang];
  const i = marks.length - (res ? 1 : 0);
  const over = marks.length === round.length && !res;
  const begin = (l: FormTask[], again = false) => {
    redo.current = again;
    began.current = Date.now();
    setRound(l);
    setMarks([]);
    setText('');
    setRes(null);
  };
  const submit = () => {
    if (!res) {
      if (!text.trim()) return;
      const r = judge(text, round[i].text, all);
      setRes(r);
      setMarks([...marks, r.mark]);
      if (marks.length + 1 === round.length) setSecs(Math.round((Date.now() - began.current) / 1000));
      return;
    }
    setRes(null);
    setText('');
    if (marks.length < round.length) return void setTimeout(() => input.current?.focus(), 0);
    if (redo.current) return;
    const pct = Math.round((marks.reduce((n, m) => n + (m === 'ok' ? 1 : m === 'vowel' ? 0.5 : 0), 0) / marks.length) * 100);
    wordScore(`form:${id}`, 'type', pct);
    localStorage.setItem(lastKey, String(pct));
  };
  if (over) {
    const ok = marks.filter((m) => m === 'ok').length;
    const half = marks.filter((m) => m === 'vowel').length;
    const wrong = round.filter((_, k) => marks[k] !== 'ok');
    return (
      <div className="fm-quiz panel fw-end">
        <span className="muted">{x('score')}</span>
        <b className="big-score" dir="ltr">
          {ok}/{round.length}
        </b>
        {half > 0 && (
          <span>
            + {half} {x('half')}
          </span>
        )}
        <span className="muted">
          {x('time')}: <bdi>{Math.floor(secs / 60)}:{String(secs % 60).padStart(2, '0')}</bdi>
          {best !== undefined && ` · ${x('best')}: ${best}%`}
          {last !== null && !redo.current && ` · ${x('last')}: ${last}%`}
        </span>
        <div className="btn-row center">
          {wrong.length > 0 && (
            <button className="btn" onClick={() => begin(wrong, true)}>
              {x('repeat')} ({wrong.length})
            </button>
          )}
          <button className={`btn ${wrong.length ? 'ghost' : ''}`} onClick={() => (setLast(localStorage.getItem(lastKey)), begin(pick(tasks)))}>
            {x('again')}
          </button>
        </div>
      </div>
    );
  }
  const q = round[i];
  return (
    <div className="fm-quiz panel">
      <div className="fm-quiz-top">
        <span className="muted">{x('start')}</span>
        <span className="ctag" dir="ltr">
          {i + 1} / {round.length}
        </span>
      </div>
      <div className="fm-quiz-q">
        <b>{meaning}</b>
        {q.ar && (
          <span className="fm-big-s" dir="rtl">
            {fullVowels(q.ar)}
          </span>
        )}
        <span>{q.ask}</span>
      </div>
      <form
        className="type-row"
        onSubmit={(e) => {
          e.preventDefault();
          submit();
        }}
      >
        <input
          ref={input}
          className={`type-in ar ${res ? (res.mark === 'no' ? 'wrong' : 'right') : ''}`}
          dir="rtl"
          lang="ar"
          inputMode="none"
          value={text}
          readOnly={!!res}
          onChange={(e) => setText(e.target.value)}
          placeholder={t('typeHere')}
          aria-label={x('start')}
          autoComplete="off"
          autoCapitalize="off"
          spellCheck={false}
        />
        <button className="btn">{!res ? x('check') : marks.length === round.length ? x('finish') : x('next')}</button>
      </form>
      {res ? (
        <div className={`type-res ${res.mark === 'ok' ? 'ok' : 'no'}`}>
          {res.mark === 'no' && <Diff typed={text} right={q.text} />}
          <span>{res.mark === 'ok' ? (res.slip ? x('slip') : `✓ ${x('ok')}`) : x(res.mark)}</span>
          <Ar big>{q.text}</Ar>
          <Play text={q.text} small quiet />
        </div>
      ) : (
        <ArKeys marks onKey={(k) => setText(text + k)} onBack={() => setText([...text].slice(0, -1).join(''))} />
      )}
    </div>
  );
}
