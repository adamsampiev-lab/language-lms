import { useEffect, useState } from 'react';
import { useParams } from 'react-router-dom';
import { sectionById } from '../config';
import { backend } from '../backend';
import { classId, loadClass } from '../content';
import { useI18n } from '../i18n';
import { SubSection, subTitle } from '../components/SubSection';
import { Crumbs } from './Crumbs';
import { useAsync } from './useAsync';

export default function ClassPage() {
  const { section = '', level = '', unit = '', cls = '' } = useParams();
  const { t, tx } = useI18n();
  const cfg = sectionById(section);
  const lvl = cfg?.levels.find((l) => l.id === level);
  const id = classId(section, level, Number(unit), Number(cls));
  const data = useAsync(() => loadClass(section, level, Number(unit), Number(cls)), [section, level, unit, cls]);
  const [i, setI] = useState(0);
  const [done, setDone] = useState(false);

  useEffect(() => { setI(0); }, [id]);
  useEffect(() => {
    let live = true;
    backend.getDone().then((s) => live && setDone(s.has(id)));
    return () => { live = false; };
  }, [id]);

  if (!cfg || !lvl) return <p className="state">404</p>;
  const c = data.data;
  const sub = c?.sections[i];
  const toggleDone = async () => { await backend.markDone(id, !done); setDone(!done); };

  return (
    <div className="page class-page">
      <Crumbs
        items={[
          { to: `/${cfg.id}`, label: tx(cfg.title) },
          { to: `/${cfg.id}/${level}`, label: tx(lvl.label) },
          { to: `/${cfg.id}/${level}/${unit}`, label: `${unit}` },
          { label: c ? tx(c.title) : cls },
        ]}
      />
      {data.loading ? <p className="state">{t('loading')}</p> : null}
      {data.error ? <p className="state">{t('error')}</p> : null}
      {c && sub ? (
        <>
          <h1>{tx(c.title)} <small>{c.minutes} {t('class.minutes')}</small></h1>
          <div className="class-layout">
            {/* All sub-sections are open: students and the tutor can jump to any of them. */}
            <nav className="subnav" aria-label="Sections">
              {c.sections.map((s, k) => (
                <button key={k} className={k === i ? 'on' : ''} aria-current={k === i} onClick={() => setI(k)}>
                  <span className="k">{k + 1}</span> {subTitle(s, t, tx)}
                </button>
              ))}
            </nav>
            <section className="sub" key={i}>
              <h2>{subTitle(sub, t, tx)}</h2>
              <SubSection sub={sub} />
              <div className="sub-actions">
                <button className="btn ghost" disabled={i === 0} onClick={() => setI(i - 1)}>← {t('class.prev')}</button>
                {i < c.sections.length - 1 ? (
                  <button className="btn" onClick={() => setI(i + 1)}>{t('class.next')} →</button>
                ) : (
                  <button className={'btn' + (done ? ' ghost' : ' gold')} onClick={toggleDone}>{done ? `✓ ${t('class.done.yes')}` : t('class.done')}</button>
                )}
              </div>
            </section>
          </div>
        </>
      ) : null}
    </div>
  );
}
