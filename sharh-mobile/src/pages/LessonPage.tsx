// A lesson: breadcrumbs, title and tags, the lesson's sections (steps of one kind are one section,
// with a button for each exercise inside; a grammar lesson starts with «Правило»), the current step
// in a white panel, "← Back" and "Next →" under it. Swipe left/right also moves between steps.
// The address keeps the step's number in the lesson (?s=3), so saved progress does not depend on the
// order on the screen; the rule is ?s=rule (-2).
import { lessonNo } from '../custom';
import { useLessonVideos, useWatched } from '../video';
import type { LessonVideo } from '../backend';
import { lazy, Suspense, useCallback, useEffect, useRef } from 'react';
import { RuleButton, Rules } from '../components/Rule';
import { useLessonLabel, loadIndex, loadUnit, useLoad } from '../content';
import { useI18n } from '../i18n';
import { markDone, markSolved, markStep, useProgress, useSettings } from '../store';
import { go } from '../router';
import { Ar, Icon, KIND_ICON, Mixed } from '../components/ui';
import { count } from '../plural';
import { Crumbs, Eyebrow, InstructionBox, Panel, Shell, Tag } from '../components/shell';
import { openBoard, setBoardHere } from '../components/BoardHost';
import { SolveCtx, StepView, stepStates } from '../steps/Steps';
import { Fold } from '../components/Fold';
import { lessonInfo } from '../steps/writeCheck';
import { stopAudio } from '../audio';
import { KIND, STEP, STEP_SHORT } from '../strings';
import type { RulePart, Step } from '../types';
import { useLessonFiles } from '../components/Files';
import { useAccount, useLive } from '../backend';
import { useOpen, useOpenReady } from '../access';
import { useA } from '../acc-strings';
import { NotFound } from '../components/NotFound';
import { useHwLocks, useHwRequired, type Before } from '../homework';

// only tutors get the video form
const LessonVideos = lazy(() => import('../components/VideoForm').then((m) => ({ default: m.LessonVideos })));

/** A lesson that is not open to this person (access.ts) shows the lock with the way to the plans. */
export function LessonPage(props: { unit: string; n: number; step: number }) {
  const isOpen = useOpen();
  const known = useOpenReady();
  const idx = useLoad(loadIndex, []);
  if (!idx) return <Shell>{null}</Shell>;
  const meta = idx.units.find((u) => u.id === props.unit);
  if (!meta || !meta.lessons.some((l) => l.n === props.n)) return <NotFound what="lesson" />;
  if (!isOpen(props.unit, props.n)) return known ? <Locked /> : <Shell>{null}</Shell>;
  return <HwGate {...props} />;
}

/** Homework required by the tutor: the lesson stays closed until the homework before it is done. */
function HwGate(props: { unit: string; n: number; step: number }) {
  const locks = useHwLocks(props.unit);
  if (!locks) return <Shell>{null}</Shell>;
  const b = locks[props.n];
  return b ? <HwLocked unit={props.unit} before={b} /> : <LessonInner {...props} />;
}
function HwLocked({ unit, before }: { unit: string; before: Before }) {
  const { t } = useI18n();
  const label = useLessonLabel(before.unit, before.n);
  return (
    <Shell>
      <Panel className="finish locked">
        <div className="finish-star">
          <Icon name="lock" />
        </div>
        <h2 className="display">{t('hwFirst')}</h2>
        <p className="muted">{t('hwFirstText').replace('{x}', label)}</p>
        <div className="btn-row center">
          <button className="btn" onClick={() => go(`/lesson/${before.unit}/${before.n}?s=hw`)}>
            {t('hwGo')} <Icon name="arrow" />
          </button>
          <button className="btn ghost" onClick={() => go(`/unit/${unit}`)}>
            {t('hwToUnit')}
          </button>
        </div>
      </Panel>
    </Shell>
  );
}

