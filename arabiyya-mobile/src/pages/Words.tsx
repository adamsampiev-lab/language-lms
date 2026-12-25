// Words: three modes over the course vocabulary, filtered by unit.
//  1. Cards: tap to flip; the back shows the meaning (no photos).
//  2. Speed: 60-second round, pick the translation out of four.
//  3. Type: write the answer yourself (Arabic letter keys when the answer is Arabic).
// Direction switch: Arabic → RU/EN or RU/EN → Arabic, for all three modes.
import { useEffect, useMemo, useRef, useState } from 'react';
import { loadIndex, loadWords, useLoad, type WordEntry } from '../content';
import { useI18n } from '../i18n';
import { Ar, Icon, Play } from '../components/ui';
import { Crumbs, PillToggle, Shell } from '../components/shell';
import { cleanAnswer } from '../script';
import { FormsSheet, useFormId } from './Forms';
import type { Lang } from '../types';
import { scoped, wordScore } from '../store';
import { useSynced } from '../livesync';
import { liveNow } from '../backend';
import { go } from '../router';
import { count, N_WORDS, UnitList } from '../components/UnitList';
import type { UnitMeta } from '../types';

type Mode = 'flash' | 'list' | 'speed' | 'type';
type Dir = 'ar' | 'tr'; // which side is shown as the prompt

const meaningOf = (w: WordEntry, lang: Lang) => (lang === 'ar' ? w.tr?.en : w.tr?.[lang] || w.tr?.en) || '';
const shuffle = <T,>(a: T[]) => {
  const b = [...a];
  for (let i = b.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [b[i], b[j]] = [b[j], b[i]];
  }
  return b;
};
/** In a live lesson both screens must start with the same order: shuffle by the words, not at random. */
const sameShuffle = <T extends { ar: string }>(a: T[]) => {
  let h = 11;
  for (const w of a) for (const c of w.ar) h = (h * 31 + c.charCodeAt(0)) | 0;
  const b = [...a];
  for (let i = b.length - 1; i > 0; i--) {
    h = (h * 1103515245 + 12345) | 0;
    const j = Math.abs(h) % (i + 1);
    [b[i], b[j]] = [b[j], b[i]];
  }
  return b;
};
const inLive = () => !!(liveNow().hosting || liveNow().following);

/** #/words = the units of a level; #/words/b1u07 = one unit; #/words/b1 = the whole level mixed. */
export function Words({ id }: { id?: string }) {
  const { t, tx, lang } = useI18n();
  const words = useLoad(loadWords, []);
  const idx = useLoad(loadIndex, []);
  const [q, setQ] = useState('');
  const list = useMemo(() => (words ?? []).filter((w) => !id || w.unit === id || (/^b\d$/.test(id) && w.unit.startsWith(id + 'u'))), [words, id]);
  if (!words || !idx) return <Shell>{null}</Shell>;
  const unit = idx.units.find((u) => u.id === id);
  if (id)
    return (
      <Shell>
        <Crumbs items={[[t('home'), '/'], [t('words'), '/words'], [unit ? `${t('unit')} ${unit.n}` : `${t('book')} ${id.slice(1)}`]]} />
        <h1 className="display page-title">{unit ? `${unit.n}. ${tx(unit.title)}` : t('allUnits')}</h1>
        <WordModes key={id} list={list} scoreKey={unit ? `unit:${id}` : undefined} />
      </Shell>
    );
  const n = (u: string) => words.filter((w) => w.unit.startsWith(u)).length;
  const row = (u: UnitMeta) => {
    const k = n(u.id);
    return { text: k ? count(k, lang, N_WORDS) : t('soon'), to: k ? () => go(`/words/${u.id}`) : undefined };
  };
  return (
    <Shell>
      <Crumbs items={[[t('home'), '/'], [t('words')]]} />
      <h1 className="display page-title">{t('words')}</h1>
      <UnitList
        row={row}
        all={(b) => (n(`b${b}u`) ? { title: t('allUnits'), text: `${count(n(`b${b}u`), lang, N_WORDS)} ${t('mixedUp')}`, to: () => go(`/words/b${b}`) } : null)}
        search={{ q, onChange: setQ, placeholder: t('wSearch') }}
        results={q.trim() ? <WordList list={words} q={q} /> : undefined}
      />
    </Shell>
  );
}

