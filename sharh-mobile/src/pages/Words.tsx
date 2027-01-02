// Words: three modes over the course vocabulary, filtered by unit.
//  1. Cards: tap to flip; the back shows the meaning (no photos).
//  2. Speed: pick the translation out of four, against a stopwatch; the best time is kept.
//  3. Type: write the answer yourself (Arabic letter keys when the answer is Arabic).
// Direction switch: Arabic → RU/EN or RU/EN → Arabic, for all three modes.
import { useEffect, useMemo, useRef, useState } from 'react';
import { loadIndex, loadWords, useLoad, type WordEntry } from '../content';
import { useI18n } from '../i18n';
import { Ar, Icon, Play } from '../components/ui';
import { Crumbs, PillToggle, Shell } from '../components/shell';
import { ArKeys, KeysSwitch, useArKeys } from '../components/ArKeys';
import { cleanAnswer } from '../script';
import { FormsSheet, useFormId } from './Forms';
import { scoped, useProgress, wordScore, wordTime } from '../store';
import { useSynced } from '../livesync';
import { inLive, useLive } from '../backend';
import { go } from '../router';
import { count, N_WORDS, UnitList } from '../components/UnitList';
import { useAccess } from '../access';
import { Locked } from '../components/Locked';
import type { UnitMeta } from '../types';

type Mode = 'flash' | 'list' | 'speed' | 'type';
type Dir = 'ar' | 'tr'; // which side is shown as the prompt

const meaningOf = (w: WordEntry) => w.tr?.ru || w.tr?.en || '';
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

/** #/words = the units of a level; #/words/b1u07 = one unit; #/words/b1 = the whole level mixed. */
export function Words({ id }: { id?: string }) {
  const { t, tx, lang } = useI18n();
  const every = useLoad(loadWords, []);
  const { unitOpen, known } = useAccess();
  const openIds = [...new Set((every ?? []).map((w) => w.unit))].filter(unitOpen).join();
  const words = useMemo(() => every && known ? every.filter((w) => openIds.split(',').includes(w.unit)) : undefined, [every, known, openIds]);
  const idx = useLoad(loadIndex, []);
  const [q, setQ] = useSynced('q', '', false);
  const list = useMemo(() => (words ?? []).filter((w) => !id || w.unit === id || (/^b\d$/.test(id) && w.unit.startsWith(id + 'u'))), [words, id]);
  if (!words || !idx) return <Shell>{null}</Shell>;
  const unit = idx.units.find((u) => u.id === id);
  if (id && !list.length && every?.some((w) => w.unit.startsWith(id))) return <Locked unit={unit?.id} />;
  if (id)
    return (
      <Shell>
        <Crumbs items={[[t('home'), '/'], [t('words'), '/words'], [unit ? `${t('unit')} ${unit.n}` : `${t('book')} ${id.slice(1)}`]]} />
        <h1 className="display page-title">{unit ? `${unit.n}. ${tx(unit.title)}` : t('allUnits')}</h1>
        <WordModes key={id} list={list} scoreKey={unit ? `unit:${id}` : undefined} />
      </Shell>
    );
  const n = (u: string, l = words) => l.filter((w) => w.unit.startsWith(u)).length;
  const row = (u: UnitMeta) => {
    const k = n(u.id, every);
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
  const [mode, setMode] = useSynced<Mode>('wmode', () => (inLesson || inLive() ? 'flash' : (sessionStorage.getItem('wmode') as Mode) || 'flash'));
  const [dir, setDir] = useSynced<Dir>('wdir', () => (!inLive() && (sessionStorage.getItem('wdir') as Dir)) || 'ar');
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
            ['ar', t('fromAr')],
            ['tr', t('fromTr')],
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
        <Speed key={key} list={list} dir={dir} listKey={scoreKey ?? `list:${list[0]?.unit.slice(0, 2)}`} onEnd={(pct) => scoreKey && wordScore(scoreKey, 'speed', pct)} />
      ) : (
        <TypeIt key={key} list={list} dir={dir} onPass={(pct) => scoreKey && wordScore(scoreKey, 'type', pct)} />
      )}
    </div>
  );
}

