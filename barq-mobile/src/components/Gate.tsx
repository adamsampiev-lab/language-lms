// The Gates look: an eight-pointed star is the one shape of the app. The home hero is a gate with
// the unit's picture inside; moving to another unit is a short, soft flight through it.
import { useEffect, useRef, useState } from 'react';
import { useI18n } from '../i18n';
import { useProgress } from '../store';
import { go } from '../router';
import { KIND } from '../strings';
import { Ar, Icon } from './ui';
import type { UnitMeta } from '../types';

/** Points of an eight-pointed star with radius r around c (used in SVG). */
const star = (c: number, r: number, turn = 0) =>
  Array.from({ length: 16 }, (_, i) => {
    const a = (i * Math.PI) / 8 + turn;
    const k = i % 2 ? r * 0.765 : r;
    return `${(c + Math.cos(a) * k).toFixed(1)},${(c + Math.sin(a) * k).toFixed(1)}`;
  }).join(' ');
const S = { wall: star(240, 236, Math.PI / 8), a: star(240, 212, Math.PI / 8), b: star(240, 196), c: star(240, 178, Math.PI / 8), win: star(240, 160, Math.PI / 8) };

/** Pictures of the ready-made units; a unit added in the Tutor area shows its number instead. */
export const hasPic = (id: string) => /^b1u\d\d$/.test(id);

export function StarNum({ n, done }: { n: number; done?: boolean }) {
  return <span className={`star-num ${done ? 'done' : ''}`}>{done ? <Icon name="check" /> : <span>{n}</span>}</span>;
}

export function StarPic({ unit }: { unit: UnitMeta }) {
  return <span className="star-pic">{hasPic(unit.id) ? <img src={`img/gate/${unit.id}.webp`} alt="" loading="lazy" /> : <b>{unit.n}</b>}</span>;
}

/** One gate: a quiet wall colour, three thin frames and the window. Four colourways take turns. */
function Gate({ unit, state }: { unit: UnitMeta; state: string }) {
  const id = `win-${unit.id}`;
  return (
    <svg className={`gate tone-${unit.n % 4} ${state}`} viewBox="0 0 480 480" aria-hidden="true">
      <defs>
        <clipPath id={id}>
          <polygon points={S.win} />
        </clipPath>
      </defs>
      <polygon className="g-wall" points={S.wall} />
      <polygon className="g-1" points={S.a} />
      <polygon className="g-2" points={S.b} />
      <polygon className="g-3" points={S.c} />
      <g className="g-win">
        {hasPic(unit.id) ? (
          <image href={`img/gate/${unit.id}.webp`} x="26" y="80" width="428" height="320" preserveAspectRatio="xMidYMid slice" clipPath={`url(#${id})`} />
        ) : (
          <polygon className="g-blank" points={S.win} />
        )}
        <polygon className="g-edge" points={S.win} />
      </g>
    </svg>
  );
}

/** The unit shown on the home screen: starts with the one the student is in. */
export function useUnitPick(units: UnitMeta[]) {
  const prog = useProgress();
  const [at, setAt] = useState(() => Math.max(0, units.findIndex((u) => u.id === prog.last?.unit)));
  const done = (x: UnitMeta) => x.lessons.filter((l) => prog.done[`${x.id}/${l.n}`]).length;
  return { at, setAt, done };
}

/** Title of the chosen unit with "Continue" and "Lessons". */
export function UnitBody({ unit: u }: { unit: UnitMeta }) {
  const { t, tx, lang } = useI18n();
  const prog = useProgress();
  const last = prog.last;
  const done = u.lessons.filter((l) => prog.done[`${u.id}/${l.n}`]).length;
  const here = last?.unit === u.id;
  // continue where the student stopped, else the first lesson not done yet
  const lesson = (here && u.lessons.find((l) => l.n === last!.lesson)) || u.lessons.find((l) => !prog.done[`${u.id}/${l.n}`]) || u.lessons[0];
  return (
    <div className="hero-body">
      <div className="eyebrow">
        {t('unit')} {u.n} · {done}/{u.lessons.length}
      </div>
      <Ar className="gate-ar">{u.title.ar ?? ''}</Ar>
      {lang !== 'ar' && <h1 className="display">{tx(u.title)}</h1>}
      <div className="btn-row">
        <button className="btn" onClick={() => go(`/lesson/${u.id}/${lesson.n}?s=${here && lesson.n === last!.lesson ? last!.step : 0}`)}>
          {here ? t('continue') : t('open')}: {t('lesson')} {lesson.n} · {KIND[lesson.kind][lang]}
        </button>
        <button className="btn ghost" onClick={() => go(`/unit/${u.id}`)}>
          {t('lessons')}
        </button>
      </div>
    </div>
  );
}

export function GateHero({ units }: { units: UnitMeta[] }) {
  const { t, tx, lang } = useI18n();
  const { at, setAt, done } = useUnitPick(units);
  const [from, setFrom] = useState<number | null>(null); // the gate we are leaving
  const row = useRef<HTMLDivElement>(null);
  const x0 = useRef<number | null>(null);

  useEffect(() => {
    if (from === null) return;
    const h = setTimeout(() => setFrom(null), 750);
    return () => clearTimeout(h);
  }, [from, at]);
  useEffect(() => {
    // keep the current star in the middle of the row, without scrolling the page
    const r = row.current, b = r?.children[at] as HTMLElement | undefined;
    if (r && b) r.scrollTo({ left: b.offsetLeft - (r.clientWidth - b.clientWidth) / 2, behavior: 'smooth' });
  }, [at]);

  const u = units[at];
  if (!u) return null;
  const to = (i: number) => {
    if (i < 0 || i >= units.length || i === at) return;
    setFrom(at);
    setAt(i);
  };
  const forward = from === null || at > from;
  return (
    <div className="hero panel gate-hero">
      <div
        className="hero-img"
        onPointerDown={(e) => (x0.current = e.clientX)}
        onPointerUp={(e) => {
          const d = x0.current === null ? 0 : e.clientX - x0.current;
          x0.current = null;
          if (Math.abs(d) > 45) to(at + ((lang === 'ar' ? d > 0 : d < 0) ? 1 : -1));
        }}
      >
        {from !== null && <Gate key={units[from].id} unit={units[from]} state={forward ? 'out' : 'out back'} />}
        <Gate key={u.id} unit={u} state={from === null ? 'open' : forward ? 'in' : 'in back'} />
        <button className="gate-nav prev" disabled={at === 0} onClick={() => to(at - 1)} aria-label={t('prevUnit')}>
          <Icon name="back" />
        </button>
        <button className="gate-nav next" disabled={at === units.length - 1} onClick={() => to(at + 1)} aria-label={t('nextUnit')}>
          <Icon name="arrow" />
        </button>
      </div>
      <UnitBody unit={u} />
      <div className="star-row" ref={row}>
        {units.map((x, i) => (
          <button key={x.id} className={i === at ? 'on' : ''} onClick={() => to(i)} aria-label={`${t('unit')} ${x.n}: ${tx(x.title)}`} aria-current={i === at}>
            <StarNum n={x.n} done={x.lessons.length > 0 && done(x) === x.lessons.length} />
          </button>
        ))}
      </div>
    </div>
  );
}
