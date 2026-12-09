import { Link } from 'react-router-dom';
import { LEVELS } from '../config';
import { loadIndex } from '../content';
import { useI18n } from '../i18n';
import { useAsync } from './useAsync';

export function Home() {
  const { t, tx } = useI18n();
  const idx = useAsync(loadIndex, []);
  return (
    <>
      <section className="hero">
        {/* Our own illustration: a bookshop under the moon (public/hero.svg). */}
        <img className="hero-art" src="./hero.svg" width="1216" height="470" alt="" aria-hidden="true" />
        <div className="hero-text">
          <span className="eyebrow">{t('hero.eyebrow')}</span>
          <h1>{t('hero.title')}</h1>
          <p>{t('hero.text')}</p>
          <div className="cta">
            <Link className="btn gold" to="/a1/0/1">{t('hero.cta1')}</Link>
            <Link className="btn outline" to="/prices">{t('hero.cta2')}</Link>
          </div>
        </div>
      </section>

      <section className="how">
        <h2>{t('home.levels')}</h2>
        <div className="cards levels">
          {LEVELS.map((l) => {
            const n = idx.data?.units.filter((u) => u.level === l.id).length ?? 0;
            const body = (
              <>
                <div className="lvl">{l.label}</div>
                <div className="lvl-name">{tx(l.name)}</div>
                <div className="lvl-meta">{idx.loading ? '…' : n > 0 ? `${n} ${t('level.units').toLowerCase()}` : t('level.soon')}</div>
              </>
            );
            return n > 0 ? (
              <Link key={l.id} to={`/${l.id}`} className="card level">{body}</Link>
            ) : (
              <div key={l.id} className="card level off" aria-disabled="true">{body}</div>
            );
          })}
        </div>
      </section>

      <section className="how">
        <h2>{t('home.two')}</h2>
        <div className="cards three">
          <div className="card plain"><h3>{t('home.live')}</h3><p>{t('home.live.text')}</p></div>
          <div className="card plain"><h3>{t('home.self')}</h3><p>{t('home.self.text')}</p></div>
          <div className="card plain"><h3>{t('home.script')}</h3><p>{t('home.script.text')}</p></div>
        </div>
      </section>
    </>
  );
}
