import { Fragment as _Fragment, jsx as _jsx, jsxs as _jsxs } from "react/jsx-runtime";
// Home: photo hero card with "Continue", then the four books as level cards, then Words.
import { openBoard } from '../components/Board';
import { loadIndex, useLoad } from '../content';
import { useI18n } from '../i18n';
import { useProgress, useSettings } from '../store';
import { go } from '../router';
import { Icon } from '../components/ui';
import { Eyebrow, Footer, Panel, Shell } from '../components/shell';
import { KIND } from '../strings';
import { imgUrl } from '../content';
export function Home() {
    const { t, tx, lang } = useI18n();
    const idx = useLoad(loadIndex, []);
    const prog = useProgress();
    const { mode, lessonLink } = useSettings();
    if (!idx)
        return _jsx(Shell, { children: _jsx(Skeleton, {}) });
    const last = prog.last;
    const unit = idx.units.find((u) => u.id === (last?.unit ?? 'b1u01')) ?? idx.units[0];
    const lesson = unit.lessons.find((l) => l.n === (last?.lesson ?? 1)) ?? unit.lessons[0];
    return (_jsxs(Shell, { children: [_jsxs("div", { className: "hero panel", children: [_jsx("div", { className: "hero-img", children: _jsx("img", { src: imgUrl('b1u01', 'p28_0'), alt: "", width: 480, height: 360, fetchPriority: "high", decoding: "async" }) }), _jsxs("div", { className: "hero-body", children: [_jsx(Eyebrow, { children: "Yusr \u00B7 \u064A\u064F\u0633\u0631" }), _jsx("h1", { className: "display", children: t('heroTitle') }), _jsx("p", { className: "lead", children: t('heroText') }), _jsxs("div", { className: "btn-row", children: [_jsxs("button", { className: "btn", onClick: () => go(`/lesson/${unit.id}/${lesson.n}?s=${last?.step ?? 0}`), children: [t('continue'), ": ", t('unit'), " ", unit.n, " \u00B7 ", t('lesson'), " ", lesson.n, " \u00B7 ", KIND[lesson.kind][lang]] }), _jsxs("button", { className: "btn ghost", onClick: () => go('/words'), children: [_jsx(Icon, { name: "cards" }), " ", t('words')] })] })] })] }), mode === 'tutor' && (_jsxs(Panel, { className: "feature live-feature", onClick: () => go('/live'), children: [_jsx("span", { className: "feature-icon live-dot", children: _jsx(Icon, { name: "video" }) }), _jsxs("span", { className: "feature-t", children: [_jsx("span", { className: "feature-title", children: t('live') }), _jsx("span", { className: "muted", children: lessonLink ? lessonLink.replace(/^https?:\/\//, '').slice(0, 40) : t('liveCardText') })] }), _jsx("span", { className: "accent flip", children: _jsx(Icon, { name: "arrow" }) })] })), _jsxs("div", { className: "h2-row", children: [_jsx("h2", { children: t('chooseBook') }), _jsx("span", { className: "muted", children: t('levels') })] }), _jsx("div", { className: "level-grid", children: idx.books.map((b) => {
                    const units = idx.units.filter((u) => u.book === b.n);
                    const ready = units.filter((u) => u.ready).length;
                    const pages = units.filter((u) => !u.ready && u.pages).length;
                    const total = units.filter((u) => u.ready).reduce((n, u) => n + u.lessons.length, 0);
                    const done = units.filter((u) => u.ready).reduce((n, u) => n + u.lessons.filter((l) => prog.done[`${u.id}/${l.n}`]).length, 0);
                    return (_jsxs(Panel, { className: "level", onClick: () => go(`/book/${b.n}`), children: [_jsxs("span", { className: "level-n", children: [t('book'), " ", b.n] }), _jsx("span", { className: "muted", children: tx(b.level) }), total > 0 && (_jsx("span", { className: "meter", "aria-label": `${done}/${total}`, children: _jsx("span", { style: { width: `${Math.max(4, (done / total) * 100)}%` } }) })), _jsx("span", { className: "level-go", children: ready || pages ? (_jsxs(_Fragment, { children: [ready > 0 && `${ready} ${ready === 1 ? t('unitReady1') : t('unitsReady')}`, ready > 0 && pages > 0 && ' + ', pages > 0 && `${pages} ${t('pagesReady')}`, " ", _jsx(Icon, { name: "arrow" })] })) : (_jsx("span", { className: "muted", children: t('soon') })) })] }, b.n));
                }) }), _jsxs(Panel, { className: "feature", onClick: () => go('/words'), children: [_jsx("span", { className: "feature-icon", children: _jsx(Icon, { name: "openbook" }) }), _jsxs("span", { className: "feature-t", children: [_jsx("span", { className: "feature-title", children: t('words') }), _jsx("span", { className: "muted", children: t('wordsCardText') })] }), _jsx("span", { className: "accent flip", children: _jsx(Icon, { name: "arrow" }) }), _jsx(LevelChips, { books: idx.books.map((b) => b.n), label: t('book'), onPick: (n) => (sessionStorage.setItem('wunit', 'b' + n), go('/words')) })] }), _jsxs(Panel, { className: "feature", onClick: () => go('/grammar'), children: [_jsx("span", { className: "feature-icon", children: _jsx(Icon, { name: "grammar" }) }), _jsxs("span", { className: "feature-t", children: [_jsx("span", { className: "feature-title", children: t('grammar') }), _jsx("span", { className: "muted", children: t('grammarCardText') })] }), _jsx("span", { className: "accent flip", children: _jsx(Icon, { name: "arrow" }) }), _jsx(LevelChips, { books: idx.books.map((b) => b.n), label: t('book'), onPick: (n) => (sessionStorage.setItem('gbook', String(n)), go('/grammar')) })] }), _jsxs(Panel, { className: "feature board-feature", onClick: () => openBoard('free', t('boardFree')), children: [_jsx("span", { className: "feature-icon", children: _jsx(Icon, { name: "board" }) }), _jsxs("span", { className: "feature-t", children: [_jsx("span", { className: "feature-title", children: t('board') }), _jsx("span", { className: "muted", children: t('boardCardText') })] }), _jsx("span", { className: "accent flip", children: _jsx(Icon, { name: "arrow" }) })] }), _jsx(Footer, {})] }));
}
function LevelChips({ books, label, onPick }) {
    return (_jsx("span", { className: "lvl-chips", children: books.map((n) => (_jsx("button", { type: "button", className: "lvl-chip", "aria-label": `${label} ${n}`, onClick: (e) => (e.stopPropagation(), onPick(n)), children: n }, n))) }));
}
function Skeleton() {
    return (_jsxs("div", { className: "skel-wrap", "aria-hidden": "true", children: [_jsx("div", { className: "skel hero-skel" }), _jsx("div", { className: "skel line" }), _jsx("div", { className: "level-grid", children: [0, 1, 2, 3].map((i) => (_jsx("div", { className: "skel card-skel" }, i))) })] }));
}
