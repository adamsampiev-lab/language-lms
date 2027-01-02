// The level test, shared by «Запись на обучение» and the new student's first step to the lessons
// (pages/Level.tsx); and the choice of the lesson to begin with.
import { lessonNo } from '../custom';
import { loadIndex, useLoad } from '../content';
import { useI18n } from '../i18n';
import { LETTERS, TEST } from '../signup';
import { useS, type SKey } from '../signup-strings';
import { Panel } from './shell';

export function LevelOptions({ onZero, onKnown, onTest }: { onZero: () => void; onKnown: () => void; onTest: () => void }) {
  const { s } = useS();
  return (
    <div className="su-opts">
      {(
        [
          ['zero', onZero],
          ['known', onKnown],
          ['doTest', onTest],
        ] as const
      ).map(([k, act]) => (
        <button key={k} type="button" onClick={act}>
          <b>{s(k)}</b>
          <small>{s((k + 'T') as SKey)}</small>
        </button>
      ))}
    </div>
  );
}

/** One question; nothing says whether the answer was right. */
export function TestCard({ q: n, onAnswer, onSkip }: { q: number; onAnswer: (right: boolean) => void; onSkip: () => void }) {
  const { s, lang } = useS();
  const q = TEST[n];
  const letter = q.kind === 'letter';
  return (
    <>
      <Panel className="stack su-test">
        <small className="muted">
          {s('question')} {n + 1}
        </small>
        <h2>{s(q.kind)}</h2>
        <p className="su-q" dir="rtl" lang="ar">
          {q.q}
        </p>
        <div className="su-opts mid">
          {q.order.map((i) => (
            <button key={n + '-' + i} type="button" className={letter ? '' : 'su-ar'} lang={letter ? undefined : 'ar'} dir={letter ? undefined : 'rtl'} onClick={() => onAnswer(i === 0)}>
              {letter ? LETTERS[lang][q.a[i]] : q.a[i]}
            </button>
          ))}
          <button key={n + '-no'} type="button" className="su-no" onClick={() => onAnswer(false)}>
            {s('dunno')}
          </button>
        </div>
      </Panel>
      <p className="muted small">{s('calm')}</p>
      <button type="button" className="btn ghost wide" onClick={onSkip}>
        {s('skipTest')}
      </button>
    </>
  );
}

/** The lesson to begin with: opens from the calendar when the group is confirmed. */
export function StartPick({ level, value, onPick, disabled, hint = 'startHint' }: { level: number; value: string; onPick: (v: string) => void; disabled?: boolean; hint?: SKey }) {
  const { s, lang } = useS();
  const { t } = useI18n();
  const index = useLoad(loadIndex, []);
  if (level < 0 || !index) return null;
  const units = index.units.filter((u) => u.book === Math.max(1, level) && u.ready && !u.draft);
  const [unit, n] = value.split('/');
  const cur = units.find((u) => u.id === unit);
  return (
    <div className="stack su-start">
      <span>{s('startAt')}</span>
      {units.length ? (
        <>
          <div className="su-acts">
            <select value={cur ? unit : ''} disabled={disabled} aria-label={t('unit')} onChange={(e) => onPick(e.target.value && `${e.target.value}/${units.find((u) => u.id === e.target.value)!.lessons[0].n}`)}>
              <option value="">{s('startNone')}</option>
              {units.map((u) => (
                <option key={u.id} value={u.id}>
                  {t('unit')} {u.n} · {u.title[lang] || u.title.en}
                </option>
              ))}
            </select>
            {cur && (
              <select value={n} disabled={disabled} aria-label={t('lesson')} onChange={(e) => onPick(`${unit}/${e.target.value}`)}>
                {cur.lessons.map((l) => (
                  <option key={l.n} value={l.n}>
                    {t('lesson')} {lessonNo(l.n, cur.lessons)}
                  </option>
                ))}
              </select>
            )}
          </div>
          {cur && <small className="muted">{s(hint)}</small>}
        </>
      ) : (
        <small className="muted">{s('startSoon')}</small>
      )}
    </div>
  );
}
