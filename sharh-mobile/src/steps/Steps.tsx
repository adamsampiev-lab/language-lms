// One renderer per step type. Every step is usable alone (self-study) and on a shared screen (live class).
import { createContext, Fragment, useContext, useEffect, useMemo, useRef, useState } from 'react';
import type { ChoiceItem, Step } from '../types';
import { hwKind, useHwRequired } from '../homework';
import { Ar, Icon, Pic, Play } from '../components/ui';
import { useI18n } from '../i18n';
import { countListen, setHw, setText, useProgress, useSettings, type Progress, setSetting } from '../store';
import { WriteSheet } from '../components/WriteSheet';
import { writeMissing, writeRule, type LessonInfo } from './writeCheck';

import { backend, DEFAULT_CARD, hasContacts, tutorCard, useAccount, type Submission, type TutorCard } from '../backend';
import { useA } from '../acc-strings';
import { ShareMenu } from '../components/ShareMenu';
import { AssignBox } from '../components/Assign';
import { pauseAudio, play, playLine, resumeAudio, sourceFor, stopAudio, type AudioSource } from '../audio';
import { stripMarks } from '../script';
import { go, useRoute } from '../router';
import { Files } from '../components/Files';
import { Abc } from './Abc';
import { VideoStep } from '../components/VideoBlock';
import { useLessonVideos, useVideo, useWatched, WATCHED_OK } from '../video';
import { WordModes } from '../pages/Words';
import { say, useSharedWindow, useSynced, useSyncedEvent } from '../livesync';

type P<T extends Step['t']> = { step: Extract<Step, { t: T }>; unit: string };

/** The lesson page tells the step on the screen how to report "solved" (not only viewed). */
export const SolveCtx = createContext<((part?: string) => void) | null>(null);
/** Report once when the exercise is solved. */
function useSolvedWhen(done: boolean) {
  const solve = useContext(SolveCtx);
  useEffect(() => {
    if (done) solve?.();
  }, [done, solve]);
}

/** Exercises: the step counts only when solved. Other steps count once viewed. */
const EXERCISE = new Set<Step['t']>(['choice', 'match', 'order', 'pick']);
export type StepState = 'done' | 'seen' | 'todo';
/** What each step of a lesson stands at, and whether the lesson can count as passed:
 *  exercises solved, every dialogue heard to the end (or read, when it has no recording),
 *  every homework item done (if homework is required), other steps viewed. A passed lesson stays
 *  passed, but undone homework never shows a tick. */
export function stepStates(
  view: Step[],
  src: Step[],
  where: string,
  p: Progress,
  watched: Record<string, number>,
  hwNeeded = false, // homework counts only when the tutor made it required for this student
): { states: StepState[]; complete: boolean } {
  const seen = p.steps[where] ?? -1;
  const solved = p.solved?.[where] ?? [];
  const legacy = !!p.done[where];
  const opened = solved.some((x) => x.startsWith('v')); // passed before this check existed: stays passed
  const heard = (k: number) => (p.listen?.[`${where}#${k}`] ?? 0) > 0 || solved.includes(`d${k}`);
  let dlg = 0;
  const states = view.map((s, i): StepState => {
    // opened steps are listed as "v<i>"; progress from before that list existed: every step up to the furthest
    const visited = opened ? solved.includes(`v${i}`) : i <= seen;
    if (legacy && s.t !== 'homework') return 'done';
    let ok: boolean;
    if (EXERCISE.has(s.t) || (s.t === 'abc' && s.quiz)) ok = solved.includes(`s${src.indexOf(s)}`);
    else if (s.t === 'dialogue') ok = heard(dlg++);
    else if (s.t === 'dialogues') ok = s.items.map(() => heard(dlg++)).every(Boolean);
    else if (s.t === 'homework') {
      const items = s.items.map((it, k) => ({ k, kind: hwKind(it) })).filter((x) => x.kind !== 'voice');
      const ticks = p.hw[where] ?? [];
      const vids = view.filter((x): x is Extract<Step, { t: 'video' }> => x.t === 'video');
      ok = items.every((x) => ticks.includes(x.k)) && vids.every((v) => (watched[v.vid.id] ?? 0) >= WATCHED_OK);
    } else ok = visited;
    return ok ? 'done' : visited ? 'seen' : 'todo';
  });
  const required = (s: Step) => !['files', 'video', 'vblock'].includes(s.t) && (hwNeeded || s.t !== 'homework');
  return { states, complete: legacy || view.every((s, i) => !required(s) || states[i] === 'done') };
}

/** Stable shuffle (same order every time for the same content). */
function shuffled<T>(xs: T[], seed: string): T[] {
  let h = 7;
  for (const c of seed) h = (h * 31 + c.charCodeAt(0)) | 0;
  const a = [...xs];
  for (let i = a.length - 1; i > 0; i--) {
    h = (h * 1103515245 + 12345) | 0;
    const j = Math.abs(h) % (i + 1);
    [a[i], a[j]] = [a[j], a[i]];
  }
  // never leave it identical to the original when there is a choice
  if (a.length > 1 && a.every((x, i) => x === xs[i])) a.push(a.shift()!);
  return a;
}

// ---------------- The alphabet lesson ----------------
function AbcStep({ step, unit }: P<'abc'>) {
  const [ok, setOk] = useState(false);
  useSolvedWhen(ok);
  const done = useMemo(() => () => setOk(true), []);
  return <Abc step={step} unit={unit} onSolved={done} />;
}

