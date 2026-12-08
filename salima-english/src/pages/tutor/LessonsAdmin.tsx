import { Link } from 'react-router-dom';
import { sectionById } from '../../config';
import { loadIndex } from '../../content';
import { useI18n } from '../../i18n';
import { useAsync } from '../useAsync';

export default function LessonsAdmin() {
  const { t, tx } = useI18n();
  const idx = useAsync(loadIndex, []);
  return (
    <>
      <h1>{t('tutor.nav.lessons')}</h1>
      <p className="note">{t('lessons.admin.note')}</p>
      <div className="list">
        {idx.data?.units.map((u) => {
          const sec = sectionById(u.section);
          return (
            <div className="card row" key={`${u.section}${u.level}${u.unit}`}>
              <div className="who-block">
                <strong>{sec ? tx(sec.title) : u.section} · {u.level.toUpperCase()} · {u.unit}. {tx(u.title)}</strong>
                <span className="meta">{u.classes.length} {t('unit.classes').toLowerCase()}</span>
              </div>
              <div className="actions">
                {u.classes.map((c) => (
                  <Link key={c.n} className="btn small ghost" to={`/${u.section}/${u.level}/${u.unit}/${c.n}`} title={tx(c.title)}>
                    {t('lessons.open')} {c.n}
                  </Link>
                ))}
              </div>
            </div>
          );
        })}
      </div>
    </>
  );
}
