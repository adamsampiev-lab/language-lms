// The class screen: side list of sub-sections + the open sub-section. Used by the student's class page,
// the tutor's live session (controlled by the tutor) and the student's live view (locked to the tutor).
import { useState } from 'react';
import { useI18n } from '../i18n';
import type { ClassContent } from '../types';
import { SubSection, subTitle } from './SubSection';
import { ClassCtx } from './classContext';

interface Props {
  c: ClassContent;
  /** Controlled mode: the parent owns the open sub-section (live classes). */
  index?: number;
  onIndex?: (i: number) => void;
  /** Student follows the teacher: navigation is disabled. */
  locked?: boolean;
  done?: boolean;
  onToggleDone?: () => void;
}

export function ClassPlayer({ c, index, onIndex, locked, done, onToggleDone }: Props) {
  const { t, tx } = useI18n();
  const [own, setOwn] = useState(0);
  const i = Math.min(index ?? own, c.sections.length - 1);
  const go = (k: number) => {
    if (locked) return;
    setOwn(k);
    onIndex?.(k);
  };
  const sub = c.sections[i];
  if (!sub) return null;
  return (
    <ClassCtx.Provider value={{ id: c.id, title: tx(c.title) }}>
    <div className="class-layout">
      {/* All sub-sections are open: students and the tutor can jump to any of them. */}
      <nav className="subnav" aria-label="Sections">
        {c.sections.map((s, k) => (
          <button key={k} className={k === i ? 'on' : ''} aria-current={k === i} disabled={locked && k !== i} onClick={() => go(k)}>
            <span className="k">{k + 1}</span> {subTitle(s, t, tx)}
          </button>
        ))}
      </nav>
      <section className="sub" key={i}>
        <h2>{subTitle(sub, t, tx)}</h2>
        <SubSection sub={sub} />
        {!locked ? (
          <div className="sub-actions">
            <button className="btn ghost" disabled={i === 0} onClick={() => go(i - 1)}>← {t('class.prev')}</button>
            {i < c.sections.length - 1 ? (
              <button className="btn" onClick={() => go(i + 1)}>{t('class.next')} →</button>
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