// ---------------- Dialogue ----------------
const SPEAKER_COLORS = ['sp-a', 'sp-b', 'sp-c'];
let dlgRun = 0; // only the newest "Listen" keeps playing
function Dialogue({ step, unit, hk }: P<'dialogue'> & { hk?: string }) {
  const { tr, t, lang } = useI18n();
  const [src, setSrc] = useState<AudioSource | null>(null);
  useEffect(() => {
    // each line has its speaker's own recording: the dialogue is playable when any line is
    Promise.all(step.lines.map((l) => sourceFor(l.ar, l.s))).then((x) => setSrc(x.includes('file') ? 'file' : 'none'));
  }, [step]);
  const { translation } = useSettings();
  const [playing, setPlaying] = useState(-1);
  const [mode, setMode] = useState<'off' | 'on' | 'held'>('off');
  const now = useRef(mode);
  now.current = mode;
  const myRun = useRef(0);
  const speakers = useMemo(() => [...new Set(step.lines.map((l) => l.s))], [step.lines]);
  const stop = useRef(false);
  useEffect(() => () => {
    stop.current = true;
    stopAudio();
  }, []);
  // in a live lesson «Listen», «Pause» and a tapped line run on the other screens too
  const fireAll = useSyncedEvent<{ pause?: boolean; i: number }>(`dlg:${hk ?? ''}:all`, ({ pause, i }) => {
    if (pause) {
      if (now.current !== 'on') return;
      pauseAudio();
      setMode('held');
    } else if (now.current === 'held') {
      setMode('on');
      resumeAudio();
    } else playAll(i);
  });
  const fireLine = useSyncedEvent<number>(`dlg:${hk ?? ''}:line`, (i) => {
    ++dlgRun;
    setPlaying(-1);
    setMode('off');
    play(step.lines[i].ar, 1, step.lines[i].s);
  });
  async function playAll(from: number) {
    stop.current = false;
    const run = (myRun.current = ++dlgRun);
    setMode('on');
    let whole = from === 0;
    for (let i = from; i < step.lines.length; i++) {
      setPlaying(i);
      const heardIt = await playLine(step.lines[i].ar, step.lines[i].s);
      if (heardIt && !stop.current && run === dlgRun) continue;
      whole = false;
      break;
    }
    if (stop.current || myRun.current !== run) return;
    setPlaying(-1);
    setMode('off');
    // played to the end: counts for the homework "listen 3 times"
    if (hk && whole) countListen(hk);
  }
  const heard = useProgress().listen?.[hk ?? ''] ?? 0;
  const solve = useContext(SolveCtx);
  useEffect(() => {
    if (src === 'none' && hk) solve?.(`d${hk.slice(hk.lastIndexOf('#') + 1)}`);
  }, [src, hk, solve]);
  return (
    <div className="dialogue">
      <div className="dside">
      <Pic unit={unit} img={step.img} className="hero" />
      <div className="dbar">
        {src === 'none' ? (
          <span className="badge">{t('audioSoon')}</span>
        ) : (
          <button className="btn" onClick={() => fireAll({ pause: mode === 'on', i: Math.max(0, playing) })}>
            <Icon name={mode === 'on' ? 'pause' : 'play'} /> {t(mode === 'on' ? 'pause' : 'listen')}
            {hk && heard > 0 && <span className="heard">×{heard}</span>}
          </button>
        )}
        {lang !== 'ar' && (
          <button className="btn ghost" aria-pressed={translation} onClick={() => setSetting('translation', !translation)}>
            {t(translation ? 'trOff' : 'trOn')}
          </button>
        )}
      </div>
      </div>
      <ol className="lines">
        {step.lines.map((l, i) => (
          <li
            key={i}
            className={`line ${SPEAKER_COLORS[speakers.indexOf(l.s) % 3]} ${playing === i ? 'now' : ''}`}
            onClick={() => fireLine(i)}
          >
            <div className="who">
              <Ar>{l.s}</Ar>
            </div>
            <div className="say">
              <Ar>{l.ar}</Ar>
              {translation && tr(l.tr) && <div className="trans">{tr(l.tr)}</div>}
            </div>
          </li>
        ))}
      </ol>
    </div>
  );
}

// ---------------- Vocabulary cards ----------------
function Vocab({ step, unit, lesson }: P<'vocab'> & { lesson: number }) {
  // the lesson's words in the same three modes as the Words page; results count for homework
  const list = useMemo(() => step.items.map((w) => ({ ar: w.ar, tr: { en: w.tr?.en, ru: w.tr?.ru }, unit })), [step.items, unit]);
  return <WordModes list={list} scoreKey={`${unit}/${lesson}`} inLesson />;
}

// ---------------- Multiple choice (text, pictures or audio prompt) ----------------
function ChoiceOne({ item, unit, n, onSolved }: { item: ChoiceItem; unit: string; n: number; onSolved: (n: number) => void }) {
  const { t } = useI18n();
  const [picked, setPicked] = useSynced<number | null>(`ch${n}`, null);
  const [reveal, setReveal] = useSynced(`chr${n}`, false);
  const solved = picked === item.a;
  useEffect(() => {
    if (solved) onSolved(n);
  }, [solved, n, onSolved]);
  const audio = item.say ?? (item.hideText ? item.q : undefined);
  const imgs = item.opts.some((o) => o.img);
  return (
    <div className={`choice ${solved ? 'solved' : ''}`}>
      <div className="choice-q">
        <span className="num">{n}</span>
        {audio && <Play text={audio} label />}
        {item.img && <Pic unit={unit} img={item.img} className="q-pic" />}
        {item.q && (!item.hideText || solved) && <Ar>{item.q}</Ar>}
        {item.say && !item.q && !reveal && (
          <button className="icon-btn" onClick={() => setReveal(true)} title={t('showText')} aria-label={t('showText')}>
            <Icon name="eye" />
          </button>
        )}
      </div>
      {item.say && !item.q && (reveal || solved) && (
        <div className="said">
          <Ar>{item.say}</Ar>
        </div>
      )}
      <div className={imgs ? 'opts opts-img' : 'opts'}>
        {item.opts.map((o, i) => (
          <button
            key={i}
            className={`opt ${picked === i ? (i === item.a ? 'right' : 'wrong') : ''} ${solved && i === item.a ? 'right' : ''}`}
            onClick={() => setPicked(i)}
          >
            {o.img && <Pic unit={unit} img={o.img} />}
            {o.ar && <Ar>{o.ar}</Ar>}
          </button>
        ))}
      </div>
      <div className={`feedback ${solved ? 'ok' : 'no'}`} aria-live="polite">{picked === null ? '' : solved ? t('correct') : t('wrong')}</div>
    </div>
  );
}
function Choice({ step, unit }: P<'choice'>) {
  const [ok, setOk] = useState<number[]>([]);
  const onSolved = useMemo(() => (n: number) => setOk((o) => (o.includes(n) ? o : [...o, n])), []);
  useSolvedWhen(ok.length >= step.items.length);
  return (
    <div className="stack">
      {step.img && <Pic unit={unit} img={step.img} className="q-pic" />}
      {step.text && (
        <div className="card read-text">
          <Play text={step.text} small />
          <Ar>{step.text}</Ar>
        </div>
      )}
      <div className="same">
        {step.items.map((it, i) => (
          <ChoiceOne key={i} item={it} unit={unit} n={i + 1} onSolved={onSolved} />
        ))}
      </div>
    </div>
  );
}

