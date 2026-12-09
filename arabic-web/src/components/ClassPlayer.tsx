// The lesson screen: side list of sections + the open section. Used by the student's lesson page,
// the tutor's live session (controlled by the tutor) and the student's live view (locked to the tutor).
import { useEffect, useState } from 'react';
import { useI18n } from '../i18n';
import type { ClassContent } from '../types';
import { ClassCtx } from './classContext';
import { TlHiddenCtx, useScript } from './script';
import { SubHeading, SubSection, subLabel } from './SubSection';

interface Props {
  c: ClassContent;
  /** Controlled mode: the parent owns the open section (live classes). */
  index?: number;
  onIndex?: (i: number) => void;
  /** Student follows the teacher: navigation is disabled. */
  locked?: boolean;
  /** Tutor's view: shows the tutor notes instead of the self-study notes. */
  live?: boolean;
  done?: boolean;
  onToggleDone?: () => void;
}

const hasKey = (v: unknown, key: string): boolean =>
  Array.isArray(v) ? v.some((e) => hasKey(e, key)) : v && typeof v === 'object' ? key in (v as object) || Object.values(v as object).some((e) => hasKey(e, key)) : false;

export function ClassPlayer({ c, index, onIndex, locked, live, done, onToggleDone }: Props) {
  const { t, tx, lang } = useI18n();
  const { marks, translit, setMarks, setTranslit } = useScript();
  const [own, setOwn] = useState(0);
  const [hideTl, setHideTl] = useState(false);
  const i = Math.min(index ?? own, c.sections.length - 1);
  const sub = c.sections[i];
  useEffect(() => setHideTl(false), [i, c.id]);
  const go = (k: number) => {
    if (locked) return;
    setOwn(k);
    onIndex?.(k);
  };
  if (!sub) return null;
  const canHide = translit && lang !== 'ar' && hasKey(sub, 'tl');
  return (
    <ClassCtx.Provider value={{ id: c.id, title: tx(c.title) }}>
      <div className="toggles" role="group" aria-label="Reading help">
        <button type="button" className={'chip' + (marks ? ' on' : '')} aria-pressed={marks} onClick={() => setMarks(!marks)} disabled={locked}>
          {marks ? '✓ ' : ''}{t('toggle.marks')}
        </button>
        {lang !== 'ar' ? (
          <button type="button" className={'chip' + (translit ? ' on' : '')} aria-pressed={translit} onClick={() => setTranslit(!translit)} disabled={locked}>
            {translit ? '✓ ' : ''}{t('toggle.translit')}
          </button>
        ) : null}
      </div>
      <div className="class-layout">
        {/* All sections are open: students and the tutor can jump to any of them. */}
        <nav className="subnav" aria-label="Sections">
          {c.sections.map((s, k) => (
            <button key={k} className={k === i ? 'on' : ''} aria-current={k === i} disabled={locked && k !== i} onClick={() => go(k)}>
              <span className="k">{k + 1}</span> {subLabel(s, t, tx)}
            </button>
          ))}
        </nav>
        <section className="sub" key={i}>
          <SubHeading s={sub} />
          {canHide ? (
            <button type="button" className="btn ghost small hide-tl" onClick={() => setHideTl(!hideTl)}>
              {hideTl ? '👁 ' + t('translit.show') : '🙈 ' + t('translit.hide')}
            </button>
          ) : null}
          <TlHiddenCtx.Provider value={hideTl}>
            <SubSection sub={sub} live={live} />
          </TlHiddenCtx.Provider>
          {!locked ? (
            <div className="sub-actions">
              <button className="btn ghost" disabled={i === 0} onClick={() => go(i - 1)}>{lang === 'ar' ? '→' : '←'} {t('class.prev')}</button>
              {i < c.sections.length - 1 ? (
                <button className="btn" onClick={() => go(i + 1)}>{t('class.next')} {lang === 'ar' ? '←' : '→'}</button>
              ) : onToggleDone ? (
                <button className={'btn' + (done ? ' ghost' : ' gold')} onClick={onToggleDone}>{done ? `✓ ${t('class.done.yes')}` : t('class.done')}</button>
              ) : null}
            </div>
          ) : null}
        </section>
      </div>
    </ClassCtx.Provider>
  );
}
