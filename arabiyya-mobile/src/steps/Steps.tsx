// One renderer per step type. Every step is usable alone (self-study) and on a shared screen (live class).
import { Fragment, useEffect, useMemo, useRef, useState } from 'react';
import type { ChoiceItem, Step } from '../types';
import { Ar, Icon, Pic, Play } from '../components/ui';
import { useI18n } from '../i18n';
import { setHw, useProgress, useSettings } from '../store';
import { DEFAULT_CARD, hasContacts, tutorCard, useAccount, type TutorCard } from '../backend';
import { ShareMenu } from '../components/ShareMenu';
import { AssignBox } from '../components/Assign';
import { play, sourceFor, stopAudio, type AudioSource } from '../audio';
import { stripMarks } from '../script';
import { formKey, loadForms } from '../content';
import { go } from '../router';

type P<T extends Step['t']> = { step: Extract<Step, { t: T }>; unit: string };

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

// ---------------- Dialogue ----------------
const SPEAKER_COLORS = ['sp-a', 'sp-b', 'sp-c'];
function Dialogue({ step, unit }: P<'dialogue'>) {
  const { tr, t } = useI18n();
  const [src, setSrc] = useState<AudioSource | null>(null);
  useEffect(() => {
    // each line has its speaker's own recording: the dialogue is playable when any line is
    Promise.all(step.lines.map((l) => sourceFor(l.ar, l.s))).then((x) => setSrc(x.includes('file') ? 'file' : 'none'));
  }, [step]);
  const { translation } = useSettings();
  const [playing, setPlaying] = useState(-1);
  const speakers = useMemo(() => [...new Set(step.lines.map((l) => l.s))], [step.lines]);
  const stop = useRef(false);
  useEffect(() => () => {
    stop.current = true;
    stopAudio();
  }, []);
  async function playAll() {
    stop.current = false;
    for (let i = 0; i < step.lines.length && !stop.current; i++) {
      setPlaying(i);
      await play(step.lines[i].ar, 1, step.lines[i].s);
    }
    setPlaying(-1);
  }
  return (
    <div className="dialogue">
      <Pic unit={unit} img={step.img} className="hero" />
      <div className="row-center">
        {src === 'none' ? (
          <span className="badge">{t('audioSoon')}</span>
        ) : (
          <button className="btn ghost" onClick={playAll}>
            <Icon name="play" /> {t('listen')}
            {src === 'synth' && <span className="synth">{t('synth')}</span>}
          </button>
        )}
      </div>
      <ol className="lines">
        {step.lines.map((l, i) => (
          <li
            key={i}
            className={`line ${SPEAKER_COLORS[speakers.indexOf(l.s) % 3]} ${playing === i ? 'now' : ''}`}
            onClick={() => play(l.ar, 1, l.s)}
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
function Vocab({ step, unit }: P<'vocab'>) {
  const { tr, t } = useI18n();
  const { translation } = useSettings();
  const [forms, setForms] = useState<Map<string, string>>();
  useEffect(() => {
    loadForms().then((items) => setForms(new Map(items.flatMap((x) => x.keys.map((k) => [k, x.id] as [string, string])))));
  }, []);
  return (
    <div className="grid cards">
      {step.items.map((w, i) => {
        const fid = forms?.get(formKey(w.ar));
        return (
          <div key={i} className="card word" role="button" tabIndex={0} onClick={() => play(w.ar)}>
            {w.img ? <Pic unit={unit} img={w.img} /> : step.items.some((x) => x.img) ? <div className="pic-blank" /> : null}
            <Ar>{w.ar}</Ar>
            {translation && tr(w.tr) && <span className="trans">{tr(w.tr)}</span>}
            {fid && (
              <button className="fm-link" onClick={(e) => (e.stopPropagation(), go('/forms/' + fid))}>
                <Icon name="forms" /> {t('forms')}
              </button>
            )}
          </div>
        );
      })}
    </div>
  );
}

// ---------------- Multiple choice (text, pictures or audio prompt) ----------------
function ChoiceOne({ item, unit, n }: { item: ChoiceItem; unit: string; n: number }) {
  const { t } = useI18n();
  const [picked, setPicked] = useState<number | null>(null);
  const [reveal, setReveal] = useState(false);
  const solved = picked === item.a;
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
      {picked !== null && <div className={`feedback ${solved ? 'ok' : 'no'}`}>{solved ? t('correct') : t('wrong')}</div>}
    </div>
  );
}
function Choice({ step, unit }: P<'choice'>) {
  return (
    <div className="stack">
      {step.img && <Pic unit={unit} img={step.img} className="q-pic" />}
      {step.text && (
        <div className="card read-text">
          <Play text={step.text} small />
          <Ar>{step.text}</Ar>
        </div>
      )}
      {step.items.map((it, i) => (
        <ChoiceOne key={i} item={it} unit={unit} n={i + 1} />
      ))}
    </div>
  );
}

// ---------------- Matching ----------------
function Match({ step, unit }: P<'match'>) {
  const { t, lang } = useI18n();
  const seed = step.pairs.map((p) => p.ar).join();
  const left = useMemo(() => shuffled(step.pairs.map((_, i) => i), seed + 'L'), [seed]);
  const right = useMemo(() => shuffled(step.pairs.map((_, i) => i), seed + 'R'), [seed]);
  const [sel, setSel] = useState<number | null>(null);
  const [done, setDone] = useState<number[]>([]);
  const [bad, setBad] = useState<number | null>(null);
  function pickRight(i: number) {
    if (sel === null || done.includes(i)) return;
    if (sel === i) {
      navigator.vibrate?.(8);
      setDone([...done, i]);
      play(step.pairs[i].ar);
    } else {
      navigator.vibrate?.([18, 40, 18]);
      setBad(i);
      setTimeout(() => setBad(null), 500);
    }
    setSel(null);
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
                onClick={() => !done.includes(li) && setSel(li)}
              >
                <Ar>{step.pairs[li].ar}</Ar>
              </button>
              <button
                className={`m-item ${step.pairs[ri].img ? 'm-img' : ''} ${done.includes(ri) ? 'done c' + (done.indexOf(ri) % 6) : ''} ${bad === ri ? 'shake' : ''}`}
                onClick={() => pickRight(ri)}
              >
                {step.pairs[ri].img ? (
                  <Pic unit={unit} img={step.pairs[ri].img} />
                ) : step.pairs[ri].bt ? (
                  <span className="m-tr">{lang === 'ru' ? step.pairs[ri].bt!.ru : step.pairs[ri].bt!.en}</span>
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
  const [got, setGot] = useState<number[]>([]);
  const [bad, setBad] = useState<number | null>(null);
  function tap(i: number) {
    if (got.includes(i)) return;
    if (pool[i] === step.items[got.length]) {
      setGot([...got, i]);
      play(pool[i]);
    } else {
      setBad(i);
      setTimeout(() => setBad(null), 500);
    }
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
  const [open, setOpen] = useState<Record<number, boolean>>({});
  return (
    <div className="stack">
      <div className="example">
        <span className="tag">{t('example')}</span>
        {step.example.map((l, i) => (
          <div key={i} className="ex-line" onClick={() => play(l)}>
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
                <div key={k} onClick={() => play(l)}>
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
              <button className="chip" onClick={() => play(a)}>
                <Ar>{a}</Ar>
              </button>
              <button className="chip alt" onClick={() => play(b)}>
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
          <button key={i} className="card word" onClick={() => play(x.ar)}>
            <Pic unit={unit} img={x.img} />
            <Ar>{x.ar}</Ar>
          </button>
        ) : (
          <div key={i} className="rep" onClick={() => play(x.ar)}>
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
  const [open, setOpen] = useState<Record<number, boolean>>({});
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
            <div className="qa-a" onClick={() => play(x.a)}>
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
          <button className="letter-big" onClick={() => play(g.letter)}>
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
              <button key={j} className="chip" onClick={() => play(w)}>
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
function TraceOne({ text }: { text: string }) {
  const { t } = useI18n();
  const ref = useRef<HTMLCanvasElement>(null);
  const drawing = useRef(false);
  const plain = stripMarks(text);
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
    g.font = `${size}px "Noto Naskh Arabic", serif`;
    g.textAlign = 'center';
    g.textBaseline = 'middle';
    g.direction = 'rtl';
    g.fillText(plain, r.width / 2, r.height / 2);
    g.strokeStyle = css.getPropertyValue('--accent').trim() || '#C9982E';
    g.lineWidth = Math.max(6, size / 14);
    g.lineCap = 'round';
    g.lineJoin = 'round';
  }
  useEffect(() => {
    setup();
    // draw again once the Arabic font is ready (canvas does not wait for web fonts)
    document.fonts?.load('40px "Noto Naskh Arabic"', plain).then(setup).catch(() => {});
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [plain]);
  const pos = (e: React.PointerEvent) => {
    const r = ref.current!.getBoundingClientRect();
    return [e.clientX - r.left, e.clientY - r.top] as const;
  };
  return (
    <div className="trace">
      <canvas
        ref={ref}
        onPointerDown={(e) => {
          drawing.current = true;
          ref.current!.setPointerCapture(e.pointerId);
          const g = ref.current!.getContext('2d')!;
          g.beginPath();
          g.moveTo(...pos(e));
        }}
        onPointerMove={(e) => {
          if (!drawing.current) return;
          const g = ref.current!.getContext('2d')!;
          g.lineTo(...pos(e));
          g.stroke();
        }}
        onPointerUp={() => (drawing.current = false)}
      />
      <div className="trace-bar">
        <Play text={text} small />
        <Ar>{text}</Ar>
        <button className="btn small ghost" onClick={setup}>
          {t('clear')}
        </button>
      </div>
    </div>
  );
}
function Trace({ step }: P<'trace'>) {
  const { t } = useI18n();
  const [i, setI] = useState(0);
  return (
    <div>
      <p className="hint">{t('draw')}</p>
      <div className="tiles">
        {step.items.map((x, j) => (
          <button key={j} className={`tile ${i === j ? 'sel' : ''}`} onClick={() => setI(j)}>
            <Ar>{x}</Ar>
          </button>
        ))}
      </div>
      <TraceOne key={i} text={step.items[i]} />
    </div>
  );
}

// ---------------- Pick in each group (odd one out / matching word / circle the letter) ----------------
function Pick({ step }: P<'pick'>) {
  const { t } = useI18n();
  const [picked, setPicked] = useState<Record<number, number[]>>({});
  return (
    <div className="stack">
      {step.items.map((g, i) => {
        const mine = picked[i] ?? [];
        const ok = g.a.every((a) => mine.includes(a));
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
        step.items.every((g, i) => g.a.every((a) => (picked[i] ?? []).includes(a))) && (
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
  return (
    <div className="stack text-step">
      <Pic unit={unit} img={step.img} className="hero" />
      {paras.length > 0 && (
        <div className="text-ar">
          {paras.map((p, i) => (
            <p key={i}>
              <Ar>{p}</Ar>
            </p>
          ))}
          <div className="row-center">
            <Play text={paras.join(' ')} label />
          </div>
        </div>
      )}
      {translation && tr(step.tr) && <div className="text-tr">{tr(step.tr)}</div>}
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
function Homework({ step, where, title }: { step: Extract<Step, { t: 'homework' }>; where: string; title: string }) {
  const { t, tx } = useI18n();
  const prog = useProgress();
  const { role } = useSettings();
  const { user } = useAccount();
  const done = prog.hw[where] ?? [];
  const staff = user ? user.role !== 'student' : role === 'tutor';
  const [card, setCard] = useState<TutorCard | null>(DEFAULT_CARD);
  useEffect(() => {
    let off = false;
    if (staff || !user?.tutorUid) setCard(DEFAULT_CARD);
    else tutorCard(user.tutorUid).then((c) => !off && setCard(hasContacts(c) ? c : DEFAULT_CARD));
    return () => {
      off = true;
    };
  }, [staff, user?.tutorUid]);
  const toggle = (i: number) => setHw(where, done.includes(i) ? done.filter((x) => x !== i) : [...done, i]);
  const head = `${t('homework')} · ${title}`;
  const lines = step.items.map((it, i) => `${staff ? `${i + 1}.` : done.includes(i) ? '✓' : '○'} ${tx(it)}`);
  const text = staff
    ? `${head}\n${lines.join('\n')}\n\n${t('hwOpen')}:`
    : `${head}\n${lines.join('\n')}\n${t('hwDone')}: ${done.length}/${step.items.length}${user ? `\n${user.name}` : ''}`;
  return (
    <div className="stack">
      <p className="hint">{t('homeworkHint')}</p>
      <ul className="hw-list">
        {step.items.map((it, i) => (
          <li key={i}>
            <button className={`hw-item ${done.includes(i) ? 'on' : ''}`} onClick={() => toggle(i)} aria-pressed={done.includes(i)}>
              <span className="hw-box">{done.includes(i) && <Icon name="check" />}</span>
              <span>{tx(it)}</span>
            </button>
          </li>
        ))}
      </ul>
      <div className="hw-send">
        {staff && <span className="muted small">{t('sendStudentHint')}</span>}
        {!staff && !hasContacts(card) && <span className="muted small">{t('noContacts')}</span>}
        <ShareMenu
          label={t(staff ? 'sendStudent' : 'sendTutor')}
          subject={head}
          text={text}
          url={staff ? location.href : undefined}
          to={staff ? undefined : card}
        />
        {user && staff && (
          <AssignBox
            unit={where.slice(0, where.lastIndexOf('/'))}
            lesson={Number(where.slice(where.lastIndexOf('/') + 1))}
            step={Number(new URLSearchParams(location.hash.split('?')[1] ?? '').get('s')) || 0}
            title={title}
            items={step.items}
          />
        )}
      </div>
    </div>
  );
}

export function StepView({ step, unit, lesson, title = '' }: { step: Step; unit: string; lesson?: number; title?: string }) {
  switch (step.t) {
    case 'homework':
      return <Homework step={step} where={`${unit}/${lesson ?? 0}`} title={title} />;
    case 'dialogue':
      return <Dialogue step={step} unit={unit} />;
    case 'vocab':
      return <Vocab step={step} unit={unit} />;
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