/** The three modes over a list of words (the Words page, and every "Words" block of a lesson).
 *  scoreKey: where the best % of the speed game and of typing is kept (homework counts it). */
export function WordModes({ list, scoreKey, inLesson }: { list: WordEntry[]; scoreKey?: string; inLesson?: boolean }) {
  const { t, lang } = useI18n();
  const [mode, setMode] = useSynced<Mode>('wmode', () => (inLesson ? 'flash' : (sessionStorage.getItem('wmode') as Mode) || 'flash'));
  const [dir, setDir] = useSynced<Dir>('wdir', () => (sessionStorage.getItem('wdir') as Dir) || 'ar');
  const other = lang === 'ar' ? 'EN' : lang.toUpperCase();
  const pick = (m: Mode) => (setMode(m), inLesson || sessionStorage.setItem('wmode', m));
  const pickDir = (d: Dir) => (setDir(d), sessionStorage.setItem('wdir', d));
  const key = `${list.length}/${list[0]?.ar}/${dir}/${lang}`;
  return (
    <div className={inLesson ? 'wmodes in-lesson' : 'wmodes'}>
      <div className="w-modes">
        <PillToggle
          options={[
            ['flash', t('wFlash')],
            ...(inLesson ? [] : ([['list', t('wList')]] as [Mode, string][])),
            ['speed', t('wSpeed')],
            ['type', t('wType')],
          ]}
          value={mode}
          onChange={pick}
        />
      </div>
      {mode !== 'list' && <div className="filters">
        <PillToggle
          dense
          options={[
            ['ar', `ع → ${other}`],
            ['tr', `${other} → ع`],
          ]}
          value={dir}
          onChange={pickDir}
        />
      </div>}
      {!list.length ? (
        <p className="muted center">{t('wordsEmpty')}</p>
      ) : mode === 'list' && !inLesson ? (
        <WordList list={list} />
      ) : mode === 'flash' || mode === 'list' ? (
        <Flash key={key} list={list} dir={dir} />
      ) : mode === 'speed' ? (
        <Speed key={key} list={list} dir={dir} onEnd={(pct) => scoreKey && wordScore(scoreKey, 'speed', pct)} />
      ) : (
        <TypeIt key={key} list={list} dir={dir} onPass={(pct) => scoreKey && wordScore(scoreKey, 'type', pct)} />
      )}
    </div>
  );
}

/** All the words as a list, with search by Arabic (vowel marks don't matter) or by meaning. */
function WordList({ list, q: given }: { list: WordEntry[]; q?: string }) {
  const { t, lang } = useI18n();
  const [own, setQ] = useState('');
  const q = given ?? own;
  const [more, setMore] = useState(1);
  const found = useMemo(() => {
    const qa = cleanAnswer(q);
    const qt = normTr(q);
    if (!qa && !qt) return list;
    return list.filter((w) => (qa && cleanAnswer(w.ar).includes(qa)) || (qt && normTr(meaningOf(w, lang)).includes(qt)));
  }, [list, q, lang]);
  const shown = found.slice(0, 150 * more);
  return (
    <div className="wlist">
      {given === undefined && <label className="wlist-search">
        <Icon name="search" />
        <input type="search" value={q} onChange={(e) => (setQ(e.target.value), setMore(1))} placeholder={t('wSearch')} dir="auto" aria-label={t('wSearch')} />
      </label>}
      <p className="muted small">
        {count(found.length, lang, N_WORDS)}
      </p>
      <ul className="wlist-rows">
        {shown.map((w, i) => (
          <li key={i} className="wlist-row">
            <Play text={w.ar} small />
            <Ar className="wlist-ar">{w.ar}</Ar>
            <span className="wlist-tr">{meaningOf(w, lang)}</span>
          </li>
        ))}
      </ul>
      {found.length > shown.length && (
        <div className="row-center">
          <button className="btn ghost" onClick={() => setMore(more + 1)}>
            {t('showMore')}
          </button>
        </div>
      )}
    </div>
  );
}

