// Tutor area shell. DEMO: no sign-in yet; the real version puts a tutor login in front of this.
import { NavLink, Outlet } from 'react-router-dom';
import { backend } from '../../backend';
import { useI18n } from '../../i18n';
import { useStore } from './useStore';

export default function TutorLayout() {
  const { t } = useI18n();
  const [subs] = useStore(() => backend.listSubmissions(), []);
  const waiting = subs.filter((x) => x.status === 'sent').length;
  const reset = async () => {
    await backend.resetDemo();
    location.reload();
  };
  return (
    <div className="page tutor">
      <div className="demo-banner">{t('tutor.demo')}</div>
      <div className="tutor-layout">
        <nav className="tutor-nav" aria-label={t('tutor.title')}>
          <NavLink to="/tutor" end>{t('tutor.nav.dashboard')}</NavLink>
          <NavLink to="/tutor/students">{t('tutor.nav.students')}</NavLink>
          <NavLink to="/tutor/live">{t('tutor.nav.live')}</NavLink>
          <NavLink to="/tutor/homework">{t('tutor.nav.homework')}{waiting ? <span className="badge">{waiting}</span> : null}</NavLink>
          <NavLink to="/tutor/lessons">{t('tutor.nav.lessons')}</NavLink>
          <button className="btn ghost small" onClick={reset}>{t('tutor.reset')}</button>
        </nav>
        <div className="tutor-body">
          <Outlet />
        </div>
      </div>
    </div>
  );
}
