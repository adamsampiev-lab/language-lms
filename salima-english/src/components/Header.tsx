import { Link, NavLink } from 'react-router-dom';
import { APP } from '../config';
import { useI18n } from '../i18n';

export function Header() {
  const { t, lang, setLang } = useI18n();
  return (
    <header className="header">
      <Link to="/" className="brand" aria-label={APP.name}>
        <span className="brand-mark">S</span>
        <span className="brand-name">{APP.name}</span>
      </Link>
      <nav className="nav" aria-label="Main">
        <NavLink to="/kids">{t('nav.kids')}</NavLink>
        <NavLink to="/adults">{t('nav.adults')}</NavLink>
        <NavLink to="/prices" className="nav-prices">{t('nav.prices')}</NavLink>
        <NavLink to="/live">{t('nav.join')}</NavLink>
        <NavLink to="/homework">{t('nav.homework')}</NavLink>
        {/* DEMO: the tutor area is reachable by everyone for now; the real app puts a login in front of it. */}
        <NavLink to="/tutor" className="nav-tutor">{t('tutor.link')}</NavLink>
        <div className="lang" role="group" aria-label="Language">
          {APP.languages.map((l) => (
            <button key={l} className={l === lang ? 'on' : ''} aria-pressed={l === lang} onClick={() => setLang(l)}>
              {l.toUpperCase()}
            </button>
          ))}
        </div>
      </nav>
    </header>
  );
}