/** The prompt or answer side of a word: Arabic (with play button) or the meaning. */
function Side({ w, arabic, big }: { w: WordEntry; arabic: boolean; big?: boolean }) {
  const { lang } = useI18n();
  return arabic ? <Ar big={big}>{w.ar}</Ar> : <span className={big ? 'w-mean big' : 'w-mean'}>{meaningOf(w, lang)}</span>;
}

/** «Формы слова» button for words that have a forms table; opens them in a sheet over the practice. */
function FormsBtn({ ar }: { ar: string }) {
  const { t } = useI18n();
  const id = useFormId(ar);
  const [open, setOpen] = useState(false);
  if (!id) return null;
  return (
    <>
      <button type="button" className="btn ghost fm-open" onClick={(e) => (e.stopPropagation(), setOpen(true))}>
        <Icon name="forms" /> {t('forms')}
      </button>
      {open && <FormsSheet id={id} onClose={() => setOpen(false)} />}
    </>
  );
}

function Flash({ list, dir }: { list: WordEntry[]; dir: Dir }) {
  const { t } = useI18n();
  const [order, setOrder] = useSynced('forder', () => list.map((_, i) => i));
  const [i, setI] = useSynced('fi', 0);
  const [flip, setFlip] = useSynced('fflip', false);
  const w = list[order[i % order.length]];
  const move = (d: number) => {
    setFlip(false);
    setI((i + d + order.length) % order.length);
  };
  return (
    <div className="flash">
      <p className="hint">{t('flipHint')}</p>
      <button className={`fcard ${flip ? 'flipped' : ''}`} onClick={() => setFlip(!flip)} aria-pressed={flip}>
        <span className="fcard-in">
          <span className="fface front">
            <Side w={w} arabic={dir === 'ar'} big />
          </span>
          <span className="fface back">
            <Side w={w} arabic={dir !== 'ar'} big />
          </span>
        </span>
      </button>
      <div className="flash-nav">
        <button className="btn ghost" onClick={() => move(-1)}>
          <span className="flip">←</span> {t('back')}
        </button>
        <Play text={w.ar} />
        <span className="muted small" dir="ltr">
          {(i % order.length) + 1} / {order.length}
        </span>
        <button className="btn" onClick={() => move(1)}>
          {t('next')} <span className="flip">→</span>
        </button>
      </div>
      <div className="row-center">
        {flip && <FormsBtn ar={w.ar} />}
        <button className="btn text" onClick={() => (setOrder(shuffle(order)), setI(0), setFlip(false))}>
          ⤮ {t('shuffle')}
        </button>
      </div>
    </div>
  );
}

