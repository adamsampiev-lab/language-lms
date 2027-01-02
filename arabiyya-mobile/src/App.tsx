// Routes: / (home), /book/1, /unit/b1u01, /lesson/b1u01/3?s=0, /words
// Every screen sits in the same Shell (top bar + mode strip), as in Çay & Türkçe.
import { lazy, Suspense, useEffect } from 'react';
import { go, useRoute } from './router';
import { useDocumentLang } from './i18n';
import { useContentVersion } from './content';
import { useNeedsLevel } from './level';
import { useTheme } from './components/shell';
import { Home } from './pages/Home';
import './lessontime';
import { ErrorBoundary, NotFound } from './components/NotFound';
const BookPage = lazy(() => import('./pages/Course').then((m) => ({ default: m.BookPage })));
const UnitPage = lazy(() => import('./pages/UnitPage').then((m) => ({ default: m.UnitPage })));
const LessonPage = lazy(() => import('./pages/LessonPage').then((m) => ({ default: m.LessonPage })));
const Words = lazy(() => import('./pages/Words').then((m) => ({ default: m.Words })));
const Grammar = lazy(() => import('./pages/Grammar').then((m) => ({ default: m.Grammar })));
const Forms = lazy(() => import('./pages/Forms').then((m) => ({ default: m.Forms })));
const Account = lazy(() => import('./pages/Account').then((m) => ({ default: m.Account })));
const Pricing = lazy(() => import('./pages/Pricing').then((m) => ({ default: m.Pricing })));
const Users = lazy(() => import('./pages/Users').then((m) => ({ default: m.Users })));
const Payments = lazy(() => import('./pages/Payments').then((m) => ({ default: m.Payments })));
const Commission = lazy(() => import('./pages/Commission').then((m) => ({ default: m.Commission })));
const MyBill = lazy(() => import('./pages/Commission').then((m) => ({ default: m.MyBill })));
const Terms = lazy(() => import('./pages/Terms').then((m) => ({ default: m.Terms })));
const Join = lazy(() => import('./pages/Join').then((m) => ({ default: m.Join })));
const Studio = lazy(() => import('./pages/Studio').then((m) => ({ default: m.Studio })));
const Invite = lazy(() => import('./pages/Invite').then((m) => ({ default: m.Invite })));
const Calendar = lazy(() => import('./pages/Calendar').then((m) => ({ default: m.Calendar })));
const Inbox = lazy(() => import('./pages/Inbox').then((m) => ({ default: m.Inbox })));
const Signup = lazy(() => import('./pages/Signup').then((m) => ({ default: m.Signup })));
const Level = lazy(() => import('./pages/Level').then((m) => ({ default: m.Level })));
const Signups = lazy(() => import('./pages/Signups').then((m) => ({ default: m.Signups })));
const Live = lazy(() => import('./pages/Live').then((m) => ({ default: m.Live })));

export function App() {
  const { parts } = useRoute();
  const version = useContentVersion();
  return (
    <ErrorBoundary reset={parts.join('/')}>
      <Suspense fallback={<div className="loading" />}>
        <Routes key={version} />
      </Suspense>
    </ErrorBoundary>
  );
}

/** ?s= of a lesson: a step number, «hw» = the homework (-1), «rule» or nothing = the start (-2). */
const stepParam = (s: string | null) => (s === 'hw' ? -1 : !s || s === 'rule' ? -2 : Number(s) || 0);

function Routes() {
  useDocumentLang();
  useTheme();
  const { parts, query } = useRoute();
  const [r, a, b] = parts;
  const newcomer = useNeedsLevel();
  const path = parts.join('/');
  useEffect(() => {
    if (r !== 'lesson') window.scrollTo(0, 0);
  }, [path, r]);
  // a newcomer on the way to the lessons: first the level test
  if (newcomer && ['course', 'book', 'unit', 'lesson'].includes(r)) return <Redirect to="/level" />;
  if (r === 'course' || r === 'book') return <BookPage n={Number(a) || Number(sessionStorage.getItem('book')) || 1} />;
  if (r === 'unit' && a) return <UnitPage id={a} />;
  if (r === 'lesson' && a) return <LessonPage unit={a} n={/^\d+$/.test(b ?? '') ? Number(b) : 1} step={stepParam(query.get('s'))} />;
  // book page scans are not part of the app (owner 2026-12-17: nothing may look like it comes from the book):
  // an old /pages/... address opens the lesson (or the unit) instead
  if (r === 'pages') return <Redirect to={a && Number(b) ? `/lesson/${a}/${Number(b)}` : a ? `/unit/${a}` : '/'} />;
  if (r === 'words') return <Words id={a} />;
  if (r === 'grammar') return <Grammar id={a} />;
  if (r === 'forms') return <Forms id={a} />;
  if (r === 'settings') return <Redirect to="/account" />; // old links: the settings are in the top bar
  if (r === 'live') return <Live />;
  if (r === 'account') return <Account />;
  if (r === 'pricing') return <Pricing />;
  if (r === 'users') return <Users key="all" />;
  if (r === 'students') return <Users key="own" own />;
  if (r === 'payments') return <Payments />;
  if (r === 'commission') return <Commission />;
  if (r === 'bill') return <MyBill />;
  if (r === 'terms') return <Terms />;
  if (r === 'studio') return <Studio parts={parts.slice(1)} />;
  if (r === 'tasks') return <Redirect to="/inbox" />; // old links: given homework and replies are in the inbox
  if (r === 'join') return <Join code={a ?? ''} />;
  if (r === 'invite') return <Invite code={a ?? ''} />;
  if (r === 'signup' && a) return <Signup tutorUid={a} />;
  if (r === 'signups') return <Signups />;
  if (r === 'level') return <Level />;
  if (r === 'inbox') return <Inbox />;
  if (r === 'calendar') return <Calendar />;
  if (!r) return <Home />;
  return <NotFound />;
}

function Redirect({ to }: { to: string }) {
  useEffect(() => go(to, true), [to]);
  return null;
}
