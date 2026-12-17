import { Fragment as _Fragment, jsx as _jsx, jsxs as _jsxs } from "react/jsx-runtime";
// Grammar: every unit's grammar lesson, book by book. Ready units open the lesson;
// units with scans open the book pages; the rest say "coming soon".
import { loadIndex, useLoad } from '../content';
import { useI18n } from '../i18n';
import { go } from '../router';
import { useProgress } from '../store';
import { Ar, Icon } from '../components/ui';
import { Crumbs, Footer, PillToggle, Shell } from '../components/shell';
import { useState } from 'react';
/** Isolates Arabic runs inside Russian/English text so quotes and commas stay in place. */
const AR_RUN = /([\u0600-\u06FF][\u0600-\u06FF\s/….]*[\u0600-\u06FF؟]|[\u0600-\u06FF])/g;
function Mixed({ text }) {
    return (_jsx(_Fragment, { children: text.split(AR_RUN).map((part, i) => i % 2 ? (_jsx("bdi", { dir: "rtl", className: "ar-in", children: part }, i)) : (part)) }));
}
export function Grammar() {
    const { t, tx, lang } = useI18n();
    const idx = useLoad(loadIndex, []);
    const prog = useProgress();
    const [book, setBook] = useState(() => Number(sessionStorage.getItem('gbook')) || 1);
    if (!idx)
        return _jsx(Shell, { children: null });
    const units = idx.units.filter((u) => u.book === book);
    return (_jsxs(Shell, { children: [_jsx(Crumbs, { items: [[t('home'), '/'], [t('grammar')]] }), _jsx("h1", { className: "display page-title", children: t('grammar') }), _jsx("div", { className: "book-switch", children: _jsx(PillToggle, { options: idx.books.map((b) => [b.n, `${t('book')} ${b.n}`]), value: book, onChange: (v) => (setBook(v), sessionStorage.setItem('gbook', String(v))) }) }), _jsx("div", { className: "glist", children: units.map((u) => {
                    const gl = u.lessons.filter((l) => l.kind === 'grammar');
                    const l = gl[0];
                    const ready = !!l && l.steps > 0;
                    const pages = !!l && !ready && !!u.pages;
                    const open = () => go(ready ? `/lesson/${u.id}/${l.n}` : `/pages/${u.id}/${l.n}`);
                    const generic = l && (!l.title.ru || l.title.ru === 'Грамматика');
                    return (_jsxs("button", { className: `grow-row ${ready || pages ? '' : 'dim'}`, disabled: !ready && !pages, onClick: open, children: [_jsx("span", { className: "g-n", children: u.n }), _jsxs("span", { className: "g-main", children: [_jsxs("span", { className: "g-unit", children: [t('unit'), " ", u.n, " \u00B7 ", _jsx(Ar, { children: u.title.ar ?? '' }), lang !== 'ar' && ` · ${tx(u.title)}`] }), _jsx("span", { className: "g-topic", children: l && !generic ? _jsx(Mixed, { text: tx(l.title).replace(/^Грамматика: |^Grammar: /, '') }) : ready || pages ? t('grammar') : t('soon') })] }), _jsx("span", { className: "g-go", children: prog.done[`${u.id}/${l?.n}`] ? _jsx(Icon, { name: "check" }) : ready ? _jsx(Icon, { name: "arrow" }) : pages ? _jsx(Icon, { name: "page" }) : null })] }, u.id));
                }) }), _jsx(Footer, {})] }));
}
