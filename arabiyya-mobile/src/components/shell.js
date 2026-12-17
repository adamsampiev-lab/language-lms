import { jsx as _jsx, jsxs as _jsxs } from "react/jsx-runtime";
// The frame around every screen, in the Çay & Türkçe style: a white top bar
// (logo + name, Words, display sheet, settings), a grey mode strip, then the page.
// Plus the small shared pieces: page width, breadcrumbs, eyebrow, tag, panel, pill toggle.
import { BoardHost } from './Board';
import { useEffect, useState } from 'react';
import { APP } from '../config';
import { useI18n } from '../i18n';
import { go, useRoute } from '../router';
import { setSetting, useSettings } from '../store';
import { Icon } from './ui';
export function Shell({ children, banner = true }) {
    const { t } = useI18n();
    const s = useSettings();
    const [sheet, setSheet] = useState(false);
    const { parts } = useRoute();
    return (_jsxs("div", { className: "shell", children: [_jsx("header", { className: "appbar", children: _jsxs("div", { className: "appbar-in", children: [_jsxs("a", { className: "brand", href: "#/", children: [_jsx(BrandMark, {}), _jsx(AppName, {})] }), _jsx("span", { className: "spacer" }), _jsx("button", { className: "icon-btn accent wide-only", onClick: () => go('/words'), "aria-label": t('words'), title: t('words'), children: _jsx(Icon, { name: "openbook" }) }), _jsx("button", { className: "icon-btn", onClick: () => setSheet(true), "aria-label": t('settingsSheet'), title: t('settingsSheet'), children: _jsx(Icon, { name: "tune" }) }), _jsx("button", { className: "icon-btn", onClick: () => go('/settings'), "aria-label": t('profile'), title: t('profile'), children: _jsx(Icon, { name: "account" }) })] }) }), banner && (_jsx("div", { className: "modebar", children: _jsxs("div", { className: "page-w modebar-in", children: [_jsxs("div", { className: "seg", role: "tablist", children: [_jsx("span", { className: `seg-thumb ${s.mode === 'tutor' ? 'end' : ''}` }), _jsx("button", { role: "tab", "aria-selected": s.mode === 'self', className: s.mode === 'self' ? 'on' : '', onClick: () => setSetting('mode', 'self'), children: t('modeSelf') }), _jsx("button", { role: "tab", "aria-selected": s.mode === 'tutor', className: s.mode === 'tutor' ? 'on' : '', onClick: () => setSetting('mode', 'tutor'), children: t('modeTutor') })] }), _jsx("span", { className: "modebar-text wide-only", children: s.mode === 'tutor' ? t('bannerTutor') : t('bannerSelf') })] }) })), _jsx("main", { className: "page-w page enter", children: children }, parts.join('/')), _jsx(TabBar, { route: parts[0] ?? '' }), sheet && _jsx(DisplaySheet, { onClose: () => setSheet(false) }), _jsx(BoardHost, {})] }));
}
/** Phone-style bottom tabs (hidden on wide screens, where the top bar has the links). */
function TabBar({ route }) {
    const { t } = useI18n();
    const { mode } = useSettings();
    const tabs = [
        ['/', 'home', t('home'), ['']],
        ['/course', 'book', t('course'), ['course', 'book', 'unit', 'lesson']],
        ['/words', 'cards', t('words'), ['words']],
        ['/grammar', 'grammar', t('grammar'), ['grammar']],
        mode === 'tutor' ? ['/live', 'video', t('liveShort'), ['live']] : ['/settings', 'person', t('profile'), ['settings']],
    ];
    return (_jsx("nav", { className: "tabbar", children: tabs.map(([href, icon, label, routes]) => {
            const on = routes.includes(route);
            return (_jsxs("a", { href: '#' + href, className: on ? 'on' : '', "aria-current": on ? 'page' : undefined, children: [_jsx("span", { className: "tab-ico", children: _jsx(Icon, { name: icon }) }), _jsx("span", { className: "tab-label", children: label })] }, href));
        }) }));
}
export function BrandMark({ size = 32 }) {
    return (_jsx("span", { className: "mark", style: { width: size, height: size, fontSize: size * 0.62 }, "aria-hidden": "true", children: "\u064A" }));
}
/** "Yusr يُسر": Latin name in ink, Arabic name in the accent colour (like the red "&"). */
export function AppName({ size = 19 }) {
    const { lang } = useI18n();
    const latin = lang === 'ru' ? APP.nameRu : APP.name;
    return (_jsxs("span", { className: "app-name", style: { fontSize: size }, children: [lang !== 'ar' && _jsxs("span", { children: [latin, " "] }), _jsx("span", { className: "accent ar-name", children: APP.nameAr })] }));
}
const LANGS = [
    { id: 'ar', label: 'AR' },
    { id: 'en', label: 'EN' },
    { id: 'ru', label: 'RU' },
];
/** Bottom sheet with the quick switches: language, vowel marks, light/dark. */
function DisplaySheet({ onClose }) {
    const { t } = useI18n();
    const s = useSettings();
    const dark = useIsDark();
    useEffect(() => {
        const k = (e) => e.key === 'Escape' && onClose();
        addEventListener('keydown', k);
        return () => removeEventListener('keydown', k);
    }, [onClose]);
    return (_jsx("div", { className: "sheet-bg", onClick: onClose, children: _jsxs("div", { className: "sheet", onClick: (e) => e.stopPropagation(), role: "dialog", children: [_jsx("span", { className: "sheet-handle" }), _jsx(Row, { label: t('lang'), children: _jsx(PillToggle, { options: LANGS.map((l) => [l.id, l.label]), value: s.lang, onChange: (v) => setSetting('lang', v) }) }), _jsx(Row, { label: t('harakat'), children: _jsx(PillToggle, { options: [
                            [true, t('on')],
                            [false, t('off')],
                        ], value: s.harakat, onChange: (v) => setSetting('harakat', v) }) }), _jsx(Row, { label: t('translation'), children: _jsx(PillToggle, { options: [
                            [true, t('on')],
                            [false, t('off')],
                        ], value: s.translation, onChange: (v) => setSetting('translation', v) }) }), _jsx(Row, { label: t('appearance'), children: _jsx(PillToggle, { dense: true, options: [
                            ['light', '☀ ' + t('light')],
                            ['dark', '☾ ' + t('dark')],
                        ], value: dark ? 'dark' : 'light', onChange: (v) => setSetting('theme', v) }) })] }) }));
}
function Row({ label, children }) {
    return (_jsxs("div", { className: "sheet-row", children: [_jsx("span", { children: label }), children] }));
}
const media = typeof matchMedia === 'function' ? matchMedia('(prefers-color-scheme: dark)') : null;
export function useIsDark() {
    const { theme } = useSettings();
    const [sys, setSys] = useState(media?.matches ?? false);
    useEffect(() => {
        if (!media)
            return;
        const f = () => setSys(media.matches);
        media.addEventListener('change', f);
        return () => media.removeEventListener('change', f);
    }, []);
    return theme === 'dark' || (theme === 'system' && sys);
}
/** Keeps <html data-theme> in step with the setting. */
export function useTheme() {
    const dark = useIsDark();
    useEffect(() => {
        document.documentElement.dataset.theme = dark ? 'dark' : 'light';
        document.querySelector('meta[name=theme-color]')?.setAttribute('content', '#0B0B0B');
    }, [dark]);
}
export function PillToggle({ options, value, onChange, dense, }) {
    return (_jsx("div", { className: `pills ${dense ? 'dense' : ''}`, children: options.map(([v, label]) => (_jsx("button", { className: v === value ? 'on' : '', "aria-pressed": v === value, onClick: () => onChange(v), children: label }, String(v)))) }));
}
/** "Home › Book 1 › Unit 1" */
export function Crumbs({ items }) {
    return (_jsx("nav", { className: "crumbs", children: items.map(([label, href], i) => (_jsxs("span", { children: [i > 0 && _jsx("span", { className: "sep", children: "\u203A" }), href ? _jsx("a", { href: '#' + href, children: label }) : _jsx("span", { children: label })] }, i))) }));
}
export const Eyebrow = ({ children }) => _jsx("div", { className: "eyebrow", children: children });
export const Tag = ({ children }) => _jsx("span", { className: "ctag", children: children });
export function Panel({ children, onClick, className = '', }) {
    if (onClick)
        return (_jsx("button", { className: `panel tap ${className}`, onClick: onClick, children: children }));
    return _jsx("div", { className: `panel ${className}`, children: children });
}
/** Grey "YOU" box with the self-study instruction. */
export function InstructionBox({ text }) {
    const { t } = useI18n();
    return (_jsxs("div", { className: "ibox", children: [_jsx("span", { className: "ibox-tag", children: t('you') }), _jsx("span", { children: text })] }));
}
export function Footer() {
    const { t } = useI18n();
    return (_jsxs("footer", { className: "foot", children: [_jsxs("span", { children: ["\u00A9 2026 ", APP.name] }), _jsx("a", { href: "#/words", children: t('words') }), _jsx("a", { href: "#/settings", children: t('profile') })] }));
}