// ---------------- Matching ----------------
function Match({ step, unit }: P<'match'>) {
  const { t } = useI18n();
  const seed = step.pairs.map((p) => p.ar).join();
  const left = useMemo(() => shuffled(step.pairs.map((_, i) => i), seed + 'L'), [seed]);
  const right = useMemo(() => shuffled(step.pairs.map((_, i) => i), seed + 'R'), [seed]);
  const [sel, setSel] = useSynced<number | null>('msel', null);
  const [rsel, setRsel] = useSynced<number | null>('mrsel', null); // a pair may be started from the right side too
  const [done, setDone] = useSynced<number[]>('mdone', []);
  const [bad, setBad] = useState<number | null>(null);
  useSolvedWhen(done.length === step.pairs.length);
  const fireBad = useSyncedEvent<number>('mbad', (i) => {
    navigator.vibrate?.([18, 40, 18]);
    setBad(i);
    setTimeout(() => setBad(null), 500);
  });
  function check(l: number, r: number) {
    if (l === r) {
      navigator.vibrate?.(8);
      setDone([...done, r]);
      say(step.pairs[r].ar);
    } else fireBad(r);
    setSel(null);
    setRsel(null);
  }
  function pickLeft(i: number) {
    if (done.includes(i)) return;
    if (rsel !== null) check(i, rsel);
    else setSel(sel === i ? null : i);
  }
  function pickRight(i: number) {
    if (done.includes(i)) return;
    if (sel !== null) check(sel, i);
    else setRsel(rsel === i ? null : i);
  }
  return (
    <div>
      <p className="hint">{t('tapPair')}</p>
      {/* one grid, row by row, so every card in a row (and every row) has the same height */}
      <div className={`match ${step.pairs.some((p) => p.img) ? 'match-img' : ''}`}>
        {left.map((li, k) => {
          const ri = right[k];
          return (
            <Fragment key={k}>
              <button
                className={`m-item ${sel === li ? 'sel' : ''} ${done.includes(li) ? 'done c' + (done.indexOf(li) % 6) : ''}`}
                onClick={() => pickLeft(li)}
                aria-pressed={sel === li}
              >
                {done.includes(li) && <span className="m-num">{done.indexOf(li) + 1}</span>}
                {sel === li && <span className="m-num m-pick">✓</span>}
                <Ar>{step.pairs[li].ar}</Ar>
              </button>
              <button
                className={`m-item ${step.pairs[ri].img ? 'm-img' : ''} ${done.includes(ri) ? 'done c' + (done.indexOf(ri) % 6) : ''} ${rsel === ri ? 'sel' : ''} ${bad === ri ? 'shake' : ''}`}
                onClick={() => pickRight(ri)}
                aria-pressed={rsel === ri}
              >
                {done.includes(ri) && <span className="m-num">{done.indexOf(ri) + 1}</span>}
                {rsel === ri && <span className="m-num m-pick">✓</span>}
                {step.pairs[ri].img ? (
                  <Pic unit={unit} img={step.pairs[ri].img} />
                ) : step.pairs[ri].bt ? (
                  <span className="m-tr">{step.pairs[ri].bt!.ru}</span>
                ) : (
                  <Ar>{step.pairs[ri].b ?? ''}</Ar>
                )}
              </button>
            </Fragment>
          );
        })}
      </div>
      {done.length === step.pairs.length && <div className="feedback ok">{t('done')}</div>}
    </div>
  );
}

// ---------------- Put in order ----------------
function Order({ step, unit }: P<'order'>) {
  const { t } = useI18n();
  const pool = useMemo(() => step.start ?? shuffled(step.items, step.items.join()), [step]);
  const [got, setGot] = useSynced<number[]>('ogot', []);
  const [bad, setBad] = useState<number | null>(null);
  useSolvedWhen(got.length === step.items.length);
  const fireBad = useSyncedEvent<number>('obad', (i) => {
    setBad(i);
    setTimeout(() => setBad(null), 500);
  });
  function tap(i: number) {
    if (got.includes(i)) return;
    if (pool[i] === step.items[got.length]) {
      setGot([...got, i]);
      say(pool[i]);
    } else fireBad(i);
  }
  return (
    <div>
      {step.img && <Pic unit={unit} img={step.img} className="q-pic" />}
      <p className="hint">{t('tapOrder')}</p>
      <div className="tiles">
        {pool.map((x, i) => (
          <button key={i} className={`tile ${got.includes(i) ? 'used' : ''} ${bad === i ? 'shake' : ''}`} onClick={() => tap(i)}>
            <Ar>{x}</Ar>
          </button>
        ))}
      </div>
      <div className="tiles slots">
        {step.items.map((x, i) => (
          <span key={i} className={`tile slot ${i < got.length ? 'filled' : ''}`}>
            {i < got.length ? <Ar>{x}</Ar> : ''}
          </span>
        ))}
      </div>
      {got.length === step.items.length && <div className="feedback ok">{t('done')}</div>}
    </div>
  );
}

