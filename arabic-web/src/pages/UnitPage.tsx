import { Link, useParams } from 'react-router-dom';
import { levelById } from '../config';
import { backend } from '../backend';
import { classId, unitsFor } from '../content';
import { Title } from '../components/script';
import { useI18n } from '../i18n';
import { Crumbs } from './Crumbs';
import { useAsync } from './useAsync';

export default function UnitPage() {
  const { level = '', unit = '' } = useParams();
  const { t, tx } = useI18n();
  const lvl = levelById(level);
  const data = useAsync(async () => {
    const [units, done] = await Promise.all([unitsFor(level), backend.getDone()]);
    return { u: units.find((x) => x.unit === Number(unit)), done };
  }, [level, unit]);
  if (!lvl) return <p className="state">404</p>;
  const u = data.data?.u;
  return (
    <div className="page">
      <Crumbs items={[{ to: `/${level}`, label: lvl.label }, { label: `${unit}` }]} />
      {data.loading ? <p className="state">{t('loading')}</p> : null}
      {data.error || (!data.loading && !u) ? <p className="state">{t('error')}</p> : null}
      {u ? (
        <>
          <h1>{u.unit}. <Title v={u.title} /></h1>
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
              const done = data.data!.done.has(classId(level, u.unit, c.n));
              return (
                <Link key={c.n} to={`/${level}/${u.unit}/${c.n}`} className={'card class' + (done ? ' done' : '')}>
                  <div className="unit-n">{done ? '✓' : `${u.unit}.${c.n}`}</div>
                  <div>
                    <h3><Title v={c.title} /></h3>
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
