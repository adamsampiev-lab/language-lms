// "Memorize words": three small games built from a word list. The three mode buttons are the same size.
import { useMemo, useState } from 'react';
import { useI18n } from '../i18n';
import { compareAnswer } from '../script';
import type { Phrase } from '../types';
import { ArabicInput } from './ArabicInput';
import { Ar, Meaning, Translit, phraseMeaning } from './script';
import { SpeakButton } from './Speak';

type Mode = 'cards' | 'match' | 'write';

const shuffle = <T,>(a: T[]) => {
  const x = [...a];
  for (let i = x.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [x[i], x[j]] = [x[j], x[i]];
  }
  return x;
};

export function VocabGames({ items }: { items: Phrase[] }) {
  const { t } = useI18n();
  const [mode, setMode] = useState<Mode | null>(null);
  const [open, setOpen] = useState(false);
  const words = useMemo(() => items.filter((i) => i.ar && !i.say), [items]); // letters (with `say`) are not word games
  if (words.length < 3) return null;
  return (
    <div className="games">
      <button className="btn" onClick={() => setOpen(!open)} aria-expanded={open}>
        ▤ {t('games.title')}
      </button>
      {open ? (
        <div className="games-panel">
          <div className="mode-row">
            {(['cards', 'match', 'write'] as Mode[]).map((m) => (
              <button key={m} className={'mode' + (mode === m ? ' on' : '')} onClick={() => setMode(m)}>
                <strong>{t('games.' + m)}</strong>
                <span>{t('games.' + m + '.sub')}</span>
              </button>
            ))}
          </div>
          {mode === 'cards' ? <Cards words={words} /> : null}
          {mode === 'match' ? <MatchGame words={words} /> : null}
          {mode === 'write' ? <WriteGame words={words} /> : null}
        </div>
      ) : null}
    </div>
  );
}

function Cards({ words }: { words: Phrase[] }) {
  const { t } = useI18n();
  const deck = useMemo(() => shuffle(words), [words]);
  const [i, setI] = useState(0);
  const [flip, setFlip] = useState(false);
  const w = deck[i % deck.length];
  return (
    <div className="card-game">
      <button className="flash" onClick={() => setFlip(!flip)}>
        {flip ? <Meaning item={w} className="big-meaning" /> : (
          <>
            <Ar text={w.ar} className="big" />
            <Translit item={w} centered />
          </>
        )}
      </button>
      <div className="row-actions">
        <SpeakButton text={w.ar} />
        <button className="btn ghost" onClick={() => setFlip(!flip)}>{t('games.flip')}</button>
        <button className="btn" onClick={() => { setFlip(false); setI(i + 1); }}>{t('class.next')} ({(i % deck.length) + 1}/{deck.length})</button>
      </div>
    </div>
  );
}

function MatchGame({ words }: { words: Phrase[] }) {
  const { t, lang } = useI18n();
  const [round, setRound] = useState(0);
  const set = useMemo(() => shuffle(words).slice(0, 5), [words, round]); // eslint-disable-line react-hooks/exhaustive-deps
  const right = useMemo(() => shuffle(set.map((_, k) => k)), [set]);
  const [sel, setSel] = useState<number | null>(null);
  const [done, setDone] = useState<Set<number>>(new Set());
  const [wrong, setWrong] = useState<number | null>(null);
  const finished = done.size === set.length;
  return (
    <div className="match">
      <div className="cols">
        <div>
          {set.map((w, k) => (
            <button key={k} disabled={done.has(k)} className={'tile' + (sel === k ? ' sel' : '') + (done.has(k) ? ' done' : '')} onClick={() => setSel(k)}>
              <Ar text={w.ar} />
            </button>
          ))}
        </div>
        <div>
          {right.map((k) => (
            <button
              key={k}
              disabled={done.has(k)}
              className={'tile right' + (done.has(k) ? ' done' : '') + (wrong === k ? ' wrong' : '')}
              onClick={() => {
                if (sel === null) return;
                if (sel === k) { setDone(new Set(done).add(k)); setSel(null); }
                else { setWrong(k); setTimeout(() => setWrong(null), 500); }
              }}
            >
              {phraseMeaning(set[k], lang)}
            </button>
          ))}
        </div>
      </div>
      {finished ? (
        <p className="win">★ {t('match.done')} <button className="btn small" onClick={() => { setRound(round + 1); setDone(new Set()); setSel(null); }}>{t('quiz.retry')}</button></p>
      ) : null}
    </div>
  );
}

function WriteGame({ words }: { words: Phrase[] }) {
  const { t, lang } = useI18n();
  const deck = useMemo(() => shuffle(words), [words]);
  const [i, setI] = useState(0);
  const [text, setText] = useState('');
  const [res, setRes] = useState<'exact' | 'almost' | 'wrong' | null>(null);
  const w = deck[i % deck.length];
  return (
    <div className="write-game">
      <p className="task">{phraseMeaning(w, lang)}</p>
      <ArabicInput value={text} onChange={(s) => { setText(s); setRes(null); }} placeholder={t('quiz.type')} />
      <div className="row-actions">
        <button className="btn" onClick={() => setRes(compareAnswer(text, w.ar))}>{t('quiz.check')}</button>
        <button className="btn ghost" onClick={() => { setText(''); setRes(null); setI(i + 1); }}>{t('class.next')}</button>
      </div>
      {res === 'exact' ? <p className="win">{t('quiz.ok')}</p> : null}
      {res === 'almost' ? <p className="almost">{t('quiz.almost')}</p> : null}
      {res === 'wrong' ? <p className="answer">{t('quiz.bad')} <Ar text={w.ar} /></p> : null}
    </div>
  );
}