function Locked() {
  const a = useA();
  const { user } = useAccount();
  return (
    <Shell>
      <Panel className="finish locked">
        <div className="finish-star">
          <Icon name="lock" />
        </div>
        <h2 className="display">{a('locked')}</h2>
        <p className="muted">{a('lockedText')}</p>
        <div className="btn-row center">
          {!user && (
            <button
              className="btn"
              onClick={() => {
                sessionStorage.setItem('authMode', 'up');
                sessionStorage.setItem('afterAuth', location.hash.slice(1));
                go('/account');
              }}
            >
              {a('signUp')}
            </button>
          )}
          <button className="btn ghost" onClick={() => go('/pricing')}>
            {a('pricing')}
          </button>
        </div>
      </Panel>
    </Shell>
  );
}

function LessonInner({ unit, n, step: asked }: { unit: string; n: number; step: number }) {
  const { t, tr, tx, lang } = useI18n();
  const { translation } = useSettings();
  const prog = useProgress();
  const content = useLoad(() => loadUnit(unit), [unit]);
  const idx = useLoad(loadIndex, []);
  const touch = useRef<{ x: number; y: number } | null>(null);
  const lesson = content?.lessons.find((l) => l.n === n);
  const files = useLessonFiles(unit, n);
  const { user: me } = useAccount();
  const videos = useLessonVideos(unit, n);
  // in a live lesson both screens need the same pages with the same numbers: the tutor's list has «Extra materials»
  const inClass = !!useLive().following;
  const steps = lesson ? viewSteps(lesson.steps, (files?.length ?? 0) > 0 || inClass || (!!me && me.role !== 'student'), videos ?? []) : [];
  const total = steps.length;
  const rule = lesson?.rule?.length ? lesson.rule : null;
  const secs = sections(steps, !!rule);
  const order = secs.flatMap((s) => s.idx); // the way through the lesson, section by section
  const step = asked === -1 ? Math.max(0, steps.findIndex((s) => s.t === 'homework')) : asked === RULE && !rule ? 0 : asked;
  const finished = step >= total && total > 0;
  const where = `${unit}/${n}`;
  const watched = useWatched();
  const needHw = useHwRequired();
  const { states, complete } = lesson ? stepStates(steps, lesson.steps, where, prog, watched, needHw) : { states: [], complete: false };
  const cur0 = step < 0 ? undefined : steps[Math.min(step, total - 1)];
  const srcIdx = lesson && cur0 ? lesson.steps.indexOf(cur0) : -1;
  const solve = useCallback((part?: string) => markSolved(where, part ?? `s${srcIdx}`), [where, srcIdx]);

  useEffect(() => {
    if (!lesson) return;
    if (step === RULE) markSolved(where, 'rule');
    else if (step < total) markStep(unit, n, step);
    return stopAudio;
  }, [unit, n, step, lesson, total, where]);
  // "Lesson passed" only once every required step is done and the student reached the end
  const reachedEnd = finished || step === order[order.length - 1] || (prog.steps[where] ?? -1) >= total - 1;
  useEffect(() => {
    if (lesson && complete && reachedEnd && !prog.done[where]) markDone(unit, n);
  }, [lesson, complete, reachedEnd, prog.done, where, unit, n]);

  if (!content || !idx) return <Shell>{null}</Shell>;
  if (!lesson) return <NotFound what="lesson" />;
  const to = (s: number) => {
    go(`/lesson/${unit}/${n}?s=${s === RULE ? 'rule' : Math.max(0, Math.min(total, s))}`, true);
    const nav = document.querySelector('.lesson-secs');
    if (nav && nav.getBoundingClientRect().top < 0) nav.scrollIntoView({ block: 'start', behavior: 'smooth' });
  };
  const pos = finished ? order.length : order.indexOf(step);
  /** The next (1) or previous (-1) step in the order on the screen; past the last one = finished. */
  const move = (d: 1 | -1) => {
    const p = pos + d;
    if (p >= 0 && p <= order.length) to(p === order.length ? total : order[p]);
  };
  const ok = (i: number) => (i === RULE ? !!prog.solved?.[where]?.includes('rule') || !!prog.done[where] : states[i] === 'done');
  const secAt = secs.findIndex((s) => s.idx.includes(step));
  const sec = secs[secAt];
  const secName = (s: Section, short = false) => (s.t === 'rule' ? t('rule') : ((short && STEP_SHORT[s.t]?.[lang]) || STEP[s.t]?.[lang]) ?? s.t);
  const nOf = (a: number, b: number) => t('ofN').replace('{a}', String(a)).replace('{b}', String(b));
  const meta = idx.units.find((u) => u.id === unit)!;
  const nextLesson = meta.lessons[meta.lessons.findIndex((l) => l.n === n) + 1];
  const cur = cur0;
  const ctx = {
    dialogues: lesson.steps.filter((x) => x.t === 'dialogue').length,
    dlgStep: steps.findIndex((x) => x.t === 'dialogues' || x.t === 'dialogue'),
    vocabStep: steps.findIndex((x) => x.t === 'vocab'),
    words: lesson.steps.flatMap((x) => (x.t === 'vocab' ? x.items.map((w) => w.ar) : [])),
    info: lessonInfo(lesson.steps),
    videoStep: Object.fromEntries(steps.flatMap((x, i) => (x.t === 'video' ? [[x.vid.id, i]] : []))) as Record<string, number>,
  };
  const lessonDone = !!prog.done[`${unit}/${n}`];
  const hwLeft = me && me.role !== 'student' ? -1 : steps.findIndex((s, i) => s.t === 'homework' && states[i] !== 'done');

  const boardScope = `${unit}/${n}`;
  const boardTitle = `${t('book')} ${meta.book} · ${t('unit')} ${meta.n} · ${t('lesson')} ${lessonNo(n, meta.lessons)}`;
  setBoardHere({ scope: boardScope, title: boardTitle });
  /** «Тренировка 3» in the list of what is left. */
  const leftName = (i: number) => {
    const x = secs.find((y) => y.idx.includes(i))!;
    return x.idx.length > 1 ? `${secName(x)} ${x.idx.indexOf(i) + 1}` : secName(x);
  };
  const rtl = lang === 'ar';
  const onTouchStart = (e: React.TouchEvent) => {
    if ((e.target as HTMLElement).closest('canvas, dialog')) return;
    touch.current = { x: e.touches[0].clientX, y: e.touches[0].clientY };
  };
  const onTouchEnd = (e: React.TouchEvent) => {
    if (!touch.current) return;
    const dx = e.changedTouches[0].clientX - touch.current.x;
    const dy = e.changedTouches[0].clientY - touch.current.y;
    touch.current = null;
    if (Math.abs(dx) < 70 || Math.abs(dy) > 50) return;
    const forward = rtl ? dx > 0 : dx < 0;
    move(forward ? 1 : -1);
  };

  return (
    <Shell>
      <Crumbs
        items={[
          [t('home'), '/'],
          [`${t('book')} ${meta.book} · ${t('unit')} ${meta.n}`, `/unit/${unit}`],
          [`${t('lesson')} ${lessonNo(n, meta.lessons)}`],
        ]}
      />
      <h1 className="display page-title">
        <Mixed text={tx(lesson.title) || KIND[lesson.kind][lang]} />
      </h1>
      <div className="tags">
        <Tag>
          <Icon name={KIND_ICON[lesson.kind]} /> {KIND[lesson.kind][lang]}
        </Tag>
        <Tag>
          {count(order.length, 'step', lang)}
        </Tag>
        {lesson.mins && (
          <Tag>
            <Icon name="clock" /> ≈ {lesson.mins} {t('min')}
          </Tag>
        )}
        {lessonDone && <Tag>✓ {t('doneShort')}</Tag>}
        {n === 0 && !lessonDone && (
          <button className="ctag tag-btn" onClick={() => go(`/lesson/${unit}/1`)}>
            {t('canRead')} <Icon name="arrow" />
          </button>
        )}
        <button className="ctag tag-btn" onClick={() => openBoard(boardScope, boardTitle)}>
          <Icon name="board" /> {t('board')}
        </button>
      </div>

      <Fold at={`${where}/${finished ? 'end' : step}/${secs.length}/${lang}`}>
      <nav className="lesson-secs" data-n={secs.length} aria-label={t('sections')}>
        {secs.map((x, i) => {
          const c = x.idx.filter(ok).length;
          const k = x.idx.length;
          const seen = c < k && x.idx.some((j) => ok(j) || states[j] === 'seen');
          const on = i === secAt;
          return (
            <button
              key={x.t + i}
              className={`ls ${on ? 'on' : ''} ${c === k ? 'ok' : seen ? 'seen' : ''}`}
              aria-current={on ? 'step' : undefined}
              title={c === k ? t('stepDone') : seen ? t('stepSeen') : undefined}
              onClick={() => to(x.idx.find((j) => !ok(j)) ?? x.idx[0])}
            >
              <span className="ls-box">
                <span className="ls-n">{i + 1}</span>
                {k > 1 && c < k && (
                  <span className="ls-c" dir="ltr">
                    {c}/{k}
                  </span>
                )}
              </span>
              <span className="ls-s">{secName(x, true)}</span>
            </button>
          );
        })}
      </nav>

      <div onTouchStart={onTouchStart} onTouchEnd={onTouchEnd}>
        {finished && !complete ? (
          <Panel className="finish left-todo">
            <h2 className="display">{t('lessonLeft')}</h2>
            <p className="muted">{t('lessonLeftHint')}</p>
            <ul className="todo-list">
              {order.map((i) => {
                const s = steps[i];
                return i === RULE || states[i] === 'done' || s.t === 'files' || s.t === 'video' || (s.t === 'homework' && !needHw) ? null : (
                  <li key={i}>
                    <button className="btn ghost block" onClick={() => to(i)}>
                      <span className="sc-n">{secs.findIndex((x) => x.idx.includes(i)) + 1}</span> {leftName(i)}
                      <span className="todo-why">{t(s.t === 'homework' ? 'leftHw' : s.t === 'dialogue' || s.t === 'dialogues' ? 'leftDlg' : ['choice', 'match', 'order', 'pick', 'abc'].includes(s.t) ? 'leftEx' : 'leftView')}</span>
                    </button>
                  </li>
                );
              })}
            </ul>
          </Panel>
        ) : finished ? (
          <Panel className="finish">
            <div className="finish-star">
              <Icon name="star" />
            </div>
            <h2 className="display">{t('lessonDone')}</h2>
            {hwLeft >= 0 && <p className="muted">{t('hwLeftNote')}</p>}
            <div className="btn-row center">
              {nextLesson && (
                <button className="btn" onClick={() => go(`/lesson/${unit}/${nextLesson.n}`)}>
                  {t('nextLesson')}: {KIND[nextLesson.kind][lang]} <Icon name="arrow" />
                </button>
              )}
              {hwLeft >= 0 && (
                <button className="btn ghost" onClick={() => to(hwLeft)}>
                  {t('hwGo')}
                </button>
              )}
              <button className="btn ghost" onClick={() => go(`/unit/${unit}`)}>
                {t('unit')} {meta.n}
              </button>
            </div>
          </Panel>
        ) : (
          <>
            <Panel className="step-panel">
              <div className="step-top">
                <Eyebrow>
                  {secName(sec)}
                  {sec.idx.length > 1 && ` · ${nOf(sec.idx.indexOf(step) + 1, sec.idx.length)}`}
                </Eyebrow>
                {rule && cur && WITH_RULE.has(cur.t) && <RuleButton key={step} parts={ruleFor(rule, srcIdx + 1)} />}
              </div>
              {sec.idx.length > 1 && (
                <div className="ls-sub" role="group" aria-label={secName(sec)}>
                  {sec.idx.map((j, k) => (
                    <button
                      key={j}
                      className={`${j === step ? 'on' : ''} ${ok(j) ? 'ok' : states[j] === 'seen' ? 'seen' : ''}`}
                      aria-label={t('exerciseN').replace('{n}', String(k + 1))}
                      aria-current={j === step ? 'step' : undefined}
                      onClick={() => to(j)}
                    >
                      {k + 1}
                    </button>
                  ))}
                </div>
              )}
              {!cur ? (
                <>
                  <div className="subtitle">{t('ruleHint')}</div>
                  <Rules parts={rule!} />
                </>
              ) : (
                <>
                  {cur.title?.ar && <Ar className="step-title">{cur.title.ar}</Ar>}
                  {translation && tr(cur.title) && <div className="subtitle">{tr(cur.title)}</div>}
                  {cur.note && lang !== 'ar' && tr(cur.note) && <InstructionBox text={tr(cur.note)} />}
                  <div className="step-body">
                    <SolveCtx.Provider value={solve}>
                      <StepView key={`${unit}/${n}/${step}`} step={cur} unit={unit} lesson={n} title={boardTitle} ctx={ctx} />
                    </SolveCtx.Provider>
                  </div>
                </>
              )}
            </Panel>
            {cur?.t === 'files' && me && me.role !== 'student' && (
              <Suspense>
                <LessonVideos unit={unit} lesson={n} add />
              </Suspense>
            )}
            <div className="lesson-nav">
              <span className="spacer" />
              {pos > 0 && (
                <button className="btn text" onClick={() => move(-1)}>
                  <span className="flip">←</span> {t('back')}
                </button>
              )}
              <button className="btn" onClick={() => move(1)}>
                {pos === order.length - 1 ? t('finish') : t('next')} <span className="flip">→</span>
              </button>
            </div>
          </>
        )}
      </div>
      </Fold>
    </Shell>
  );
}


