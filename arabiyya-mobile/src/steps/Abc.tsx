// The alphabet lesson (lesson 0): the table of letters, letter cards, notes about writing and vowel
// marks, reading aloud with a check, and a quiz. Vowel marks are always shown here: they are the subject.
import { useCallback, useEffect, useState } from 'react';
import type { AbcLetter, AbcQuiz, L, Step } from '../types';
import { useI18n } from '../i18n';
import { useSettings } from '../store';
import { Icon, Mixed, Pic, Play } from '../components/ui';
import { fullVowels } from '../script';
import { sourceFor } from '../audio';
import { say, useSynced } from '../livesync';

const FORM = ['formAlone', 'formStart', 'formMid', 'formEnd'] as const;

/** Arabic with its vowel marks, whatever the switch in the settings says. */
function A({ children, className = '' }: { children: string; className?: string }) {
  const { arSize } = useSettings();
  return (
    <span className={`ar ${className}`} dir="rtl" lang="ar" style={{ '--ars': arSize } as React.CSSProperties}>
      {fullVowels(children)}
    </span>
  );
}

function LetterCard({ x, unit }: { x: AbcLetter; unit: string }) {
  const { t, tx, tr, lang } = useI18n();
  return (
    <div className="abc-card">
      <div className="abc-head">
        <A className="abc-l">{x.l}</A>
        <div className="abc-about">
          <div className="abc-name">
            <A>{x.say}</A>
            {lang !== 'ar' && <b>{tx(x.name)}</b>}
            <Play text={x.say} small quiet />
          </div>
          {lang !== 'ar' && (
            <p>
              <Mixed text={tr(x.snd)} />
            </p>
          )}
        </div>
      </div>
      <div className="abc-forms">
        {x.forms.map((f, i) => (
          <div key={i}>
            <A>{f}</A>
            <small>{t(FORM[i])}</small>
          </div>
        ))}
      </div>
      <div className="abc-word">
        <Pic unit={unit} img={x.word.img} />
        <div>
          <A>{x.word.ar}</A>
          {lang !== 'ar' && <span className="muted">{tr(x.word.m)}</span>}
        </div>
        <Play text={x.word.ar} small quiet />
      </div>
    </div>
  );
}

function Table({ letters, unit }: { letters: AbcLetter[]; unit: string }) {
  const { tx } = useI18n();
  const [at, setAt] = useSynced('abct', 0);
  return (
    <div className="abc-table">
      <LetterCard x={letters[at]} unit={unit} />
      <div className="abc-grid" dir="rtl">
        {letters.map((x, i) => (
          <button key={x.l} className={i === at ? 'on' : ''} aria-pressed={i === at} aria-label={tx(x.name)} onClick={() => (setAt(i), say(x.say))}>
            <A>{x.l}</A>
          </button>
        ))}
      </div>
    </div>
  );
}

/** An example with its reading; a tap plays it when there is a recording. */
function Example({ ar, rd }: { ar: string; rd: L }) {
  const { tx } = useI18n();
  const [on, setOn] = useState(false);
  useEffect(() => {
    sourceFor(ar).then((s) => setOn(s === 'file'));
  }, [ar]);
  const body = (
    <>
      <A>{ar}</A>
      <small dir="ltr">{tx(rd)}</small>
      {on && (
        <i>
          <Icon name="play" />
        </i>
      )}
    </>
  );
  return on ? (
    <button className="abc-ex" onClick={() => say(ar)}>
      {body}
    </button>
  ) : (
    <div className="abc-ex">{body}</div>
  );
}

function Question({ item, n, onSolved }: { item: AbcQuiz; n: number; onSolved: (n: number) => void }) {
  const { t, tx } = useI18n();
  const [picked, setPicked] = useSynced<number | null>(`abcq${n}`, null);
  const solved = picked === item.a;
  // questions about the letters of a word can be heard; «how is it read?» can't: the sound is the answer
  const voice = item.say ?? (item.opts[0].ar ? item.q : undefined);
  useEffect(() => {
    if (solved) onSolved(n);
  }, [solved, n, onSolved]);
  return (
    <div className={`choice ${solved ? 'solved' : ''}`}>
      <div className="choice-q">
        <span className="num">{n}</span>
        <span className="abc-ql">
          <Mixed text={tx(item.ql)} />
        </span>
        {voice && <Play text={voice} small quiet />}
      </div>
      {item.q && <A className="abc-q">{item.q}</A>}
      <div className="opts abc-opts" data-n={item.opts.length}>
        {item.opts.map((o, i) => (
          <button key={i} className={`opt ${picked === i ? (i === item.a ? 'right' : 'wrong') : ''} ${solved && i === item.a ? 'right' : ''}`} onClick={() => setPicked(i)}>
            {o.ar ? <A>{o.ar}</A> : <bdi><Mixed text={tx(o.l)} /></bdi>}
          </button>
        ))}
      </div>
      <div className={`feedback ${solved ? 'ok' : 'no'}`} aria-live="polite">{picked === null ? '' : solved ? t('correct') : t('wrong')}</div>
    </div>
  );
}

export function Abc({ step, unit, onSolved }: { step: Extract<Step, { t: 'abc' }>; unit: string; onSolved: () => void }) {
  const { t, tx, tr } = useI18n();
  const [ok, setOk] = useState<number[]>([]);
  const [open, setOpen] = useSynced<Record<number, boolean>>('abcr', {});
  const one = useCallback((n: number) => setOk((o) => (o.includes(n) ? o : [...o, n])), []);
  const total = step.quiz?.length ?? 0;
  useEffect(() => {
    if (total > 0 && ok.length >= total) onSolved();
  }, [ok, total, onSolved]);
  return (
    <div className="stack">
      {step.letters && step.part === 'table' && <Table letters={step.letters} unit={unit} />}
      {step.letters && step.part !== 'table' && (
        <div className="abc-cards">
          {step.letters.map((x) => (
            <LetterCard key={x.l} x={x} unit={unit} />
          ))}
        </div>
      )}
      {step.notes && (
        <div className="abc-cards">
          {step.notes.map((x, i) => (
            <div key={i} className="abc-card">
              <h3>
                <Mixed text={tx(x.h)} />
              </h3>
              <p>
                <Mixed text={tx(x.p)} />
              </p>
              {x.x.length > 0 && (
                <div className="abc-exs" dir="rtl">
                  {x.x.map((e) => (
                    <Example key={e.ar} {...e} />
                  ))}
                </div>
              )}
            </div>
          ))}
        </div>
      )}
      {step.reads?.map((x, i) => (
        <div key={i} className="qa abc-read">
          <div className="qa-q">
            <span className="num">{i + 1}</span>
            <A className="abc-q">{x.ar}</A>
            <Play text={x.ar} small quiet />
          </div>
          {open[i] ? (
            <div className="abc-ans">
              {x.sy !== x.ar && <A>{x.sy}</A>}
              <b dir="ltr">{tx(x.rd)}</b>
              {tr(x.m) && <span className="muted">{tr(x.m)}</span>}
            </div>
          ) : (
            <button className="btn small ghost" onClick={() => setOpen({ ...open, [i]: true })}>
              {t('check')}
            </button>
          )}
        </div>
      ))}
      {step.quiz && (
        <>
          {step.part !== 'check' && <h3 className="abc-h">{t('abcTask')}</h3>}
          <div className="abc-cards">
            {step.quiz.map((q, i) => (
              <Question key={i} item={q} n={i + 1} onSolved={one} />
            ))}
          </div>
        </>
      )}
    </div>
  );
}
