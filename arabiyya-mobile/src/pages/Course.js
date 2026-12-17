import { Fragment as _Fragment, jsx as _jsx, jsxs as _jsxs } from "react/jsx-runtime";
// One book: its units as cards (eyebrow, Arabic title, translation, lessons link).
import { loadIndex, useLoad } from '../content';
import { useI18n } from '../i18n';
import { useProgress } from '../store';
import { go } from '../router';
import { Ar, Icon } from '../components/ui';
import { Crumbs, Eyebrow, Footer, Panel, PillToggle, Shell } from '../components/shell';
export function BookPage({ n }) {
    const { t, tx, lang } = useI18n();
    const idx = useLoad(loadIndex, []);
    const prog = useProgress();
    if (!idx)
        return _jsx(Shell, { children: null });
    const b = idx.books.find((x) => x.n === n) ?? idx.books[0];
    sessionStorage.setItem('book', String(b.n));
    const units = idx.units.filter((u) => u.book === b.n);
    return (_jsxs(Shell, { children: [_jsx(Crumbs, { items: [[t('home'), '/'], [`${t('book')} ${b.n}`]] }), _jsxs("h1", { className: "display page-title", children: [t('book'), " ", b.n, " \u00B7 ", tx(b.level)] }), _jsx("div", { className: "book-switch", children: _jsx(PillToggle, { options: idx.books.map((x) => [x.n, String(x.n)]), value: b.n, onChange: (v) => go(`/book/${v}`, true) }) }), _jsx("div", { className: "cards-col", children: units.map((u) => {
                    const done = u.lessons.filter((l) => prog.done[`${u.id}/${l.n}`]).length;
                    const open = u.ready || !!u.pages;
                    return (_jsxs(Panel, { className: `unit-card ${open ? '' : 'dim'}`, onClick: () => go(`/unit/${u.id}`), children: [_jsxs(Eyebrow, { children: [t('book'), " ", u.book, " \u00B7 ", t('unit'), " ", u.n] }), _jsx(Ar, { className: "card-ar", children: u.title.ar ?? '' }), lang !== 'ar' && _jsx("span", { className: "card-sub", children: tx(u.title) }), _jsx("span", { className: "card-go", children: u.ready ? (_jsxs(_Fragment, { children: [u.lessons.length, " ", t('lessons').toLowerCase(), done > 0 && ` · ${done}/${u.lessons.length} ${t('doneShort').toLowerCase()}`, " ", _jsx(Icon, { name: "arrow" })] })) : u.pages ? (_jsxs(_Fragment, { children: [t('bookPages'), " ", _jsx(Icon, { name: "arrow" })] })) : (_jsx("span", { className: "muted", children: t('soon') })) })] }, u.id));
                }) }), _jsx(Footer, {})] }));
}