/** The step number of «Правило» in the address and in the order of a lesson. */
const RULE = -2;
/** Exercises with the «Правило» button. */
const WITH_RULE = new Set<Step['t']>(['drill', 'table', 'choice', 'match', 'order', 'pick', 'answer', 'vocab', 'repeat', 'lines']);
/** The parts of the rule about one exercise (all of them for a summary table). */
const ruleFor = (rule: RulePart[], no: number) => {
  const own = rule.filter((r) => r.x.includes(no));
  return own.length ? own : rule;
};

type Section = { t: string; idx: number[] };
/** Steps of one kind make one section, placed where the first of them stands. Texts and media the
 *  tutor put between exercises stay in their place. */
function sections(steps: Step[], withRule: boolean): Section[] {
  const out: Section[] = withRule ? [{ t: 'rule', idx: [RULE] }] : [];
  steps.forEach((s, i) => {
    const kind: string = s.t === 'pick' ? 'choice' : s.t === 'abc' ? `abc-${s.part}` : s.t;
    const same = s.alone ? undefined : ['text', 'vblock', 'media'].includes(kind) ? (out[out.length - 1]?.t === kind ? out[out.length - 1] : undefined) : out.find((x) => x.t === kind && !steps[x.idx[0]]?.alone);
    if (same) same.idx.push(i);
    else out.push({ t: kind, idx: [i] });
  });
  return out;
}

/** What the student pages through: all dialogues on one page (where the first one was), and
 * the extra-materials page last. */
export function viewSteps(src: Step[], withFiles: boolean, videos: LessonVideo[] = []): Step[] {
  const dl = src.filter((x): x is Extract<Step, { t: 'dialogue' }> => x.t === 'dialogue');
  const out: Step[] = [];
  for (const x of src) {
    if (x.t !== 'dialogue') out.push(x);
    else if (dl.length < 2) out.push(x);
    else if (x === dl[0]) out.push({ t: 'dialogues', title: { ar: '', ru: '', en: '' }, items: dl });
  }
  if (videos.length) {
    const hw = out.findIndex((x) => x.t === 'homework');
    const vs: Step[] = videos.map((v) => ({ t: 'video', vid: v, title: { ar: 'فيديو', ru: `Видео: ${v.title}`, en: `Video: ${v.title}` } }));
    out.splice(hw >= 0 ? hw : out.length, 0, ...vs);
  }
  if (withFiles) out.push({ t: 'files', title: { ar: 'مَوادُّ إِضافِيَّةٌ', ru: 'Дополнительные материалы', en: 'Extra materials' } });
  return out;
}
