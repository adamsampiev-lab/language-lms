import { Link } from 'react-router-dom';
import { SECTIONS } from '../config';
import { useI18n } from '../i18n';

export function Home() {
  const { t, tx } = useI18n();
  return (
    <>
      <section className="hero">
        {/* Our own illustration: an Ingush battle tower with stone houses (public/hero.svg). */}
        <img className="hero-art" src="./hero.svg" width="1216" height="470" alt="" aria-hidden="true" />
        <div className="hero-text">
          <span className="eyebrow">{t('hero.eyebrow')}</span>
          <h1>{t('hero.title')}</h1>
          <p>{t('hero.text')}</p>
          <div className="cta">
            <Link className="btn gold" to="/kids/alphabet/1/1">{t('hero.cta1')}</Link>
            <Link className="btn outline" to="/prices">{t('hero.cta2')}</Link>
          </div>
        </div>
      </section>

      <section className="cards two">
        {SECTIONS.map((s) => (
          <Link key={s.id} to={`/${s.id}`} className="card section-card" data-kind={s.id}>
            <div className="card-art" aria-hidden="true">{s.id === 'kids' ? 'ABC' : 'Aa'}</div>
            <div>
              <h2>{tx(s.title)}</h2>
              <p>{tx(s.blurb)}</p>
              <span className="levels-line">{s.levels.map((l) => tx(l.label)).join(' · ')} →</span>
            </div>
          </Link>
        ))}
      </section>

      <section className="how">
        <h2>{t('home.two')}</h2>
        <div className="cards three">
          <div className="card plain"><h3>{t('home.live')}</h3><p>{t('home.live.text')}</p></div>
          <div className="card plain"><h3>{t('home.self')}</h3><p>{t('home.self.text')}</p></div>
          <div className="card plain"><h3>{t('home.family')}</h3><p>{t('home.family.text')}</p></div>
        </div>
      </section>
    </>
  );
}
