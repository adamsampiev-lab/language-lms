// Screens and the bottom tab bar. Routes: / (continue), /course, /book/1, /unit/b1u01,
// /lesson/b1u01/3?s=0, /pages/b1u01/3, /words, /settings
import { useRoute } from './router';
import { useDocumentLang, useI18n } from './i18n';
import { Icon } from './components/ui';
import { Home } from './pages/Home';
import { Course } from './pages/Course';
import { UnitPage } from './pages/UnitPage';
import { LessonPage } from './pages/LessonPage';
import { PagesView } from './pages/PagesView';
import { Words } from './pages/Words';
import { SettingsPage } from './pages/SettingsPage';

export function App() {
  useDocumentLang();
  const { parts, query } = useRoute();
  const [r, a, b] = parts;
  const fullScreen = r === 'lesson' || r === 'pages';
  let screen;
  if (r === 'course') screen = <Course />;
  else if (r === 'unit' && a) screen = <UnitPage id={a} />;
  else if (r === 'lesson' && a) screen = <LessonPage unit={a} n={Number(b) || 1} step={Number(query.get('s')) || 0} />;
  else if (r === 'pages' && a) screen = <PagesView unit={a} lesson={Number(b) || 0} at={Number(query.get('p')) || 0} />;
  else if (r === 'words') screen = <Words />;
  else if (r === 'settings') screen = <SettingsPage />;
  else screen = <Home />;
  return (
    <div className={`app ${fullScreen ? 'full' : ''}`}>
      <main className="screen">{screen}</main>
      {!fullScreen && <TabBar active={r === 'unit' ? 'course' : r || 'home'} />}
    </div>
  );
}

function TabBar({ active }: { active: string }) {
  const { t } = useI18n();
  const tabs = [
    { id: 'home', href: '/', icon: 'home', label: t('continue') },
    { id: 'course', href: '/course', icon: 'book', label: t('course') },
    { id: 'words', href: '/words', icon: 'cards', label: t('words') },
    { id: 'settings', href: '/settings', icon: 'gear', label: t('profile') },
  ];
  return (
    <nav className="tabbar">
      {tabs.map((x) => (
        <a key={x.id} href={'#' + x.href} className={active === x.id ? 'on' : ''}>
          <Icon name={x.icon} />
          <span>{x.label}</span>
        </a>
      ))}
    </nav>
  );
}
