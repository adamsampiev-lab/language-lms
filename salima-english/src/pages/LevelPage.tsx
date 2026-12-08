import { Link, useParams } from 'react-router-dom';
import { sectionById } from '../config';
import { unitsFor } from '../content';
import { useI18n } from '../i18n';
import type { SectionId } from '../types';
import { Crumbs } from './Crumbs';
import { useAsync } from './useAsync';

export default function LevelPage() {
  const { section = '', level = '' } = useParams();
  const { t, tx } = useI18n();
  const cfg = sectionById(section);
  const lvl = cfg?.levels.find((l) => l.id === level);
  const units = useAsync(() => unitsFor(section as SectionId, level), [section, level]);
  if (!cfg || !lvl) return <p className="state">404</p>;
  return (
    <div className="page">
      <Crumbs items={[{ to: `/${cfg.id}`, label: tx(cfg.title) }, { label: tx(lvl.label) }]} />
      <h1>{tx(cfg.title)} · {tx(lvl.label)} <small>{tx(lvl.name)}</small></h1>
      <h2>{t('level.units')}</h2>
      {units.loading ? <p className="state">{t('loading')}</p> : null}
      {units.error ? <p className="state">{t('error')}</p> : null}
      <div className="cards units">
        {units.data?.map((u) => (
          <Link key={u.unit} to={`/${section}/${level}/${u.unit}`} className="card unit">
            <div className="unit-n">{u.unit}</div>
            <div>
              <h3>{tx(u.title)}</h3>
              <p>{tx(u.summary)}</p>
              <span className="meta">{u.classes.length} {t('unit.classes').toLowerCase()}</span>
            </div>
          </Link>
        ))}
      </div>
    </div>
  );
}
