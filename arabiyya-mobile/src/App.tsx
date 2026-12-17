// Routes: / (home), /book/1, /unit/b1u01, /lesson/b1u01/3?s=0, /pages/b1u01/3, /words, /settings
// Every screen sits in the same Shell (top bar + mode strip), as in Çay & Türkçe.
import { useEffect } from 'react';
import { useRoute } from './router';
import { useDocumentLang } from './i18n';
import { useTheme } from './components/shell';
import { Home } from './pages/Home';
import { BookPage } from './pages/Course';
import { UnitPage } from './pages/UnitPage';
import { LessonPage } from './pages/LessonPage';
import { PagesView } from './pages/PagesView';
import { Words } from './pages/Words';
import { Grammar } from './pages/Grammar';
import { SettingsPage } from './pages/SettingsPage';

export function App() {
  useDocumentLang();
  useTheme();
  const { parts, query } = useRoute();
  const [r, a, b] = parts;
  const path = parts.join('/');
  useEffect(() => {
    if (r !== 'lesson') window.scrollTo(0, 0);
  }, [path, r]);
  if (r === 'course' || r === 'book') return <BookPage n={Number(a) || Number(sessionStorage.getItem('book')) || 1} />;
  if (r === 'unit' && a) return <UnitPage id={a} />;
  if (r === 'lesson' && a) return <LessonPage unit={a} n={Number(b) || 1} step={Number(query.get('s')) || 0} />;
  if (r === 'pages' && a) return <PagesView unit={a} lesson={Number(b) || 0} at={Number(query.get('p')) || 0} />;
  if (r === 'words') return <Words />;
  if (r === 'grammar') return <Grammar />;
  if (r === 'settings') return <SettingsPage />;
  return <Home />;
}
