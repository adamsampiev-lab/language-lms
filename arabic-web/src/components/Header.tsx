import { Link, NavLink } from 'react-router-dom';
import { APP, LANG_LABEL, LEVELS } from '../config';
import { useI18n } from '../i18n';

export function Header() {
  const { t, tx, lang, setLang } = useI18n();
  const name = tx(APP.name);
  return (
    <header className="header">
      <Link to="/" className="brand" aria-label={name}>
        <span className="brand-mark" lang="ar">ع</span>
        <span className="brand-name">{name}</span>
      </Link>
      <nav className="nav" aria-label="Main">
        {LEVELS.map((l) => (
          <NavLink key={l.id} to={`/${l.id}`}>{l.label}</NavLink>
        ))}
        <NavLink to="/prices" className="nav-prices">{t('nav.prices')}</NavLink>
        <NavLink to="/live">{t('nav.join')}</NavLink>
        <NavLink to="/homework">{t('nav.homework')}</NavLink>
        {/* DEMO: the tutor area is reachable by everyone for now; the real app puts a login in front of it. */}
        <NavLink to="/tutor" className="nav-tutor">{t('tutor.link')}</NavLink>
        <div className="lang" role="group" aria-label="Language">
          {APP.languages.map((l) => (
            <button key={l} className={l === lang ? 'on' : ''} aria-pressed={l === lang} onClick={() => setLang(l)}>
              {LANG_LABEL[l]}
            </button>
          ))}
        </div>
      </nav>
    </header>
  );
}
