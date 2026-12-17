import { jsx as _jsx, jsxs as _jsxs } from "react/jsx-runtime";
// The original book pages for a lesson (or the whole unit when lesson = 0). Pinch to zoom.
import { useEffect, useRef } from 'react';
import { loadIndex, pageUrl, useLoad } from '../content';
import { useI18n } from '../i18n';
import { go } from '../router';
import { Icon } from '../components/ui';
import { Crumbs, Shell } from '../components/shell';
export function PagesView({ unit, lesson, at }) {
    const { t } = useI18n();
    const idx = useLoad(loadIndex, []);
    const box = useRef(null);
    useEffect(() => {
        if (at)
            document.getElementById(`pg-${at}`)?.scrollIntoView();
    }, [at, idx]);
    if (!idx)
        return _jsx("div", { className: "loading" });
    const u = idx.units.find((x) => x.id === unit);
    if (!u)
        return null;
    const l = u.lessons.find((x) => x.n === lesson);
    let pages = l?.pages ?? [];
    if (!pages.length && u.pages)
        for (let p = u.pages[0]; p <= u.pages[1]; p++)
            pages.push(p);
    const available = idx.books.find((b) => b.n === u.book)?.parts.find((p) => p.id === u.part)?.pagesAvailable;
    return (_jsxs(Shell, { children: [_jsx(Crumbs, { items: [
                    [t('home'), '/'],
                    [`${t('book')} ${u.book} · ${t('unit')} ${u.n}`, `/unit/${unit}`],
                    [lesson ? `${t('lesson')} ${lesson}` : t('bookPages')],
                ] }), _jsxs("div", { className: "h2-row", children: [_jsx("h1", { className: "display page-title", children: t('bookPages') }), l && l.steps > 0 && (_jsxs("button", { className: "btn small", onClick: () => go(`/lesson/${unit}/${lesson}`), children: [_jsx(Icon, { name: "play" }), " ", t('start')] }))] }), _jsx("div", { className: "pages-body", ref: box, children: available ? (pages.map((p) => _jsx("img", { id: `pg-${p}`, src: pageUrl(u.part, p), alt: `${t('page')} ${p}`, loading: "lazy" }, p))) : (_jsx("div", { className: "placeholder", children: t('soon') })) })] }));
}
