// Lesson player: one step per screen, progress bar on top, Back/Next under the thumb, swipe to move.
import { useEffect, useRef } from 'react';
import { loadIndex, loadUnit, useLoad } from '../content';
import { useI18n } from '../i18n';
import { markDone, markStep, useSettings } from '../store';
import { go } from '../router';
import { Ar, Icon, KIND_ICON } from '../components/ui';
import { StepView } from '../steps/Steps';
import { stopAudio } from '../audio';
import { KIND } from '../strings';

export function LessonPage({ unit, n, step }: { unit: string; n: number; step: number }) {
  const { t, tr, lang } = useI18n();
  const { translation } = useSettings();
  const content = useLoad(() => loadUnit(unit), [unit]);
  const idx = useLoad(loadIndex, []);
  const body = useRef<HTMLDivElement>(null);
  const touch = useRef<{ x: number; y: number } | null>(null);
  const lesson = content?.lessons.find((l) => l.n === n);
  const total = lesson?.steps.length ?? 0;
  const finished = step >= total && total > 0;

  useEffect(() => {
    if (!lesson) return;
    if (step < total) markStep(unit, n, step);
    else markDone(unit, n);
    body.current?.scrollTo(0, 0);
    return stopAudio;
  }, [unit, n, step, lesson, total]);

  if (!content || !idx) return <div className="loading" />;
  if (!lesson) return <RedirectPages unit={unit} n={n} />;
  const to = (s: number) => go(`/lesson/${unit}/${n}?s=${Math.max(0, Math.min(total, s))}`, true);
  const meta = idx.units.find((u) => u.id === unit)!;
  const nextLesson = meta.lessons.find((l) => l.n === n + 1);
  const cur = lesson.steps[Math.min(step, total - 1)];

  // swipe between steps (not while drawing or dragging inside a canvas)
  const rtl = lang === 'ar';
  const onTouchStart = (e: React.TouchEvent) => {
    if ((e.target as HTMLElement).closest('canvas')) return;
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
    <div className="lesson">
      <header className="lesson-top">
        <button className="icon-btn" onClick={() => go(`/unit/${unit}`)} aria-label={t('close')}>
          <Icon name="close" />
        </button>
        <div className="bar">
          {lesson.steps.map((_, i) => (
            <span key={i} className={i < step ? 'past' : i === step ? 'now' : ''} onClick={() => to(i)} />
          ))}
        </div>
        <button
          className="icon-btn"
          onClick={() => go(`/pages/${unit}/${n}?p=${finished ? 0 : (cur.page ?? 0)}`)}
          aria-label={t('bookPage')}
          title={t('bookPage')}
        >
          <Icon name="page" />
        </button>
      </header>
      <div className="lesson-crumb">
        <Icon name={KIND_ICON[lesson.kind]} /> {t('unit')} {meta.n} · {t('lesson')} {n} · {KIND[lesson.kind][lang]}
      </div>

      <div className="lesson-body" ref={body} onTouchStart={onTouchStart} onTouchEnd={onTouchEnd}>
        {finished ? (
          <div className="finish">
            <div className="finish-star">
              <Icon name="star" />
            </div>
            <h2>{t('lessonDone')}</h2>
            {nextLesson ? (
              <button className="btn wide" onClick={() => go(`/lesson/${unit}/${nextLesson.n}`)}>
                {t('nextLesson')}: {KIND[nextLesson.kind][lang]}
              </button>
            ) : null}
            <button className="btn ghost wide" onClick={() => go(`/unit/${unit}`)}>
              {t('unit')} {meta.n}
            </button>
          </div>
        ) : (
          <>
            <div className="instr">
              {cur.title.ar && <Ar>{cur.title.ar}</Ar>}
              {translation && tr(cur.title) && <div className="trans">{tr(cur.title)}</div>}
              {cur.note && lang !== 'ar' && <div className="note">{tr(cur.note)}</div>}
            </div>
            <StepView key={`${unit}/${n}/${step}`} step={cur} unit={unit} />
          </>
        )}
      </div>

      {!finished && (
        <footer className="lesson-nav">
          <button className="btn ghost" disabled={step === 0} onClick={() => to(step - 1)}>
            {t('back')}
          </button>
          <span className="muted small" dir="ltr">
            {step + 1} / {total}
          </span>
          <button className="btn" onClick={() => to(step + 1)}>
            {step === total - 1 ? t('finish') : t('next')}
          </button>
        </footer>
      )}
    </div>
  );
}

function RedirectPages({ unit, n }: { unit: string; n: number }) {
  useEffect(() => go(`/pages/${unit}/${n}`, true), [unit, n]);
  return null;
}
