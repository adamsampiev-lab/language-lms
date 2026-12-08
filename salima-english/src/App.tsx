import { lazy, Suspense } from 'react';
import { Route, Routes, useLocation } from 'react-router-dom';
import { Header } from './components/Header';
import { Footer } from './components/Footer';
import { Home } from './pages/Home';
import { useI18n } from './i18n';

// Inner pages load on demand so the home page stays small and quick.
const SectionPage = lazy(() => import('./pages/SectionPage'));
const LevelPage = lazy(() => import('./pages/LevelPage'));
const UnitPage = lazy(() => import('./pages/UnitPage'));
const ClassPage = lazy(() => import('./pages/ClassPage'));
const PricesPage = lazy(() => import('./pages/PricesPage'));
const JoinPage = lazy(() => import('./pages/live/JoinPage'));
const FollowPage = lazy(() => import('./pages/live/FollowPage'));
// Tutor area (demo): loaded only when opened, so students never download it.
const TutorLayout = lazy(() => import('./pages/tutor/TutorLayout'));
const Dashboard = lazy(() => import('./pages/tutor/Dashboard'));
const Students = lazy(() => import('./pages/tutor/Students'));
const LiveClasses = lazy(() => import('./pages/tutor/LiveClasses'));
const LiveSession = lazy(() => import('./pages/tutor/LiveSession'));
const LessonsAdmin = lazy(() => import('./pages/tutor/LessonsAdmin'));
const HomeworkReview = lazy(() => import('./pages/tutor/HomeworkReview'));
const HomeworkPage = lazy(() => import('./pages/HomeworkPage'));

export function App() {
  const { t } = useI18n();
  const loc = useLocation();
  // Kids pages get a rounder, more playful theme.
  const theme = loc.pathname.startsWith('/kids') ? 'kids' : 'adults';
  return (
    <div className="app" data-theme={theme}>
      <Header />
      <main>
        <Suspense fallback={<p className="state">{t('loading')}</p>}>
          <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/prices" element={<PricesPage />} />
            <Route path="/homework" element={<HomeworkPage />} />
            <Route path="/live" element={<JoinPage />} />
            <Route path="/live/:code" element={<FollowPage />} />
            <Route path="/tutor" element={<TutorLayout />}>
              <Route index element={<Dashboard />} />
              <Route path="students" element={<Students />} />
              <Route path="live" element={<LiveClasses />} />
              <Route path="live/:id" element={<LiveSession />} />
              <Route path="homework" element={<HomeworkReview />} />
              <Route path="lessons" element={<LessonsAdmin />} />
            </Route>
            <Route path="/:section" element={<SectionPage />} />
            <Route path="/:section/:level" element={<LevelPage />} />
            <Route path="/:section/:level/:unit" element={<UnitPage />} />
            <Route path="/:section/:level/:unit/:cls" element={<ClassPage />} />
          </Routes>
        </Suspense>
      </main>
      <Footer />
    </div>
  );
}
