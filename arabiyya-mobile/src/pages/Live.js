import { Fragment as _Fragment, jsx as _jsx, jsxs as _jsxs } from "react/jsx-runtime";
// Live lessons with a tutor, without a backend: the app opens the meeting in Zoom, Google Meet,
// Yandex Telemost, Jitsi, Telegram or WhatsApp. Students paste the link their tutor sent;
// tutors create a meeting in one tap and send the link to the student.
import { openBoard } from '../components/Board';
import { useState } from 'react';
import { TUTOR } from '../config';
import { useI18n } from '../i18n';
import { setSetting, useProgress, useSettings } from '../store';
import { Icon } from '../components/ui';
import { Eyebrow, Panel, PillToggle, Shell } from '../components/shell';
export const PLATFORMS = [
    { id: 'zoom', name: { ru: 'Zoom', en: 'Zoom', ar: 'زووم' }, color: '#2D8CFF', letter: 'Z', match: /zoom\.(us|com)/i, create: 'https://zoom.us/start/videomeeting' },
    { id: 'meet', name: { ru: 'Google Meet', en: 'Google Meet', ar: 'جوجل ميت' }, color: '#00897B', letter: 'M', match: /meet\.google\.com/i, create: 'https://meet.google.com/new' },
    { id: 'telemost', name: { ru: 'Яндекс Телемост', en: 'Yandex Telemost', ar: 'ياندكس تيليموست' }, color: '#FC3F1D', letter: 'Я', match: /telemost\.yandex|telemost\.360\.yandex/i, create: 'https://telemost.yandex.ru/' },
    { id: 'jitsi', name: { ru: 'Jitsi Meet', en: 'Jitsi Meet', ar: 'جيتسي' }, color: '#1D76BA', letter: 'J', match: /meet\.jit\.si|jitsi/i },
    { id: 'telegram', name: { ru: 'Telegram', en: 'Telegram', ar: 'تيليجرام' }, color: '#229ED9', letter: 'T', match: /t\.me|telegram/i },
    { id: 'whatsapp', name: { ru: 'WhatsApp', en: 'WhatsApp', ar: 'واتساب' }, color: '#25D366', letter: 'W', match: /wa\.me|whatsapp/i },
    { id: 'skype', name: { ru: 'Skype / Teams', en: 'Skype / Teams', ar: 'سكايب / تيمز' }, color: '#5059C9', letter: 'S', match: /skype|teams\.(microsoft|live)/i },
];
export const detect = (url) => PLATFORMS.find((p) => p.match.test(url));
const isUrl = (s) => /^https?:\/\/\S+$/i.test(s.trim());
const open = (url) => window.open(url, '_blank', 'noopener');
const jitsiRoom = () => `https://meet.jit.si/Yusr-${Math.random().toString(36).slice(2, 8)}-${Date.now().toString(36).slice(-4)}`;
export function Logo({ p, size = 44 }) {
    return (_jsx("span", { className: "plogo", style: { background: p.color, width: size, height: size, fontSize: size * 0.46 }, "aria-hidden": "true", children: p.letter }));
}
export function Live() {
    const { t } = useI18n();
    const s = useSettings();
    const tutor = s.role === 'tutor';
    return (_jsxs(Shell, { children: [_jsxs("div", { className: "reveal", children: [_jsx(Eyebrow, { children: t('modeTutor') }), _jsx("h1", { className: "display page-title", children: t('live') }), _jsx("p", { className: "lead", children: tutor ? t('startHint') : t('liveIntro') }), _jsx("div", { className: "live-role", children: _jsx(PillToggle, { options: [
                                ['student', t('iAmStudent')],
                                ['tutor', t('iAmTutor')],
                            ], value: s.role, onChange: (v) => setSetting('role', v) }) })] }), tutor ? _jsx(TutorSide, {}) : _jsx(StudentSide, {})] }));
}
function StudentSide() {
    const { t, lang } = useI18n();
    const s = useSettings();
    const prog = useProgress();
    const [link, setLink] = useState(s.lessonLink);
    const p = detect(link);
    const ok = isUrl(link);
    const bookMsg = encodeURIComponent(t('bookText'));
    return (_jsxs(_Fragment, { children: [_jsxs(Panel, { className: "join-card reveal", children: [_jsx("label", { className: "join-label", children: t('pasteHint') }), _jsxs("div", { className: "join-row", children: [_jsx("span", { className: "join-icon", children: p ? _jsx(Logo, { p: p, size: 36 }) : _jsx(Icon, { name: "link" }) }), _jsx("input", { className: "join-input", inputMode: "url", placeholder: t('pasteLink'), value: link, onChange: (e) => {
                                    setLink(e.target.value);
                                    if (isUrl(e.target.value))
                                        setSetting('lessonLink', e.target.value.trim());
                                } })] }), _jsxs("button", { className: "btn block glow", disabled: !ok, onClick: () => open(link.trim()), children: [_jsx(Icon, { name: "video" }), " ", p ? `${t('joinVia')} ${p.name[lang]}` : t('join')] })] }), _jsxs("div", { className: "live-cards reveal", children: [_jsxs(Panel, { className: "mini-card", onClick: () => openBoard('live', t('live')), children: [_jsx(Icon, { name: "board" }), _jsx("span", { className: "mini-title", children: t('board') }), _jsx("span", { className: "muted small", children: t('boardCardText') })] }), prog.last && (_jsxs(Panel, { className: "mini-card", onClick: () => (location.hash = `/lesson/${prog.last.unit}/${prog.last.lesson}?s=${prog.last.step}`), children: [_jsx(Icon, { name: "pen" }), _jsx("span", { className: "mini-title", children: t('homework') }), _jsx("span", { className: "muted small", children: t('homeworkText') })] }))] }), _jsxs(Panel, { className: "join-card reveal", children: [_jsxs("span", { className: "join-label", children: [_jsx(Icon, { name: "calendar" }), " ", t('bookTutor')] }), _jsxs("div", { className: "contact-row", children: [TUTOR.telegram && (_jsxs("a", { className: "btn", href: `https://t.me/${TUTOR.telegram}?text=${bookMsg}`, target: "_blank", rel: "noopener", children: [_jsx(Icon, { name: "send" }), " Telegram"] })), TUTOR.whatsapp && (_jsxs("a", { className: "btn ghost", href: `https://wa.me/${TUTOR.whatsapp}?text=${bookMsg}`, target: "_blank", rel: "noopener", children: [_jsx(Icon, { name: "send" }), " WhatsApp"] })), _jsxs("a", { className: "btn ghost", href: `mailto:${TUTOR.email}?subject=${encodeURIComponent(t('bookTutor'))}&body=${bookMsg}`, children: [_jsx(Icon, { name: "mail" }), " ", t('email')] })] })] })] }));
}
function TutorSide() {
    const { t } = useI18n();
    return (_jsxs(_Fragment, { children: [_jsx(TutorRoom, {}), _jsxs(Panel, { className: "mini-card reveal", onClick: () => openBoard('live', t('live')), children: [_jsx(Icon, { name: "board" }), _jsx("span", { className: "mini-title", children: t('board') }), _jsx("span", { className: "muted small", children: t('boardCardText') })] })] }));
}
function TutorRoom() {
    const { t } = useI18n();
    const [link, setLink] = useState('');
    const [copied, setCopied] = useState(false);
    const ok = isUrl(link);
    const text = encodeURIComponent(`${t('live')}: ${link.trim()}`);
    return (_jsxs(Panel, { className: "join-card reveal", children: [_jsx("label", { className: "join-label", children: t('startLesson') }), _jsx("div", { className: "quick-row", children: PLATFORMS.filter((p) => p.create || p.id === 'jitsi').map((p) => (_jsxs("button", { className: "quick", onClick: () => {
                        const url = p.id === 'jitsi' ? jitsiRoom() : p.create;
                        if (p.id === 'jitsi')
                            setLink(url);
                        open(url);
                    }, children: [_jsx(Logo, { p: p, size: 32 }), _jsx("span", { children: p.name.en.replace('Yandex ', '') })] }, p.id))) }), _jsxs("div", { className: "join-row", children: [_jsx("span", { className: "join-icon", children: _jsx(Icon, { name: "link" }) }), _jsx("input", { className: "join-input", inputMode: "url", placeholder: t('pasteLink'), value: link, onChange: (e) => setLink(e.target.value) })] }), _jsxs("div", { className: "share-row", children: [_jsxs("button", { className: "btn", disabled: !ok, onClick: () => open(`https://t.me/share/url?url=${encodeURIComponent(link.trim())}&text=${encodeURIComponent(t('live'))}`), children: [_jsx(Icon, { name: "send" }), " Telegram"] }), _jsxs("button", { className: "btn ghost", disabled: !ok, onClick: () => open(`https://wa.me/?text=${text}`), children: [_jsx(Icon, { name: "send" }), " WhatsApp"] }), _jsxs("a", { className: `btn ghost ${ok ? '' : 'disabled'}`, "aria-disabled": !ok, href: ok ? `mailto:?subject=${encodeURIComponent(t('live'))}&body=${text}` : undefined, children: [_jsx(Icon, { name: "mail" }), " ", t('email')] }), _jsxs("button", { className: "btn ghost", disabled: !ok, onClick: () => {
                            navigator.clipboard?.writeText(link.trim());
                            setCopied(true);
                            setTimeout(() => setCopied(false), 1500);
                        }, children: [_jsx(Icon, { name: "copy" }), " ", copied ? t('copied') : t('copy')] })] })] }));
}