// ---------------- Speaking / sentence drill: cue → say it → reveal model ----------------
function Drill({ step, unit }: P<'drill'>) {
  const { t } = useI18n();
  const [open, setOpen] = useSynced<Record<number, boolean>>('dopen', {});
  return (
    <div className="stack">
      <div className="example">
        <span className="tag">{t('example')}</span>
        {step.example.map((l, i) => (
          <div key={i} className="ex-line" onClick={() => say(l)}>
            <Ar>{l}</Ar>
          </div>
        ))}
      </div>
      <p className="hint">{t('sayFirst')}</p>
      <div className="grid drills">
        {step.items.map((it, i) => (
          <div key={i} className={`card drill ${open[i] ? 'open' : ''}`}>
            {it.img && <Pic unit={unit} img={it.img} />}
            {it.cue && <Ar className="cue">{it.cue}</Ar>}
            {open[i] ? (
              <div className="model">
                {it.model.map((m, j) => (
                  <div key={j} className="model-line">
                    <Ar>{m}</Ar> <Play text={m} small />
                  </div>
                ))}
              </div>
            ) : (
              <button className="btn small" onClick={() => setOpen({ ...open, [i]: true })}>
                {t('show')}
              </button>
            )}
          </div>
        ))}
      </div>
    </div>
  );
}

// ---------------- Grammar summary table ----------------
function Table({ step }: P<'table'>) {
  return (
    <div className="gtable">
      {step.rows.map((row, i) => (
        <div key={i} className="grow">
          {row.map((cell, j) => (
            <div key={j} className={`gcell ${cell.length === 1 ? 'single' : ''}`}>
              {cell.map((l, k) => (
                <div key={k} onClick={() => say(l)}>
                  <Ar>{l}</Ar>
                </div>
              ))}
            </div>
          ))}
        </div>
      ))}
    </div>
  );
}

// ---------------- Sound contrast (minimal pairs) ----------------
function Sounds({ step }: P<'sounds'>) {
  return (
    <div className="stack">
      {step.pairs.map((p, i) => (
        <div key={i} className="sounds">
          <div className="sounds-head">
            <Ar big>{p.a}</Ar>
            <Ar big>{p.b}</Ar>
          </div>
          {p.words.map(([a, b], j) => (
            <div key={j} className="sounds-row">
              <button className="chip" onClick={() => say(a)}>
                <Ar>{a}</Ar>
              </button>
              <button className="chip alt" onClick={() => say(b)}>
                <Ar>{b}</Ar>
              </button>
            </div>
          ))}
        </div>
      ))}
    </div>
  );
}

// ---------------- Listen and repeat (words, sentences, verses) ----------------
function Repeat({ step, unit }: P<'repeat'>) {
  const { tr } = useI18n();
  const { translation } = useSettings();
  const imgs = step.items.some((x) => x.img);
  return (
    <div className={imgs ? 'grid cards' : 'stack'}>
      {step.items.map((x, i) =>
        imgs ? (
          <button key={i} className="card word" onClick={() => say(x.ar)}>
            <Pic unit={unit} img={x.img} />
            <Ar>{x.ar}</Ar>
          </button>
        ) : (
          <div key={i} className="rep" onClick={() => say(x.ar)}>
            <Play text={x.ar} small />
            <div>
              <Ar big={step.big}>{x.ar}</Ar>
              {x.ref && <div className="ref">{x.ref}</div>}
              {translation && tr(x.tr) && <div className="trans">{tr(x.tr)}</div>}
            </div>
          </div>
        ),
      )}
    </div>
  );
}

// ---------------- Answer the question (open, self-checked) ----------------
function Answer({ step, unit }: P<'answer'>) {
  const { t } = useI18n();
  const [open, setOpen] = useSynced<Record<number, boolean>>('aopen', {});
  return (
    <div className="stack">
      {step.img && <Pic unit={unit} img={step.img} className="q-pic" />}
      {step.text && (
        <div className="card read-text">
          <Play text={step.text} small />
          <Ar>{step.text}</Ar>
        </div>
      )}
      {step.items.map((x, i) => (
        <div key={i} className="qa">
          <div className="qa-q">
            <span className="num">{i + 1}</span>
            <Play text={x.q} small />
            <Ar>{x.q}</Ar>
          </div>
          {open[i] ? (
            <div className="qa-a" onClick={() => say(x.a)}>
              <Ar>{x.a}</Ar>
            </div>
          ) : (
            <button className="btn small ghost" onClick={() => setOpen({ ...open, [i]: true })}>
              {t('show')}
            </button>
          )}
        </div>
      ))}
    </div>
  );
}

// ---------------- Letter presentation ----------------
function Letters({ step }: P<'letters'>) {
  return (
    <div className="stack">
      {step.groups.map((g, i) => (
        <div key={i} className="letter">
          <button className="letter-big" onClick={() => say(g.letter)}>
            <Ar big>{g.letter}</Ar>
          </button>
          <div className="forms">
            {g.forms.map((f, j) => (
              <span key={j} className="form">
                <Ar>{f}</Ar>
              </span>
            ))}
          </div>
          <div className="lwords">
            {g.words.map((w, j) => (
              <button key={j} className="chip" onClick={() => say(w)}>
                <Ar>{w}</Ar>
              </button>
            ))}
          </div>
        </div>
      ))}
    </div>
  );
}

