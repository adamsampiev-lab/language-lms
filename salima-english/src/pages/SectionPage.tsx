import { Link, useParams } from 'react-router-dom';
import { sectionById } from '../config';
import { loadIndex } from '../content';
import { useI18n } from '../i18n';
import { Crumbs } from './Crumbs';
import { useAsync } from './useAsync';

export default function SectionPage() {
  const { section = '' } = useParams();
  const { t, tx } = useI18n();
  const cfg = sectionById(section);
  const idx = useAsync(loadIndex, []);
  if (!cfg) return <p className="state">404</p>;
  return (
    <div className="page">
      <Crumbs items={[{ label: tx(cfg.title) }]} />
      <h1>{tx(cfg.title)}</h1>
      <p className="lead">{tx(cfg.blurb)}</p>
      <h2>{t('section.levels')}</h2>
      <div className="cards levels">
        {cfg.levels.map((l) => {
          const n = idx.data?.units.filter((u) => u.section === cfg.id && u.level === l.id).length ?? 0;
          const body = (
            <>
              <div className="lvl">{tx(l.label)}</div>
              <div className="lvl-name">{tx(l.name)}</div>
              <div className="lvl-meta">{idx.loading ? '…' : n > 0 ? `${n} ${t('level.units').toLowerCase()}` : t('soon')}</div>
            </>
          );
          return n > 0 ? (
            <Link key={l.id} to={`/${cfg.id}/${l.id}`} className="card level">{body}</Link>
          ) : (
            <div key={l.id} className="card level off" aria-disabled="true">{body}</div>
          );
        })}
      </div>
    </div>
  );
}
