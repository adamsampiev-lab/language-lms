import { useMemo, useState } from 'react';
import { useI18n } from '../i18n';
import { compareAnswer } from '../script';
import type { L10n, QuizItem } from '../types';
import { ArabicInput } from './ArabicInput';
import { Ar, Auto } from './script';
import { SpeakButton } from './Speak';

/** A prompt that may hold an Arabic line (shown big) and an instruction/translation in the interface language. */
export function Prompt({ v, speakAr }: { v: L10n; speakAr?: boolean }) {
  const { lang } = useI18n();
  const ui = lang === 'ar' ? '' : v[lang] || v.en || '';
  return (
    <span className="prompt">
      {v.ar ? (
        <>
          <Ar text={v.ar} /> {speakAr ? <SpeakButton text={v.ar} /> : null}
        </>
      ) : null}
      {ui ? <span className={v.ar ? 'prompt-ui' : ''}> {ui}</span> : lang === 'ar' && !v.ar ? <span>{v.en}</span> : null}
    </span>
  );
}

type Answer = number | boolean | string | string[];

/** All question types, checked automatically: multiple choice, true/false, word order, typed gap. */
export function Quiz({ items }: { items: QuizItem[] }) {
  const { t } = useI18n();
  const [answers, setAnswers] = useState<Record<number, Answer>>({});
  const [checked, setChecked] = useState(false);
  const [round, setRound] = useState(0);

  const verdict = (it: QuizItem, i: number): 'exact' | 'almost' | 'wrong' => {
    const a = answers[i];
    if (a === undefined || a === '' || (Array.isArray(a) && a.length === 0)) return 'wrong';
    switch (it.kind) {
      case 'mcq':
        return a === it.answer ? 'exact' : 'wrong';
      case 'trueFalse':
        return a === it.answer ? 'exact' : 'wrong';
      case 'order':
        return compareAnswer((a as string[]).join(' '), it.answer);
      case 'gap': {
        const best = it.answer.map((x) => compareAnswer(String(a), x));
        return best.includes('exact') ? 'exact' : best.includes('almost') ? 'almost' : 'wrong';
      }
    }
  };
  const score = items.filter((it, i) => verdict(it, i) !== 'wrong').length;
  const set = (i: number, v: Answer) => {
    setChecked(false);
    setAnswers({ ...answers, [i]: v });
  };

  return (
    <div className="quiz" key={round}>
      {items.map((it, i) => {
        const v = checked ? verdict(it, i) : null;
        return (
          <fieldset key={i} className={'q' + (v ? (v === 'wrong' ? ' bad' : ' ok') : '')}>
            <legend>
              <span className="qn">{i + 1}</span>{' '}
              {it.kind === 'mcq' ? <Prompt v={it.question} speakAr /> : null}
              {it.kind === 'trueFalse' ? <Prompt v={it.statement} speakAr /> : null}
              {it.kind === 'order' ? <Prompt v={it.prompt} /> : null}
              {it.kind === 'gap' ? <Prompt v={it.prompt} /> : null}
            </legend>
            {it.kind === 'mcq' ? (
              <div className="opts">
                {it.options.map((o, k) => (
                  <label key={k} className={answers[i] === k ? 'sel' : ''}>
                    <input type="radio" name={`q${round}-${i}`} checked={answers[i] === k} onChange={() => set(i, k)} />
                    <Auto text={o} />
                  </label>
                ))}
              </div>
            ) : null}
            {it.kind === 'trueFalse' ? (
              <div className="opts row">
                {[true, false].map((b) => (
                  <label key={String(b)} className={answers[i] === b ? 'sel' : ''}>
                    <input type="radio" name={`q${round}-${i}`} checked={answers[i] === b} onChange={() => set(i, b)} />
                    {b ? t('quiz.true') : t('quiz.false')}
                  </label>
                ))}
              </div>
            ) : null}
            {it.kind === 'order' ? <OrderQ it={it} value={(answers[i] as string[]) ?? []} onChange={(w) => set(i, w)} /> : null}
            {it.kind === 'gap' ? (
              <div className="gapq">
                {it.before ? <Ar text={it.before} /> : null}
                <ArabicInput value={(answers[i] as string) ?? ''} onChange={(s) => set(i, s)} placeholder={t('quiz.type')} />
                {it.after ? <Ar text={it.after} /> : null}
              </div>
            ) : null}
            {v === 'almost' ? <p className="almost">{t('quiz.almost')}</p> : null}
            {v === 'wrong' ? (
              <p className="answer">
                {t('quiz.bad')}{' '}
                {it.kind === 'mcq' ? <Auto text={it.options[it.answer]} /> : null}
                {it.kind === 'trueFalse' ? (it.answer ? t('quiz.true') : t('quiz.false')) : null}
                {it.kind === 'order' ? <Ar text={it.answer} /> : null}
                {it.kind === 'gap' ? <Ar text={it.answer[0]} /> : null}
              </p>
            ) : null}
          </fieldset>
        );
      })}
      <div className="quiz-actions">
        <button className="btn" onClick={() => setChecked(true)}>{t('quiz.check')}</button>
        {checked ? (
          <>
            <strong className="score">{t('quiz.score')}: {score} {t('quiz.of')} {items.length}</strong>
            <button className="btn ghost" onClick={() => { setChecked(false); setAnswers({}); setRound(round + 1); }}>{t('quiz.retry')}</button>
          </>
        ) : null}
      </div>
    </div>
  );
}

/** Tap the words in the right order. The word bank is shuffled in a stable way. */
function OrderQ({ it, value, onChange }: { it: Extract<QuizItem, { kind: 'order' }>; value: string[]; onChange: (w: string[]) => void }) {
  const { t } = useI18n();
  const bank = useMemo(() => it.words.map((w, k) => ({ w, k })).sort((a, b) => ((a.k * 5 + 2) % 7) - ((b.k * 5 + 2) % 7) || a.k - b.k), [it.words]);
  const used = new Set<number>();
  // map picked words back to bank positions
  const picked = value.map((w) => {
    const hit = bank.find((b) => b.w === w && !used.has(b.k));
    if (hit) used.add(hit.k);
    return hit?.k ?? -1;
  });
  return (
    <div className="order">
      <div className="order-line ar" dir="rtl" aria-label={t('quiz.order')}>
        {value.length === 0 ? <span className="hint">{t('quiz.order')}</span> : null}
        {value.map((w, n) => (
          <button key={n} type="button" className="word-chip on" onClick={() => onChange(value.filter((_, j) => j !== n))}>
            <Ar text={w} />
          </button>
        ))}
        {value.length ? <button type="button" className="btn small ghost" onClick={() => onChange([])}>{t('quiz.clear')}</button> : null}
      </div>
      <div className="order-bank" dir="rtl">
        {bank.map((b) => (
          <button key={b.k} type="button" className="word-chip" disabled={used.has(b.k)} onClick={() => onChange([...value, b.w])}>
            <Ar text={b.w} />
          </button>
        ))}
      </div>
      <span hidden>{picked.length}</span>
    </div>
  );
}