// ---------------- Trace with a finger ----------------
function TraceOne({ text, hand }: { text: string; hand?: 'ruqaa' }) {
  const { t } = useI18n();
  const ref = useRef<HTMLCanvasElement>(null);
  const cur = useRef<number[] | null>(null);
  // lines as shares of the canvas (0–1): in a live lesson the other screen shows them too
  const [lines, setLines] = useSynced<number[][]>(`tr:${text}`, []);
  const plain = stripMarks(text);
  const face = hand === 'ruqaa' ? '700 SIZE "Aref Ruqaa", serif' : 'SIZE "Noto Naskh Arabic", serif';
  function setup() {
    const c = ref.current!;
    const r = c.getBoundingClientRect();
    const dpr = window.devicePixelRatio || 1;
    c.width = r.width * dpr;
    c.height = r.height * dpr;
    const g = c.getContext('2d')!;
    g.scale(dpr, dpr);
    g.clearRect(0, 0, r.width, r.height);
    const css = getComputedStyle(document.documentElement);
    g.fillStyle = css.getPropertyValue('--line').trim() || '#d9d2c5';
    const size = Math.min(r.height * 0.62, (r.width * 1.6) / Math.max(plain.length, 1));
    g.font = face.replace('SIZE', `${size}px`);
    g.textAlign = 'center';
    g.textBaseline = 'middle';
    g.direction = 'rtl';
    const m = g.measureText(plain);
    // ruq'ah letters hang far below the line: centre what is really drawn
    const dy = hand ? (m.actualBoundingBoxAscent - m.actualBoundingBoxDescent) / 2 : 0;
    g.fillText(plain, r.width / 2, r.height / 2 + dy);
    g.strokeStyle = css.getPropertyValue('--accent').trim() || '#C9982E';
    g.lineWidth = Math.max(6, size / 14);
    g.lineCap = 'round';
    g.lineJoin = 'round';
    for (const l of lines) {
      g.beginPath();
      for (let i = 0; i < l.length; i += 2) g[i ? 'lineTo' : 'moveTo'](l[i] * r.width, l[i + 1] * r.height);
      g.stroke();
    }
  }
  useEffect(() => {
    if (!cur.current) setup();
    // draw again once the Arabic font is ready (canvas does not wait for web fonts)
    document.fonts?.load(face.replace('SIZE', '40px'), plain).then(() => cur.current || setup()).catch(() => {});
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [plain, lines]);
  const pos = (e: React.PointerEvent) => {
    const r = ref.current!.getBoundingClientRect();
    return [e.clientX - r.left, e.clientY - r.top] as const;
  };
  const share = ([x, y]: readonly [number, number]) => {
    const r = ref.current!.getBoundingClientRect();
    return [Math.round((x / r.width) * 1000) / 1000, Math.round((y / r.height) * 1000) / 1000];
  };
  const end = () => {
    if (!cur.current) return;
    const l = cur.current;
    cur.current = null;
    setLines((a) => [...a, l]);
  };
  return (
    <div className="trace">
      <canvas
        ref={ref}
        onPointerDown={(e) => {
          cur.current = share(pos(e));
          ref.current!.setPointerCapture(e.pointerId);
          const g = ref.current!.getContext('2d')!;
          g.beginPath();
          g.moveTo(...pos(e));
        }}
        onPointerMove={(e) => {
          if (!cur.current) return;
          cur.current.push(...share(pos(e)));
          const g = ref.current!.getContext('2d')!;
          g.lineTo(...pos(e));
          g.stroke();
        }}
        onPointerUp={end}
        onPointerCancel={end}
      />
      <div className="trace-bar">
        <Play text={text} small />
        <Ar className={hand}>{text}</Ar>
        <button className="btn small ghost" onClick={() => setLines([])}>
          {t('clear')}
        </button>
      </div>
    </div>
  );
}
function Trace({ step }: P<'trace'>) {
  const { t } = useI18n();
  const [i, setI] = useSynced('trace', 0);
  return (
    <div>
      <p className="hint">{t('draw')}</p>
      <div className="tiles">
        {step.items.map((x, j) => (
          <button key={j} className={`tile ${i === j ? 'sel' : ''}`} onClick={() => setI(j)}>
            <Ar className={step.hand}>{x}</Ar>
          </button>
        ))}
      </div>
      <TraceOne key={i} text={step.items[i]} hand={step.hand} />
    </div>
  );
}

// ---------------- Pick in each group (odd one out / matching word / circle the letter) ----------------
function Pick({ step }: P<'pick'>) {
  const { t } = useI18n();
  const [picked, setPicked] = useSynced<Record<number, number[]>>('pick', {});
  useSolvedWhen(step.items.every((g, i) => g.a.every((a) => (picked[i] ?? []).includes(a)) && (picked[i] ?? []).every((j) => g.a.includes(j))));
  return (
    <div className="stack">
      {step.items.map((g, i) => {
        const mine = picked[i] ?? [];
        const ok = g.a.every((a) => mine.includes(a)) && mine.every((j) => g.a.includes(j));
        return (
          <div key={i} className={`pick ${ok ? 'solved' : ''}`}>
            <span className="num">{i + 1}</span>
            {g.q && (
              <span className="pick-q">
                <Ar>{g.q}</Ar>
              </span>
            )}
            <div className="tiles">
              {g.opts.map((o, j) => {
                const on = mine.includes(j);
                return (
                  <button
                    key={j}
                    className={`tile ${on ? (g.a.includes(j) ? 'right' : 'wrong') : ''}`}
                    onClick={() => setPicked({ ...picked, [i]: on ? mine.filter((x) => x !== j) : [...mine, j] })}
                  >
                    <Ar>{o}</Ar>
                  </button>
                );
              })}
            </div>
            {ok && <span className="tick"><Icon name="check" /></span>}
          </div>
        );
      })}
      {Object.keys(picked).length === step.items.length &&
        step.items.every((g, i) => g.a.every((a) => (picked[i] ?? []).includes(a)) && (picked[i] ?? []).every((j) => g.a.includes(j))) && (
          <div className="feedback ok">{t('done')}</div>
        )}
    </div>
  );
}

// ---------------- Text / extra material (Tutor area) ----------------
function TextStep({ step, unit }: P<'text'>) {
  const { tr, t } = useI18n();
  const { translation } = useSettings();
  const paras = (step.ar ?? '').split(/\n\s*\n|\n/).filter((x) => x.trim());
  const [open, setOpen] = useSynced(`txt:${(step.ar ?? '').slice(0, 24)}`, !step.listen);
  return (
    <div className="stack text-step">
      <Pic unit={unit} img={step.img} className="hero" />
      {paras.length > 0 && (
        <div className="text-ar">
          {open &&
            paras.map((p, i) => (
              <p key={i}>
                <Ar>{p}</Ar>
              </p>
            ))}
          <div className="row-center">
            <Play text={paras.join(' ')} label />
            {step.listen && (
              <button className="btn ghost" aria-expanded={open} onClick={() => setOpen(!open)}>
                <Icon name="eye" /> {t(open ? 'hideText' : 'showText')}
              </button>
            )}
          </div>
        </div>
      )}
      {open && translation && tr(step.tr) && <div className="text-tr">{tr(step.tr)}</div>}
      {step.link && (
        <a className="btn ghost block" href={step.link} target="_blank" rel="noopener">
          <Icon name="link" /> {step.linkLabel || t('openLink')}
        </a>
      )}
    </div>
  );
}

// ---------------- Placeholders ----------------
function Media({ step }: P<'media'>) {
  const { t } = useI18n();
  if (step.src)
    return step.kind === 'video' ? (
      <video className="media" src={step.src} controls playsInline />
    ) : (
      <audio className="media" src={step.src} controls />
    );
  return <div className="placeholder">{step.kind === 'video' ? t('videoSoon') : t('audioSoon')}</div>;
}

// ---------------- Homework ----------------
// Ticks are kept with the progress (so they follow the account to every device).
// A student sends the result to their tutor; a tutor sends the task with a lesson link to a student.
export type LessonCtx = { dialogues: number; dlgStep: number; vocabStep: number; videoStep?: Record<string, number>; words?: string[]; info?: LessonInfo };
const LISTEN_TIMES = 3;

function Homework({ step, where, title, ctx }: { step: Extract<Step, { t: 'homework' }>; where: string; title: string; ctx?: LessonCtx }) {
  const { t, tx } = useI18n();
  const prog = useProgress();
  const { user } = useAccount();
  const done = prog.hw[where] ?? [];
  const needed = useHwRequired();
  const staff = !!user && user.role !== 'student';
  const [card, setCard] = useState<TutorCard | null>(DEFAULT_CARD);
  // the answer window opens and closes on both screens of a live lesson
  const [writing, setWriting, both] = useSharedWindow<number>('hw:write');
  // The inbox leads to one task (?t=2): show it in the middle and mark it
  const asked = useRoute().query.get('t');
  useEffect(() => {
    if (asked !== null) document.getElementById(`hw-${asked}`)?.scrollIntoView({ block: 'center' });
  }, [asked]);
  useEffect(() => {
    let off = false;
    if (staff || !user?.tutorUid) setCard(DEFAULT_CARD);
    else tutorCard(user.tutorUid).then((c) => !off && setCard(hasContacts(c) ? c : DEFAULT_CARD));
    return () => {
      off = true;
    };
  }, [staff, user?.tutorUid]);
  const unit = where.slice(0, where.lastIndexOf('/'));
  const lessonN = Number(where.slice(where.lastIndexOf('/') + 1));
  const items = step.items.map((it, i) => ({ it, i, kind: hwKind(it) })).filter((x) => x.kind !== 'voice');
  // videos the tutor added to the lesson: ticked by themselves at 90% watched
  const videos = useLessonVideos(where.slice(0, where.lastIndexOf('/')), Number(where.slice(where.lastIndexOf('/') + 1))) ?? [];
  const watched = useWatched();
  const vw = (id: string) => watched[id] ?? 0;
  const D = ctx?.dialogues ?? 0;
  const heard = (k: number) => prog.listen?.[`${where}#${k}`] ?? 0;
  const ws = { ...prog.words?.[`unit:${unit}`] };
  for (const m of ['speed', 'type'] as const) ws[m] = Math.max(ws[m] ?? 0, prog.words?.[where]?.[m] ?? 0) || undefined;
  const text = (i: number) => prog.texts?.[`${where}#${i}`] ?? '';
  // what a written answer still lacks ('' = accepted)
  const missing = (i: number, v = text(i)) => {
    const m = writeMissing(v, writeRule(step.items[i], ctx?.info), ctx?.words ?? []);
    return m.map((x) => t(`wNeed_${x.need}` as 'wNeed_arabic').replace('{n}', String(x.n ?? '')).replace('{x}', x.x ?? '')).join(' ');
  };
  // items the app checks itself: null = an ordinary tick
  const auto = (kind: string | undefined, i: number): boolean | null =>
    kind === 'listen' && D > 0
      ? Array.from({ length: D }, (_, k) => heard(k)).every((h) => h >= LISTEN_TIMES)
      : kind === 'words'
        ? (ws.speed ?? 0) >= 80 || (ws.type ?? 0) >= 60
        : kind === 'write'
          ? text(i).trim().length > 0 && !missing(i)
          : null;
  const autoKey = items.map(({ kind, i }) => `${i}:${auto(kind, i)}`).join();
  useEffect(() => {
    if (staff) return;
    let next = [...done];
    for (const { kind, i } of items) {
      const a = auto(kind, i);
      if (a === true && !next.includes(i)) next.push(i);
      // an old answer that doesn't pass today's check loses its tick; the text stays, and a passed
      // lesson stays passed (progress.done is never taken back)
      if (a === false && next.includes(i)) next = next.filter((x) => x !== i);
    }
    if (next.length !== done.length || next.some((x) => !done.includes(x))) setHw(where, next);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [autoKey, staff, done.join()]); // done: another device's old tick can come back with the sync
  const toggle = (i: number) => setHw(where, done.includes(i) ? done.filter((x) => x !== i) : [...done, i]);
  const toStep = (s: number) => s >= 0 && go(`/lesson/${unit}/${lessonN}?s=${s}`, true);
  const open = (kind: string | undefined, i: number) => {
    if (kind === 'listen' && ctx && ctx.dlgStep >= 0) return toStep(ctx.dlgStep);
    if (kind === 'words') {
      if (ctx && ctx.vocabStep >= 0) return toStep(ctx.vocabStep);
      return go('/words/' + unit);
    }
    if (kind === 'write') return setWriting(i);
    toggle(i);
  };
  const a = useA();
  const [sending, setSending] = useState(false);
  const [sentOk, setSentOk] = useState(false);
  const sendInApp = async () => {
    if (!user?.tutorUid) return;
    setSending(true);
    try {
      await (await backend()).sendSubmission({
        tutorUid: user.tutorUid,
        studentUid: user.uid,
        studentName: user.name,
        unit,
        lesson: lessonN,
        title: title.slice(0, 200),
        items: items.map(({ it, i, kind }): Submission['items'][number] => ({
          text: tx(it),
          i,
          done: done.includes(i),
          ...(kind === 'listen' && D > 0 ? { heard: Array.from({ length: D }, (_, k) => Math.min(heard(k), LISTEN_TIMES)) } : {}),
          ...(kind === 'words' ? { ws: { speed: ws.speed ?? 0, type: ws.type ?? 0 } } : {}),
          ...(kind === 'listen' && D > 0 ? { note: Array.from({ length: D }, (_, k) => `${t('dlgN')} ${k + 1}: ${Math.min(heard(k), LISTEN_TIMES)}/${LISTEN_TIMES}`).join(', ') } : {}),
          ...(kind === 'words' ? { note: `${t('wSpeed')} ${ws.speed ?? 0}%, ${t('wType')} ${ws.type ?? 0}%` } : {}),
          ...(text(i).trim() ? { written: text(i).trim().slice(0, 3000) } : {}),
        })).concat(videos.map((v) => ({ text: a('vWatch').replace('{t}', v.title), done: vw(v.id) >= WATCHED_OK, note: `${vw(v.id)}%`, vt: v.title, pct: vw(v.id) }))),
      });
      setSentOk(true);
    } catch {
      setSentOk(false);
    } finally {
      setSending(false);
    }
  };
  const head = `${t('homework')} · ${title}`;
  const lines = items.map(({ it, i }) => {
    const w = text(i).trim();
    return `${staff ? `${i + 1}.` : done.includes(i) ? '✓' : '○'} ${tx(it)}${!staff && w ? `\n   ✎ ${w.replace(/\n/g, '\n     ')}` : ''}`;
  }).concat(videos.map((v, k) => `${staff ? `${items.length + k + 1}.` : vw(v.id) >= WATCHED_OK ? '✓' : '○'} ${a('vWatch').replace('{t}', v.title)}${staff ? '' : ` (${vw(v.id)}%)`}`));
  const msg = staff
    ? `${head}\n${lines.join('\n')}\n\n${t('hwOpen')}:`
    : `${head}\n${lines.join('\n')}\n${t('hwDone')}: ${items.filter((x) => done.includes(x.i)).length}/${items.length}${user ? `\n${user.name}` : ''}`;
  return (
    <div className="stack">
      <p className="hint">{t('homeworkHint')}</p>
      {!staff && needed && <p className="hw-need"><span className="st-tag on">{t('hwNeeded')}</span></p>}
      <ul className="hw-list">
        {items.map(({ it, i, kind }) => {
          const a = auto(kind, i);
          const on = done.includes(i);
          return (
            <li key={i} id={`hw-${i}`} className={`hw-li ${asked === String(i) ? 'asked' : ''}`}>
              <div className={`hw-item ${on ? 'on' : ''} ${a !== null ? 'auto' : ''}`}>
                <button
                  className="hw-box"
                  onClick={() => (a === null ? toggle(i) : open(kind, i))}
                  aria-pressed={on}
                  aria-label={a === null ? t('hwTick') : t('hwAutoTick')}
                  title={a === null ? t('hwTick') : t('hwAutoTick')}
                >
                  {on ? <Icon name="check" /> : a !== null ? <Icon name="lock" /> : null}
                </button>
                <button className="hw-text" onClick={() => open(kind, i)}>
                  <span>{tx(it)}</span>
                  {kind === 'listen' && D > 0 && (
                    <span className="hw-meter">
                      {Array.from({ length: D }, (_, k) => (
                        <span key={k} className={heard(k) >= LISTEN_TIMES ? 'ok' : ''}>
                          {t('dlgN')} {k + 1}: {Math.min(heard(k), LISTEN_TIMES)}/{LISTEN_TIMES}
                        </span>
                      ))}
                    </span>
                  )}
                  {kind === 'words' && (
                    <span className="hw-meter">
                      <span className={(ws.speed ?? 0) >= 80 ? 'ok' : ''}>
                        {t('wSpeed')}: {ws.speed != null ? `${ws.speed}%` : '—'} / 80%
                      </span>
                      <span className={(ws.type ?? 0) >= 60 ? 'ok' : ''}>
                        {t('wType')}: {ws.type != null ? `${ws.type}%` : '—'} / 60%
                      </span>
                    </span>
                  )}
                  {kind === 'write' && text(i).trim() && <span className="hw-written">✎ {text(i).trim()}</span>}
                  {kind === 'write' && !staff && text(i).trim() && missing(i) && <span className="hw-miss">{missing(i)}</span>}
                  {a !== null && <span className="hw-go">{kind === 'write' ? t('hwWrite') : t('hwOpenIt')} →</span>}
                </button>
              </div>
            </li>
          );
        })}
        {videos.map((v) => {
          const on = vw(v.id) >= WATCHED_OK;
          const to = ctx?.videoStep?.[v.id] ?? -1;
          return (
            <li key={v.id} className="hw-li">
              <div className={`hw-item auto ${on && !staff ? 'on' : ''}`}>
                <button className="hw-box" onClick={() => toStep(to)} aria-label={t('hwAutoTick')} title={t('hwAutoTick')}>
                  {on && !staff ? <Icon name="check" /> : <Icon name="lock" />}
                </button>
                <button className="hw-text" onClick={() => toStep(to)}>
                  <span>{a('vWatch').replace('{t}', v.title)}</span>
                  {!staff && (
                    <span className="hw-meter">
                      <span className={on ? 'ok' : ''}>
                        {a('vWatchedPct')} {vw(v.id)}% / {WATCHED_OK}%
                      </span>
                    </span>
                  )}
                  <span className="hw-go">{t('hwOpenIt')} →</span>
                </button>
              </div>
            </li>
          );
        })}
      </ul>
      {writing !== null && (
        <WriteSheet
          title={tx(step.items[writing])}
          key={writing}
          // one text for both: the student's. It is kept on the student's side only
          value={both === 'tutor' ? '' : text(writing)}
          onChange={(v) => both !== 'tutor' && setText(`${where}#${writing}`, v)}
          onClose={() => setWriting(null)}
          check={staff && !both ? undefined : (v) => missing(writing, v)}
          share={both ? { key: `hw:text:${writing}`, owner: both === 'student' } : undefined}
        />
      )}
      <div className="hw-send">
        {staff ? (
          user && (
            <AssignBox
              unit={where.slice(0, where.lastIndexOf('/'))}
              lesson={Number(where.slice(where.lastIndexOf('/') + 1))}
              step={Number(new URLSearchParams(location.hash.split('?')[1] ?? '').get('s')) || 0}
              title={title}
              items={step.items}
            />
          )
        ) : (
          <>
            {user?.tutorUid ? (
              <>
                <button className="btn block" disabled={sending} onClick={sendInApp}>
                  <Icon name="send" /> {a('sendInApp')}
                </button>
                {sentOk && <p className="form-ok">✓ {a('sentOk')}</p>}
                <ShareMenu label={a('otherWays')} subject={head} text={msg} to={card} />
              </>
            ) : (
              <>
                {!hasContacts(card) && <span className="muted small">{t('noContacts')}</span>}
                <ShareMenu label={t('sendTutor')} subject={head} text={msg} to={card} />
              </>
            )}
          </>
        )}
      </div>
    </div>
  );
}

function DlgPart({ step, unit, hk, k }: P<'dialogue'> & { hk: string; k: number }) {
  const { tr } = useI18n();
  const { translation } = useSettings();
  return (
    <section className="dlg-part" id={`dlg-${k}`}>
      {step.title.ar && <Ar className="step-title">{step.title.ar}</Ar>}
      {translation && tr(step.title) && <div className="subtitle">{tr(step.title)}</div>}
      <Dialogue step={step} unit={unit} hk={hk} />
    </section>
  );
}

export function StepView({ step, unit, lesson, title = '', ctx }: { step: Step; unit: string; lesson?: number; title?: string; ctx?: LessonCtx }) {
  switch (step.t) {
    case 'homework':
      return <Homework step={step} where={`${unit}/${lesson ?? 0}`} title={title} ctx={ctx} />;
    case 'abc':
      return <AbcStep step={step} unit={unit} />;
    case 'dialogue':
      return <Dialogue step={step} unit={unit} hk={`${unit}/${lesson ?? 0}#0`} />;
    case 'dialogues':
      return (
        <div className="dialogues">
          {step.items.map((d, k) => (
            <DlgPart key={k} step={d} unit={unit} hk={`${unit}/${lesson ?? 0}#${k}`} k={k} />
          ))}
        </div>
      );
    case 'files':
      return <Files unit={unit} lesson={lesson ?? 0} />;
    case 'video':
      return <VideoStep v={step.vid} unit={unit} lesson={lesson ?? 0} />;
    case 'vblock':
      return <VideoRef id={step.vid} unit={unit} lesson={lesson ?? 0} />;
    case 'vocab':
      return <Vocab step={step} unit={unit} lesson={lesson ?? 0} />;
    case 'choice':
      return <Choice step={step} unit={unit} />;
    case 'match':
      return <Match step={step} unit={unit} />;
    case 'order':
      return <Order step={step} unit={unit} />;
    case 'drill':
      return <Drill step={step} unit={unit} />;
    case 'table':
      return <Table step={step} unit={unit} />;
    case 'sounds':
      return <Sounds step={step} unit={unit} />;
    case 'repeat':
      return <Repeat step={step} unit={unit} />;
    case 'answer':
      return <Answer step={step} unit={unit} />;
    case 'letters':
      return <Letters step={step} unit={unit} />;
    case 'trace':
      return <Trace step={step} unit={unit} />;
    case 'pick':
      return <Pick step={step} unit={unit} />;
    case 'media':
      return <Media step={step} unit={unit} />;
    case 'text':
      return <TextStep step={step} unit={unit} />;
    default:
      return null;
  }
}

/** A «Видео» block placed in the lesson: the video is kept in videos/{id} (who may see it is checked there). */
function VideoRef({ id, unit, lesson }: { id: string; unit: string; lesson: number }) {
  const v = useVideo(id);
  const a = useA();
  if (v === undefined) return <div className="loading" />;
  if (!v) return <p className="muted">{a('vGone')}</p>;
  return <VideoStep v={v} unit={unit} lesson={lesson} />;
}
