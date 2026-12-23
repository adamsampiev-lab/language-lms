// Two more home heroes in the calm Gates family.
// Mosaic: a wall of star tiles, one star per unit. Arcade: a row of arches whose doors open on a tap.
import { useEffect, useRef, useState } from 'react';
import { useI18n } from '../i18n';
import { Icon } from './ui';
import { hasPic, UnitBody, useUnitPick } from './Gate';
import type { UnitMeta } from '../types';

export function MosaicHero({ units }: { units: UnitMeta[] }) {
  const { t, tx } = useI18n();
  const { at, setAt, done } = useUnitPick(units);
  const u = units[at];
  if (!u) return null;
  return (
    <div className="mosaic-hero">
      <div className="mosaic">
        {units.map((x, i) => (
          <button key={x.id} className={`tile-star tone-${(i + Math.floor(i / 4)) % 3} ${i === at ? 'on' : ''}`} onClick={() => setAt(i)} aria-label={`${t('unit')} ${x.n}: ${tx(x.title)}`} aria-current={i === at}>
            <span className="ts-frame" />
            <span className="ts-pic">{hasPic(x.id) && <img src={`img/gate/${x.id}.webp`} alt="" draggable={false} />}</span>
            <span className="ts-n">{done(x) === x.lessons.length ? <Icon name="check" /> : x.n}</span>
          </button>
        ))}
      </div>
      <div className="panel mosaic-card" key={u.id}>
        <UnitBody unit={u} />
        <LessonDots unit={u} />
      </div>
    </div>
  );
}

/** One small star per lesson of the unit; finished lessons are filled. */
function LessonDots({ unit }: { unit: UnitMeta }) {
  const { done } = useUnitPick([unit]);
  const n = done(unit);
  return (
    <div className="lesson-dots" aria-hidden="true">
      {unit.lessons.map((l, i) => (
        <span key={l.n} className={i < n ? 'on' : ''} />
      ))}
    </div>
  );
}

const ARCH = 'M22 300 V128 C22 78 78 58 120 18 C162 58 218 78 218 128 V300 Z';
const STAR = 'M0-26 7.6-18.4H18.4V-7.6L26 0 18.4 7.6V18.4H7.6L0 26-7.6 18.4H-18.4V7.6L-26 0-18.4-7.6V-18.4H-7.6Z';

export function ArcadeHero({ units }: { units: UnitMeta[] }) {
  const { t, tx, lang } = useI18n();
  const { at, setAt, done } = useUnitPick(units);
  const row = useRef<HTMLDivElement>(null);
  const [first, setFirst] = useState(true);
  useEffect(() => {
    const r = row.current, b = r?.children[at] as HTMLElement | undefined;
    if (r && b) r.scrollTo({ left: b.offsetLeft - (r.clientWidth - b.clientWidth) / 2, behavior: first ? 'auto' : 'smooth' });
    setFirst(false);
  }, [at]); // eslint-disable-line react-hooks/exhaustive-deps
  const u = units[at];
  if (!u) return null;
  return (
    <div className="panel arcade-hero">
      <div className="arcade" ref={row}>
        {units.map((x, i) => (
          <button key={x.id} className={`arch tone-${x.n % 3} ${i === at ? 'on' : ''}`} onClick={() => setAt(i)} aria-label={`${t('unit')} ${x.n}: ${tx(x.title)}`} aria-current={i === at}>
            <svg viewBox="0 0 240 300" aria-hidden="true">
              <defs>
                <clipPath id={`arch-${x.id}`}>
                  <path d={ARCH} />
                </clipPath>
              </defs>
              <rect className="a-wall" width="240" height="300" />
              <path className="a-star" d={STAR} transform="translate(34 40) scale(.8)" />
              <path className="a-star" d={STAR} transform="translate(206 40) scale(.8)" />
              <g clipPath={`url(#arch-${x.id})`}>
                {hasPic(x.id) ? <image href={`img/gate/${x.id}.webp`} x="-52" y="42" width="344" height="258" preserveAspectRatio="xMidYMid slice" /> : <rect className="a-blank" width="240" height="300" />}
                <rect className="a-sky" width="240" height="43" />
                {[0, 1].map((k) => (
                  <g key={k} className={`leaf leaf-${k}`}>
                    <rect className="l-door" x={k ? 120 : 20} y="0" width="100" height="300" />
                    <rect className="l-line" x={k ? 131 : 33} y="150" width="76" height="134" rx="3" />
                    <path className="l-line" d={STAR} transform={`translate(${k ? 169 : 71} 217) scale(1.15)`} />
                    <circle className="l-knob" cx={k ? 128 : 112} cy="160" r="4" />
                  </g>
                ))}
              </g>
              <path className="a-edge" d={ARCH} />
            </svg>
            <span className="arch-n">{done(x) === x.lessons.length ? <Icon name="check" /> : x.n}</span>
            <span className="arch-t">{lang === 'ar' ? x.title.ar : tx(x.title)}</span>
          </button>
        ))}
      </div>
      <div className="arcade-foot">
        <button className="gate-nav prev" disabled={at === 0} onClick={() => setAt(at - 1)} aria-label={t('prevUnit')}>
          <Icon name="back" />
        </button>
        <UnitBody unit={u} />
        <button className="gate-nav next" disabled={at === units.length - 1} onClick={() => setAt(at + 1)} aria-label={t('nextUnit')}>
          <Icon name="arrow" />
        </button>
      </div>
    </div>
  );
}
