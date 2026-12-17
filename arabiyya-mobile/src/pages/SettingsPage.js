import { jsx as _jsx, jsxs as _jsxs } from "react/jsx-runtime";
// Interface language, vowel marks, translations, Arabic text size, reset.
import { useI18n } from '../i18n';
import { resetProgress, setSetting, useSettings } from '../store';
import { Ar } from '../components/ui';
import { Crumbs, Panel, PillToggle, Shell } from '../components/shell';
const LANGS = [
    { id: 'ar', label: 'العربية' },
    { id: 'en', label: 'English' },
    { id: 'ru', label: 'Русский' },
];
export function SettingsPage() {
    const { t } = useI18n();
    const s = useSettings();
    return (_jsxs(Shell, { children: [_jsx(Crumbs, { items: [[t('home'), '/'], [t('profile')]] }), _jsx("h1", { className: "display page-title", children: t('profile') }), _jsxs(Panel, { className: "settings", children: [_jsxs("section", { className: "setting", children: [_jsx("h4", { children: t('lang') }), _jsx("div", { className: "seg", children: LANGS.map((l) => (_jsx("button", { className: s.lang === l.id ? 'on' : '', onClick: () => setSetting('lang', l.id), children: l.label }, l.id))) })] }), _jsxs("section", { className: "setting row", children: [_jsx("h4", { children: t('harakat') }), _jsx(Toggle, { on: s.harakat, set: (v) => setSetting('harakat', v) })] }), _jsx("div", { className: "preview", children: _jsx(Ar, { big: true, children: "\u0627\u0644\u0633\u064E\u0651\u0644\u0627\u0645\u064F \u0639\u064E\u0644\u064E\u064A\u0652\u0643\u064F\u0645\u0652" }) }), _jsxs("section", { className: "setting row", children: [_jsx("h4", { children: t('translation') }), _jsx(Toggle, { on: s.translation, set: (v) => setSetting('translation', v) })] }), _jsxs("section", { className: "setting row", children: [_jsx("h4", { children: t('appearance') }), _jsx(PillToggle, { dense: true, options: [
                                    ['light', '☀ ' + t('light')],
                                    ['dark', '☾ ' + t('dark')],
                                ], value: s.theme === 'dark' || (s.theme === 'system' && matchMedia('(prefers-color-scheme: dark)').matches) ? 'dark' : 'light', onChange: (v) => setSetting('theme', v) })] }), _jsxs("section", { className: "setting", children: [_jsx("h4", { children: t('textSize') }), _jsx("div", { className: "seg", children: [0.9, 1, 1.2, 1.4].map((v) => (_jsx("button", { className: s.arSize === v ? 'on' : '', onClick: () => setSetting('arSize', v), children: _jsx("span", { style: { fontSize: `${v}rem` }, className: "ar", children: "\u0623" }) }, v))) })] }), _jsxs("section", { className: "setting", children: [_jsx("h4", { children: t('install') }), _jsx("p", { className: "muted", children: t('installHint') })] }), _jsx("section", { className: "setting", children: _jsx("button", { className: "btn ghost danger", onClick: () => confirm(t('resetConfirm')) && resetProgress(), children: t('resetProgress') }) })] })] }));
}
function Toggle({ on, set }) {
    return (_jsx("button", { className: `toggle ${on ? 'on' : ''}`, role: "switch", "aria-checked": on, onClick: () => set(!on), children: _jsx("span", {}) }));
}