const ROUND = 60;
function Speed({ list, dir, onEnd }: { list: WordEntry[]; dir: Dir; onEnd?: (pct: number) => void }) {
  const { t, lang } = useI18n();
  const label = (w: WordEntry) => (dir === 'ar' ? meaningOf(w, lang) : w.ar);
  const bestKey = scoped(`yusr.best.${dir}`);
  const [state, setState] = useState<'intro' | 'play' | 'end'>('intro');
  const [left, setLeft] = useState(ROUND);
  const [score, setScore] = useState(0);
  const [tries, setTries] = useState(0);
  const [q, setQ] = useState<{ w: WordEntry; opts: string[] } | null>(null);
  const [chosen, setChosen] = useState<string | null>(null);
  const best = Number(localStorage.getItem(bestKey) || 0);
  const last = useRef<WordEntry | null>(null);

  const next = () => {
    const pool = list.length > 1 ? list.filter((x) => x !== last.current) : list;
    const w = pool[Math.floor(Math.random() * pool.length)];
    last.current = w;
    const right = label(w);
    const wrong = shuffle([...new Set((list.length >= 4 ? list : list).map(label))].filter((x) => x !== right)).slice(0, 3);
    setQ({ w, opts: shuffle([right, ...wrong]) });
    setChosen(null);
  };
  useEffect(() => {
    if (state !== 'play') return;
    const id = setInterval(() => setLeft((s) => s - 1), 1000);
    return () => clearInterval(id);
  }, [state]);
  useEffect(() => {
    if (state === 'play' && left <= 0) {
      setState('end');
      if (score > best) localStorage.setItem(bestKey, String(score));
      if (tries >= Math.min(5, list.length)) onEnd?.(Math.round((score / Math.max(1, tries)) * 100));
    }
  }, [left, state, score, best, bestKey, tries, list.length, onEnd]);

  if (state === 'intro' || state === 'end')
    return (
      <div className="panel speed-card center">
        {state === 'end' && <div className="eyebrow">{t('timeUp')}</div>}
        {state === 'end' ? <div className="big-score">{score}</div> : <p className="lead">{t('speedIntro')}</p>}
        {state === 'end' && tries > 0 && (
          <p className="pct-line">
            {Math.round((score / tries) * 100)}% {t('correctPct')} ({score}/{tries})
          </p>
        )}
        <p className="muted">
          {t('best')}: {Math.max(best, state === 'end' ? score : 0)}
        </p>
        <button
          className="btn"
          onClick={() => {
            setScore(0);
            setTries(0);
            setLeft(ROUND);
            next();
            setState('play');
          }}
        >
          {state === 'end' ? t('playAgain') : t('go')}
        </button>
      </div>
    );
  if (!q) return null;
  const right = label(q.w);
  const answer = (o: string) => {
    if (chosen) return;
    setChosen(o);
    setTries((x) => x + 1);
    if (o === right) setScore((s) => s + 1);
    setTimeout(next, o === right ? 350 : 900);
  };
  return (
    <div className="speed">
      <div className="speed-top">
        <span>
          {t('score')}: <b>{score}</b>
        </span>
        <span className="timer" dir="ltr">
          {left}s
        </span>
      </div>
      <div className="timebar">
        <span style={{ width: `${(left / ROUND) * 100}%` }} />
      </div>
      <div className="panel speed-q">
        <Side w={q.w} arabic={dir === 'ar'} big />
      </div>
      <div className="speed-opts">
        {q.opts.map((o) => (
          <button
            key={o}
            className={`opt ${chosen && o === right ? 'right' : ''} ${chosen === o && o !== right ? 'wrong' : ''}`}
            onClick={() => answer(o)}
          >
            {dir === 'ar' ? <span className="w-mean">{o}</span> : <Ar>{o}</Ar>}
          </button>
        ))}
      </div>
    </div>
  );
}

