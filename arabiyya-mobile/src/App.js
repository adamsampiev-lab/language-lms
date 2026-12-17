import { jsx as _jsx } from "react/jsx-runtime";
// Routes: / (home), /book/1, /unit/b1u01, /lesson/b1u01/3?s=0, /pages/b1u01/3, /words, /settings
// Every screen sits in the same Shell (top bar + mode strip), as in Çay & Türkçe.
import { lazy, Suspense, useEffect } from 'react';
import { useRoute } from './router';
import { useDocumentLang } from './i18n';
import { useTheme } from './components/shell';
import { Home } from './pages/Home';
const BookPage = lazy(() => import('./pages/Course').then((m) => ({ default: m.BookPage })));
const UnitPage = lazy(() => import('./pages/UnitPage').then((m) => ({ default: m.UnitPage })));
const LessonPage = lazy(() => import('./pages/LessonPage').then((m) => ({ default: m.LessonPage })));
const PagesView = lazy(() => import('./pages/PagesView').then((m) => ({ default: m.PagesView })));
const Words = lazy(() => import('./pages/Words').then((m) => ({ default: m.Words })));
const Grammar = lazy(() => import('./pages/Grammar').then((m) => ({ default: m.Grammar })));
const SettingsPage = lazy(() => import('./pages/SettingsPage').then((m) => ({ default: m.SettingsPage })));
const Live = lazy(() => import('./pages/Live').then((m) => ({ default: m.Live })));
export function App() {
    return (_jsx(Suspense, { fallback: _jsx("div", { className: "loading" }), children: _jsx(Routes, {}) }));
}
function Routes() {
    useDocumentLang();
    useTheme();
    const { parts, query } = useRoute();
    const [r, a, b] = parts;
    const path = parts.join('/');
    useEffect(() => {
        if (r !== 'lesson')
            window.scrollTo(0, 0);
    }, [path, r]);
    if (r === 'course' || r === 'book')
        return _jsx(BookPage, { n: Number(a) || Number(sessionStorage.getItem('book')) || 1 });
    if (r === 'unit' && a)
        return _jsx(UnitPage, { id: a });
    if (r === 'lesson' && a)
        return _jsx(LessonPage, { unit: a, n: Number(b) || 1, step: Number(query.get('s')) || 0 });
    if (r === 'pages' && a)
        return _jsx(PagesView, { unit: a, lesson: Number(b) || 0, at: Number(query.get('p')) || 0 });
    if (r === 'words')
        return _jsx(Words, {});
    if (r === 'grammar')
        return _jsx(Grammar, {});
    if (r === 'settings')
        return _jsx(SettingsPage, {});
    if (r === 'live')
        return _jsx(Live, {});
    return _jsx(Home, {});
}
