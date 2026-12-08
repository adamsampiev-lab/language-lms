import { useState } from 'react';
import { useI18n } from '../i18n';
import type { QuizItem } from '../types';

const norm = (s: string) => s.trim().toLowerCase().replace(/[’']/g, "'").replace(/\s+/g, ' ');

/** Multiple-choice and gap-fill questions, checked automatically. */
export function Quiz({ items }: { items: QuizItem[] }) {
  const { t, lang } = useI18n();
  const [answers, setAnswers] = useState<Record<number, string | number>>({});
  const [checked, setChecked] = useState(false);

  const isRight = (it: QuizItem, i: number) => {
    const a = answers[i];
    if (a === undefined || a === '') return false;
    return it.kind === 'choice' ? a === it.answer : it.answer.some((x) => norm(x) === norm(String(a)));
  };
  const score = items.filter((it, i) => isRight(it, i)).length;

  return (
    <div className="quiz">
      {items.map((it, i) => (
        <fieldset key={i} className={'q' + (checked ? (isRight(it, i) ? ' ok' : ' bad') : '')}>
          <legend>
            <span className="qn">{i + 1}</span> {it.q}
            {lang === 'ru' && it.ru ? <span className="hint"> {it.ru}</span> : null}
          </legend>
          {it.kind === 'choice' ? (
            <div className="opts">
              {it.options.map((o, k) => (
                <label key={k} className={answers[i] === k ? 'sel' : ''}>
                  <input type="radio" name={`q${i}`} checked={answers[i] === k} onChange={() => { setChecked(false); setAnswers({ ...answers, [i]: k }); }} />
                  {o}
                </label>
              ))}
            </div>
          ) : (
            <input
              className="gap"
              type="text"
              autoCapitalize="off"
              autoCorrect="off"
              spellCheck={false}
              placeholder={t('quiz.type')}
              aria-label={t('quiz.type')}
              value={(answers[i] as string) ?? ''}
              onChange={(e) => { setChecked(false); setAnswers({ ...answers, [i]: e.target.value }); }}
            />
          )}
          {checked && !isRight(it, i) ? (
            <p className="answer">✓ {it.kind === 'choice' ? it.options[it.answer] : it.answer[0]}</p>
          ) : null}
        </fieldset>
      ))}
      <div className="quiz-actions">
        <button className="btn" onClick={() => setChecked(true)}>{t('quiz.check')}</button>
        {checked ? (
          <>
            <strong className="score">{t('quiz.score')}: {score} {t('quiz.of')} {items.length}</strong>
            <button className="btn ghost" onClick={() => { setChecked(false); setAnswers({}); }}>{t('quiz.retry')}</button>
          </>
        ) : null}
      </div>
    </div>
  );
}
