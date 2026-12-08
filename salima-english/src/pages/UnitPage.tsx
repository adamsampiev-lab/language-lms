import { Link, useParams } from 'react-router-dom';
import { sectionById } from '../config';
import { backend } from '../backend';
import { classId, unitsFor } from '../content';
import { useI18n } from '../i18n';
import type { SectionId } from '../types';
import { Crumbs } from './Crumbs';
import { useAsync } from './useAsync';

export default function UnitPage() {
  const { section = '', level = '', unit = '' } = useParams();
  const { t, tx } = useI18n();
  const cfg = sectionById(section);
  const lvl = cfg?.levels.find((l) => l.id === level);
  const data = useAsync(async () => {
    const [units, done] = await Promise.all([unitsFor(section as SectionId, level), backend.getDone()]);
    return { u: units.find((x) => x.unit === Number(unit)), done };
  }, [section, level, unit]);
  if (!cfg || !lvl) return <p className="state">404</p>;
  const u = data.data?.u;
  return (
    <div className="page">
      <Crumbs items={[{ to: `/${cfg.id}`, label: tx(cfg.title) }, { to: `/${cfg.id}/${level}`, label: tx(lvl.label) }, { label: `${unit}` }]} />
      {data.loading ? <p className="state">{t('loading')}</p> : null}
      {data.error || (!data.loading && !u) ? <p className="state">{t('error')}</p> : null}
      {u ? (
        <>
          <h1>{u.unit}. {tx(u.title)}</h1>
          <p className="lead">{tx(u.summary)}</p>
          {u.canDo.length ? (
            <div className="cando">
              <h3>{t('unit.cando')}</h3>
              <ul>{u.canDo.map((c, i) => <li key={i}>{tx(c)}</li>)}</ul>
            </div>
          ) : null}
          <h2>{t('unit.classes')}</h2>
          <div className="cards classes">
            {u.classes.map((c) => {
              const done = data.data!.done.has(classId(section, level, u.unit, c.n));
              return (
                <Link key={c.n} to={`/${section}/${level}/${u.unit}/${c.n}`} className={'card class' + (done ? ' done' : '')}>
                  <div className="unit-n">{done ? '✓' : c.n}</div>
                  <div>
                    <h3>{tx(c.title)}</h3>
                    <span className="meta">{c.minutes} {t('class.minutes')}{done ? ` · ${t('class.done.yes')}` : ''}</span>
                  </div>
                </Link>
              );
            })}
          </div>
        </>
      ) : null}
    </div>
  );
}
