// A lesson, in the Çay & Türkçe layout: breadcrumbs, title and tags, a strip of
// numbered step chips, the current step in a white panel, then "Mark done",
// "← Back" and "Next →" under it. Swipe left/right also moves between steps.
import { useLessonVideos, useWatched } from '../video';
import type { LessonVideo } from '../backend';
import { useCallback, useEffect, useRef } from 'react';
import { useLessonLabel, loadIndex, loadUnit, useLoad } from '../content';
import { useI18n } from '../i18n';
import { markDone, markSolved, markStep, useProgress, useSettings } from '../store';
import { go } from '../router';
import { Ar, Icon, KIND_ICON } from '../components/ui';
import { count } from '../plural';
import { Crumbs, Eyebrow, InstructionBox, Panel, Shell, Tag } from '../components/shell';
import { openBoard, setBoardHere } from '../components/Board';
import { SolveCtx, StepView, stepStates } from '../steps/Steps';
import { lessonInfo } from '../steps/writeCheck';
import { stopAudio } from '../audio';
import { KIND, STEP } from '../strings';
import type { Step } from '../types';
import { useLessonFiles } from '../components/Files';
import { accessInfo, useAccount, useLive } from '../backend';
import { PRICING } from '../config';
import { USES_FIREBASE } from '../firebase-config';
import { useA } from '../acc-strings';
import { NotFound } from '../components/NotFound';
import { useHwLocks, useHwRequired, type Before } from '../homework';

/** Lessons outside the free units need an account with access (trial or paid), unless the student
 *  is following a tutor's live lesson. Only with Firebase: the demo never locks. */
