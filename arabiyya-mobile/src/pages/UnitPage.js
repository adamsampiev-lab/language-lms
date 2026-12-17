import { Fragment as _Fragment, jsx as _jsx, jsxs as _jsxs } from "react/jsx-runtime";
// One unit: header, then numbered lesson cards with tags and "Open →".
import { loadIndex, useLoad } from '../content';
import { useI18n } from '../i18n';
import { useProgress } from '../store';
import { go } from '../router';
import { Ar, Icon, KIND_ICON } from '../components/ui';
import { Crumbs, Eyebrow, Footer, Panel, Shell, Tag } from '../components/shell';
import { KIND } from '../strings';
export function UnitPage({ id }) {
    const { t, tx, lang } = useI18n();
    const idx = useLoad(loadIndex, []);
    const prog = useProgress();
    if (!idx)
        return _jsx(Shell, { children: null });
    const u = idx.units.find((x) => x.id === id);
    if (!u)
        return _jsx(Shell, { children: "?" });
    return (_jsxs(Shell, { children: [_jsx(Crumbs, { items: [[t('home'), '/'], [`${t('book')} ${u.book}`, `/book/${u.book}`], [`${t('unit')} ${u.n}`]] }), _jsxs(Eyebrow, { children: [t('book'), " ", u.book, " \u00B7 ", t('unit'), " ", u.n] }), _jsx(Ar, { className: "unit-title", children: u.title.ar ?? '' }), lang !== 'ar' && _jsx("div", { className: "subtitle", children: tx(u.title) }), !u.ready && u.pages && _jsx("p", { className: "lead", children: t('pagesOnly') }), u.lessons.length > 0 ? (_jsxs(_Fragment, { children: [_jsx("h2", { className: "h2", children: t('lessons') }), _jsx("div", { className: "cards-col", children: u.lessons.map((l) => {
                            const done = prog.done[`${u.id}/${l.n}`];
                            const interactive = l.steps > 0;
                            return (_jsxs(Panel, { className: `lesson-card ${done ? 'is-done' : ''}`, onClick: () => interactive && go(`/lesson/${u.id}/${l.n}`), children: [_jsx("span", { className: "lesson-num", children: done ? _jsx(Icon, { name: "check" }) : l.n }), _jsxs("span", { className: "lesson-main", children: [_jsx("span", { className: "lesson-title", children: tx(l.title) || KIND[l.kind][lang] }), _jsxs("span", { className: "tags", children: [_jsxs(Tag, { children: [_jsx(Icon, { name: KIND_ICON[l.kind] }), " ", KIND[l.kind][lang]] }), interactive && (_jsxs(Tag, { children: [l.steps, " ", t('steps'), l.mins ? ` · ≈ ${l.mins} ${t('min')}` : ''] }))] }), _jsx("span", { className: "card-go", children: interactive ? (_jsxs(_Fragment, { children: [t('open'), " ", _jsx(Icon, { name: "arrow" })] })) : _jsx("span", { className: "muted", children: t('soon') }) })] })] }, l.n));
                        }) })] })) : (_jsx("p", { className: "lead", children: t('soon') })), _jsx(Footer, {})] }));
}