/** Loose check for a typed meaning: case, punctuation and the "(m.)" notes don't matter; any of the comma-separated variants counts. */
const normTr = (s: string) =>
  s
    .toLowerCase()
    .replace(/ё/g, 'е')
    .replace(/\(.*?\)/g, '')
    .replace(/[.,!?;:"'«»\-–—?]/g, ' ')
    .replace(/\s+/g, ' ')
    .trim();
function checkTyped(input: string, w: WordEntry, toArabic: boolean, lang: Lang) {
  if (toArabic) return cleanAnswer(input) === cleanAnswer(w.ar) && input.trim() !== '';
  const want = meaningOf(w, lang).replace(/\(.*?\)/g, '');
  const variants = want.split(/[,;/]/).map(normTr).filter(Boolean);
  const got = normTr(input);
  return !!got && (variants.includes(got) || normTr(want) === got);
}

export const KEYS = ['ض ص ث ق ف غ ع ه خ ح ج د', 'ش س ي ب ل ا ت ن م ك ط', 'ء ئ ؤ ر ى ة و ز ظ ذ أ إ آ'];
function TypeIt({ list, dir, onPass }: { list: WordEntry[]; dir: Dir; onPass?: (pct: number) => void }) {
  const { t, lang } = useI18n();
  const toArabic = dir === 'tr';
  const [order, setOrder] = useSynced('torder', () => (inLive() ? sameShuffle(list) : shuffle(list)));
  const [i, setI] = useSynced('ti', 0);
  const [text, setText] = useSynced('ttext', '');
  const [res, setRes] = useSynced<null | boolean>('tres', null);
  const [ok, setOk] = useState(0);
  const [passOk, setPassOk] = useState(0); // right answers in this pass through the list
  const [passPct, setPassPct] = useState<number | null>(null);
  const input = useRef<HTMLInputElement>(null);
  const w = order[i % order.length];
  // only the first try at a word counts; after the right answer was shown it is practice
  const [first, setFirst] = useState<boolean | null>(null);
  const [empty, setEmpty] = useState(false);
  const check = () => {
    if (res !== null) return next();
    if (!text.trim()) return setEmpty(true);
    const r = checkTyped(text, w, toArabic, lang);
    setRes(r);
    if (first === null) {
      setFirst(r);
      if (r) (setOk(ok + 1), setPassOk(passOk + 1));
    }
  };
  const next = () => {
    setRes(null);
    setFirst(null);
    setEmpty(false);
    setText('');
    if (i + 1 >= order.length) {
      const pct = Math.round((passOk / order.length) * 100);
      setPassPct(pct);
      onPass?.(pct);
      setPassOk(0);
      setOrder(shuffle(list));
    }
    setI((i + 1) % order.length);
    setTimeout(() => input.current?.focus(), 0);
  };
  return (
    <div className="typeit">
      <div className="speed-top">
        <span className="muted" dir="ltr">
          {(i % order.length) + 1} / {order.length}
        </span>
        <span>
          {ok} {t('correctOf')}
        </span>
      </div>
      {passPct !== null && (
        <p className="pct-line center">
          {t('lastPass')}: {passPct}% {t('correctPct')}
        </p>
      )}
      <div className="panel speed-q">
        <Side w={w} arabic={!toArabic} big />
        {!toArabic && <Play text={w.ar} small />}
      </div>
      <form
        className="type-row"
        onSubmit={(e) => {
          e.preventDefault();
          check();
        }}
      >
        <input
          ref={input}
          className={`type-in ${res === true ? 'right' : res === false ? 'wrong' : ''} ${toArabic ? 'ar' : ''}`}
          dir={toArabic ? 'rtl' : 'auto'}
          lang={toArabic ? 'ar' : lang}
          value={text}
          onChange={(e) => (setText(e.target.value), setRes(null), setEmpty(false))}
          placeholder={t('typeHere')}
          autoComplete="off"
          autoCapitalize="off"
          spellCheck={false}
          inputMode={toArabic ? 'none' : 'text'}
        />
        <button className="btn" type="submit">
          {res === null ? t('check') : t('next')}
        </button>
      </form>
      {empty && res === null && <div className="type-res no">{t('typeHere')}</div>}
      {res !== null && (
        <div className={`type-res ${res ? 'ok' : 'no'}`}>
          {res ? `✓ ${t('correct')}${first === false ? ` · ${t('practiceOnly')}` : ''}` : `${t('rightAnswer')}:`} {!res && <Side w={w} arabic={toArabic} />}
          {res && <Side w={w} arabic={toArabic} />}
        </div>
      )}
      {res !== null && (
        <div className="row-center">
          <FormsBtn ar={w.ar} />
        </div>
      )}
      {toArabic && (
        <div className="akeys" dir="rtl">
          {KEYS.map((row, r) => (
            <div key={r} className="akrow">
              {row.split(' ').map((k) => (
                <button key={k} type="button" className="akey" onClick={() => (setText(text + k), setRes(null), setEmpty(false))}>
                  {k}
                </button>
              ))}
            </div>
          ))}
          <div className="akrow">
            <button type="button" className="akey wide" onClick={() => setText(text + ' ')}>
              ␣
            </button>
            <button type="button" className="akey" onClick={() => setText([...text].slice(0, -1).join(''))} aria-label="⌫">
              ⌫
            </button>
          </div>
        </div>
      )}
      <div className="row-center">
        <button className="btn text" onClick={next}>
          {t('skip')} <Icon name="arrow" />
        </button>
      </div>
    </div>
  );
}