export function LessonPage(props: { unit: string; n: number; step: number }) {
  const { ready, user } = useAccount();
  const live = useLive();
  const idx = useLoad(loadIndex, []);
  if (!idx) return <Shell>{null}</Shell>;
  const meta = idx.units.find((u) => u.id === props.unit);
  if (!meta || !meta.lessons.some((l) => l.n === props.n)) return <NotFound what="lesson" />;
  const locked = USES_FIREBASE && PRICING.paywall && !PRICING.freeUnits.includes(props.unit) && !live.following && !accessInfo(user).has;
  if (USES_FIREBASE && !ready) return <Shell>{null}</Shell>;
  if (locked) return <Locked />;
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
  const strip = useRef<HTMLDivElement>(null);
  const touch = useRef<{ x: number; y: number } | null>(null);
  const lesson = content?.lessons.find((l) => l.n === n);
  const files = useLessonFiles(unit, n);
  const { user: me } = useAccount();
  const videos = useLessonVideos(unit, n);
  const steps = lesson ? viewSteps(lesson.steps, (files?.length ?? 0) > 0 || (!!me && me.role !== 'student'), videos ?? []) : [];
  const total = steps.length;
  const step = asked < 0 ? Math.max(0, steps.findIndex((s) => s.t === 'homework')) : asked; // ?s=hw = the homework
  const finished = step >= total && total > 0;
  const where = `${unit}/${n}`;
  const watched = useWatched();
  const needHw = useHwRequired();
  const { states, complete } = lesson ? stepStates(steps, lesson.steps, where, prog, watched, needHw) : { states: [], complete: false };
  const cur0 = steps[Math.min(step, total - 1)];
  const srcIdx = lesson && cur0 ? lesson.steps.indexOf(cur0) : -1;
  const solve = useCallback((part?: string) => markSolved(where, part ?? `s${srcIdx}`), [where, srcIdx]);

  useEffect(() => {
    if (!lesson) return;
    if (step < total) markStep(unit, n, step);
    strip.current?.querySelector('.on')?.scrollIntoView({ block: 'nearest', inline: 'center', behavior: 'smooth' });
    return stopAudio;
  }, [unit, n, step, lesson, total]);
  // "Lesson passed" only once every required step is done and the student reached the end
  const reachedEnd = finished || (prog.steps[where] ?? -1) >= total - 1;
  useEffect(() => {
    if (lesson && complete && reachedEnd && !prog.done[where]) markDone(unit, n);
  }, [lesson, complete, reachedEnd, prog.done, where, unit, n]);

  if (!content || !idx) return <Shell>{null}</Shell>;
  if (!lesson) return <NotFound what="lesson" />;
  const to = (s: number) => {
    go(`/lesson/${unit}/${n}?s=${Math.max(0, Math.min(total, s))}`, true);
    document.querySelector('.lesson-strip')?.scrollIntoView({ block: 'start', behavior: 'smooth' });
  };
  const meta = idx.units.find((u) => u.id === unit)!;
  const nextLesson = meta.lessons.find((l) => l.n === n + 1);
  const cur = steps[Math.min(step, total - 1)];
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
  const boardTitle = `${t('book')} ${meta.book} · ${t('unit')} ${meta.n} · ${t('lesson')} ${n}`;
  setBoardHere({ scope: boardScope, title: boardTitle });
  const rtl = lang === 'ar';
  const onTouchStart = (e: React.TouchEvent) => {
    if ((e.target as HTMLElement).closest('canvas, .lesson-strip')) return;
    touch.current = { x: e.touches[0].clientX, y: e.touches[0].clientY };
  };
  const onTouchEnd = (e: React.TouchEvent) => {
    if (!touch.current) return;
    const dx = e.changedTouches[0].clientX - touch.current.x;
    const dy = e.changedTouches[0].clientY - touch.current.y;
    touch.current = null;
    if (Math.abs(dx) < 70 || Math.abs(dy) > 50) return;
    const forward = rtl ? dx > 0 : dx < 0;
    to(step + (forward ? 1 : -1));
  };

  return (
    <Shell>
      <Crumbs
        items={[
          [t('home'), '/'],
          [`${t('book')} ${meta.book} · ${t('unit')} ${meta.n}`, `/unit/${unit}`],
          [`${t('lesson')} ${n}`],
        ]}
      />
      <h1 className="display page-title">{tx(lesson.title) || KIND[lesson.kind][lang]}</h1>
      <div className="tags">
        <Tag>
          <Icon name={KIND_ICON[lesson.kind]} /> {KIND[lesson.kind][lang]}
        </Tag>
        <Tag>
          {count(total, 'step', lang)}
        </Tag>
        {lesson.mins && (
          <Tag>
            <Icon name="clock" /> ≈ {lesson.mins} {t('min')}
          </Tag>
        )}
        {lessonDone && <Tag>✓ {t('doneShort')}</Tag>}
        <button className="ctag tag-btn" onClick={() => openBoard(boardScope, boardTitle)}>
          <Icon name="board" /> {t('board')}
        </button>
      </div>

      <div className="lesson-grid">
      <div className="lesson-strip" ref={strip}>
        {steps.map((s, i) => {
          const on = i === step;
          const st = states[i];
          const ok = !on && st === 'done';
          return (
            <button key={i} className={`sc ${on ? 'on' : ''}`} onClick={() => to(i)} title={st === 'seen' ? t('stepSeen') : st === 'done' ? t('stepDone') : undefined}>
              <span className={`sc-n ${on ? 'cur' : ok ? 'ok' : st === 'seen' ? 'seen' : ''}`}>{ok ? <Icon name="check" /> : i + 1}</span>
              <span className="sc-l">{STEP[s.t]?.[lang] ?? s.t}</span>
            </button>
          );
        })}
      </div>

      <div onTouchStart={onTouchStart} onTouchEnd={onTouchEnd}>
        {finished && !complete ? (
          <Panel className="finish left-todo">
            <h2 className="display">{t('lessonLeft')}</h2>
            <p className="muted">{t('lessonLeftHint')}</p>
            <ul className="todo-list">
              {steps.map((s, i) =>
                states[i] === 'done' || s.t === 'files' || s.t === 'video' || (s.t === 'homework' && !needHw) ? null : (
                  <li key={i}>
                    <button className="btn ghost block" onClick={() => to(i)}>
                      <span className="sc-n">{i + 1}</span> {STEP[s.t]?.[lang] ?? s.t}
                      <span className="todo-why">{t(s.t === 'homework' ? 'leftHw' : s.t === 'dialogue' || s.t === 'dialogues' ? 'leftDlg' : ['choice', 'match', 'order', 'pick'].includes(s.t) ? 'leftEx' : 'leftView')}</span>
                    </button>
                  </li>
                ),
              )}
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
              <Eyebrow>
                {STEP[cur.t]?.[lang] ?? cur.t} · {step + 1}/{total}
              </Eyebrow>
              {cur.title?.ar && <Ar className="step-title">{cur.title.ar}</Ar>}
              {translation && tr(cur.title) && <div className="subtitle">{tr(cur.title)}</div>}
              {cur.note && lang !== 'ar' && tr(cur.note) && <InstructionBox text={tr(cur.note)} />}
              <div className="step-body">
                <SolveCtx.Provider value={solve}>
                  <StepView key={`${unit}/${n}/${step}`} step={cur} unit={unit} lesson={n} title={boardTitle} ctx={ctx} />
                </SolveCtx.Provider>
              </div>
            </Panel>
            <div className="lesson-nav">
              <span className="spacer" />
              {step > 0 && (
                <button className="btn text" onClick={() => to(step - 1)}>
                  <span className="flip">←</span> {t('back')}
                </button>
              )}
              <button className="btn" onClick={() => to(step + 1)}>
                {step === total - 1 ? t('finish') : t('next')} <span className="flip">→</span>
              </button>
            </div>
          </>
        )}
      </div>
      </div>
    </Shell>
  );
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
