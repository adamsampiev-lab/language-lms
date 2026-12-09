import { Link, useParams } from 'react-router-dom';
import { levelById } from '../config';
import { unitsFor } from '../content';
import { useI18n } from '../i18n';
import { Title } from '../components/script';
import { Crumbs } from './Crumbs';
import { useAsync } from './useAsync';

export default function LevelPage() {
  const { level = '' } = useParams();
  const { t, tx } = useI18n();
  const lvl = levelById(level);
  const units = useAsync(() => unitsFor(level), [level]);
  if (!lvl) return <p className="state">404</p>;
  return (
    <div className="page">
      <Crumbs items={[{ label: lvl.label }]} />
      <h1>{lvl.label} <small>{tx(lvl.name)}</small></h1>
      <h2>{t('level.units')}</h2>
      {units.loading ? <p className="state">{t('loading')}</p> : null}
      {units.error ? <p className="state">{t('error')}</p> : null}
      <div className="cards units">
        {units.data?.map((u) => (
          <Link key={u.unit} to={`/${level}/${u.unit}`} className="card unit">
            <div className="unit-n">{u.unit}</div>
            <div>
              <h3><Title v={u.title} /></h3>
              <p>{tx(u.summary)}</p>
              <span className="meta">{u.classes.length} {t('unit.classes').toLowerCase()}</span>
            </div>
          </Link>
        ))}
      </div>
    </div>
  );
}