/** All the words as a list, with search by Arabic (vowel marks don't matter) or by meaning. */
function WordList({ list, q: given }: { list: WordEntry[]; q?: string }) {
  const { t, lang } = useI18n();
  const [own, setQ] = useSynced('wq', '');
  const q = given ?? own;
  const [more, setMore] = useState(1);
  const found = useMemo(() => {
    const qa = cleanAnswer(q);
    const qt = normTr(q);
    if (!qa && !qt) return list;
    return list.filter((w) => (qa && cleanAnswer(w.ar).includes(qa)) || (qt && normTr(meaningOf(w)).includes(qt)));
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
            <span className="wlist-tr">{meaningOf(w)}</span>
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
  
  return arabic ? <Ar big={big}>{w.ar}</Ar> : <span className={big ? 'w-mean big' : 'w-mean'}>{meaningOf(w)}</span>;
}

/** «Формы слова» button for words that have a forms table; opens them in a sheet over the practice. */
function FormsBtn({ ar }: { ar: string }) {
  const { t } = useI18n();
  const id = useFormId(ar);
  const [open, setOpen] = useSynced(`fsheet:${ar}`, false, false);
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

/** «На скорость» (owner 2026-12-28): every word of the round once, against a stopwatch. A word answered
 *  wrong comes back at the end, so the time is always for the same number of right answers and can be
 *  compared with the earlier rounds; a new best time gets a trophy. In a live lesson both screens show
 *  the same round; whoever taps, answers. */
const ROUND = 20; // words at most
interface Run {
  at: 'intro' | 'play' | 'end';
  id: number; // the round's number: a new one starts the stopwatch
  left: number[]; // words still to answer (places in the list), the first one is on the screen
  opts: number[];
  size: number;
  miss: number; // words that were not right at the first try
  bad: number[]; // those words
  chosen: number | null;
  ms: number;
}
interface Result {
  id: number;
  best: number | null; // before this round
  last: number[]; // earlier rounds, newest first
}
const NO_RUN: Run = { at: 'intro', id: 0, left: [], opts: [], size: 0, miss: 0, bad: [], chosen: null, ms: 0 };
const clock = (ms: number, tenths = false) => {
  const s = Math.floor(ms / 1000);
  return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}` + (tenths ? `.${Math.floor((ms % 1000) / 100)}` : '');
};
function Speed({ list, dir, listKey, onEnd }: { list: WordEntry[]; dir: Dir; listKey: string; onEnd?: (pct: number) => void }) {
  const { t } = useI18n();
  const label = (w: WordEntry) => (dir === 'ar' ? meaningOf(w) : w.ar);
  const [run, setRun] = useSynced<Run>(`sp:${dir}`, NO_RUN);
  const [res, setRes] = useSynced<Result | null>(`spr:${dir}`, null);
  const [now, setNow] = useState(0);
  const began = useRef(0);
  const leads = !!useLive().hosting; // the tutor's screen in a live lesson: the result is the student's
  const kept = useProgress().words?.[listKey]?.[dir === 'ar' ? 'msAr' : 'msTr'] ?? null;
  const lastKey = scoped(`sharh.runs.${dir}.${listKey}`);
  const readRuns = (): number[] => JSON.parse(localStorage.getItem(lastKey) || '[]');

  const optsFor = (i: number) => {
    const right = label(list[i]);
    const others = [...new Map(shuffle(list.map((w, k) => [label(w), k] as [string, number])).filter(([x]) => x !== right)).values()].slice(0, 3);
    return shuffle([i, ...others]);
  };
  const start = () => {
    // one card per meaning: the same word can stand twice in a list
    const uniq = [...new Map(list.map((w, k) => [label(w), k] as [string, number])).values()];
    const left = shuffle(uniq).slice(0, ROUND);
    setRes(null);
    setRun({ ...NO_RUN, at: 'play', id: Date.now(), left, size: left.length, opts: optsFor(left[0]) });
  };
  useEffect(() => {
    if (run.at !== 'play') return;
    began.current = performance.now();
    setNow(0);
    const id = setInterval(() => setNow(performance.now() - began.current), 100);
    return () => clearInterval(id);
  }, [run.at, run.id]);
  // the student's device keeps the results, whoever tapped the last answer
  const saved = useRef(run.at === 'end' ? run.id : 0);
  useEffect(() => {
    if (run.at !== 'end' || saved.current === run.id || leads) return;
    saved.current = run.id;
    const runs = readRuns();
    setRes({ id: run.id, best: kept, last: runs.slice(0, 5) });
    localStorage.setItem(lastKey, JSON.stringify([run.ms, ...runs].slice(0, 10)));
    wordTime(listKey, dir === 'ar' ? 'msAr' : 'msTr', run.ms);
    if (run.size >= Math.min(5, list.length)) onEnd?.(Math.round(((run.size - run.miss) / run.size) * 100));
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [run, leads]);

  if (run.at !== 'play') {
    const r = res?.id === run.id ? res : null;
    const record = !!r && r.best !== null && run.ms < r.best;
    const best = r ? (r.best === null ? run.ms : Math.min(r.best, run.ms)) : leads ? null : kept;
    return (
      <div className="panel speed-card center">
        {run.at === 'intro' ? (
          <p className="lead">{t('speedIntro')}</p>
        ) : (
          <>
            {record && (
              <div className="trophy">
                <Icon name="trophy" />
                <b>{t('newRecord')}</b>
              </div>
            )}
            {!record && <div className="eyebrow">{t('yourTime')}</div>}
            <div className="big-score" dir="ltr">
              {clock(run.ms, true)}
            </div>
            {r && r.best !== null && (
              <p className="pct-line">
                {record ? t('fasterBy') : t('slowerBy')} <bdi dir="ltr">{clock(Math.abs(run.ms - r.best), true)}</bdi>
              </p>
            )}
            {r && r.best === null && <p className="pct-line">{t('firstResult')}</p>}
            <p className="muted">
              {t('noMistakes')}: <bdi dir="ltr">{run.size - run.miss} / {run.size}</bdi>
            </p>
          </>
        )}
        {best !== null && (
          <p className="muted">
            {t('best')}: <b dir="ltr">{clock(best, true)}</b>
          </p>
        )}
        {!!r?.last.length && (
          <p className="muted small">
            {t('lastTimes')}: <bdi dir="ltr">{r.last.map((x) => clock(x, true)).join(' · ')}</bdi>
          </p>
        )}
        <button className="btn" onClick={start}>
          {run.at === 'end' ? t('playAgain') : t('go')}
        </button>
      </div>
    );
  }
  const i = run.left[0];
  const w = list[i];
  if (!w) return null;
  const answer = (o: number) => {
    if (run.chosen !== null) return;
    const ok = o === i;
    const first = !run.bad.includes(i);
    const ms = Math.round(performance.now() - began.current);
    const next: Run = { ...run, chosen: o, miss: run.miss + (!ok && first ? 1 : 0), bad: ok || !first ? run.bad : [...run.bad, i] };
    setRun(next);
    const rest = ok ? run.left.slice(1) : [...run.left.slice(1), i];
    if (!rest.length) return void setTimeout(() => setRun({ ...next, at: 'end', left: [], opts: [], chosen: null, ms }), 350);
    setTimeout(() => setRun({ ...next, left: rest, opts: optsFor(rest[0]), chosen: null }), ok ? 350 : 1100);
  };
  return (
    <div className="speed">
      <div className="speed-top">
        <span className="muted" dir="ltr">
          {run.size - run.left.length + 1} / {run.size}
        </span>
        <span className="timer" dir="ltr">
          {clock(now)}
        </span>
      </div>
      <div className="timebar">
        <span style={{ width: `${((run.size - run.left.length) / run.size) * 100}%` }} />
      </div>
      <div className="panel speed-q">
        <Side w={w} arabic={dir === 'ar'} big />
      </div>
      <div className="speed-opts">
        {run.opts.map((o) => (
          <button
            key={o}
            className={`opt ${run.chosen !== null && o === i ? 'right' : ''} ${run.chosen === o && o !== i ? 'wrong' : ''}`}
            onClick={() => answer(o)}
          >
            {dir === 'ar' ? <span className="w-mean">{meaningOf(list[o])}</span> : <Ar>{list[o].ar}</Ar>}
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
    .replace(/гь/g, 'х') // «Аллагь» and «Аллах» are both right when typed or searched
    .replace(/\(.*?\)/g, '')
    .replace(/[.,!?;:"'«»\-–—?]/g, ' ')
    .replace(/\s+/g, ' ')
    .trim();
function checkTyped(input: string, w: WordEntry, toArabic: boolean) {
  if (toArabic) return cleanAnswer(input) === cleanAnswer(w.ar) && input.trim() !== '';
  const want = meaningOf(w).replace(/\(.*?\)/g, '');
  const variants = want.split(/[,;/]/).map(normTr).filter(Boolean);
  const got = normTr(input);
  return !!got && (variants.includes(got) || normTr(want) === got);
}

function TypeIt({ list, dir, onPass }: { list: WordEntry[]; dir: Dir; onPass?: (pct: number) => void }) {
  const { t, lang } = useI18n();
  const toArabic = dir === 'tr';
  const [keys, flipKeys] = useArKeys();
  const [order, setOrder] = useSynced('torder', () => (inLive() ? sameShuffle(list) : shuffle(list)));
  const [i, setI] = useSynced('ti', 0);
  const [text, setText] = useSynced('ttext', '');
  const [res, setRes] = useSynced<null | boolean>('tres', null);
  const [ok, setOk] = useSynced('tok', 0);
  const [passOk, setPassOk] = useSynced('tpok', 0); // right answers in this pass through the list
  const [passPct, setPassPct] = useSynced<number | null>('tpct', null);
  const input = useRef<HTMLInputElement>(null);
  const w = order[i % order.length];
  // only the first try at a word counts; after the right answer was shown it is practice
  const [first, setFirst] = useSynced<boolean | null>('tfirst', null);
  const [empty, setEmpty] = useState(false);
  const check = () => {
    if (res !== null) return next();
    if (!text.trim()) return setEmpty(true);
    const r = checkTyped(text, w, toArabic);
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
          inputMode={toArabic && keys ? 'none' : 'text'}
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
      {toArabic && <KeysSwitch on={keys} onFlip={() => (flipKeys(), input.current?.focus())} />}
      {toArabic && keys && (
        <ArKeys marks onKey={(k) => (setText(text + k), setRes(null), setEmpty(false))} onBack={() => setText([...text].slice(0, -1).join(''))} />
      )}
      <div className="row-center">
        <button className="btn text" onClick={next}>
          {t('skip')} <Icon name="arrow" />
        </button>
      </div>
    </div>
  );
}
