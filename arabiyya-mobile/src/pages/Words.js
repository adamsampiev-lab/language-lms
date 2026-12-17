import { jsx as _jsx, jsxs as _jsxs } from "react/jsx-runtime";
// Words: three modes over the course vocabulary, filtered by unit.
//  1. Cards: tap to flip; the back shows the meaning (no photos).
//  2. Speed: 60-second round, pick the translation out of four.
//  3. Type: write the answer yourself (Arabic letter keys when the answer is Arabic).
// Direction switch: Arabic → RU/EN or RU/EN → Arabic, for all three modes.
import { useEffect, useMemo, useRef, useState } from 'react';
import { loadIndex, loadWords, useLoad } from '../content';
import { useI18n } from '../i18n';
import { Ar, Icon, Play } from '../components/ui';
import { Crumbs, PillToggle, Shell } from '../components/shell';
import { cleanAnswer } from '../script';
const meaningOf = (w, lang) => (lang === 'ar' ? w.tr?.en : w.tr?.[lang] || w.tr?.en) || '';
const shuffle = (a) => {
    const b = [...a];
    for (let i = b.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [b[i], b[j]] = [b[j], b[i]];
    }
    return b;
};
export function Words() {
    const { t, lang } = useI18n();
    const words = useLoad(loadWords, []);
    const idx = useLoad(loadIndex, []);
    const [unit, setUnit] = useState(() => sessionStorage.getItem('wunit') || 'all');
    const [mode, setMode] = useState(() => sessionStorage.getItem('wmode') || 'flash');
    const [dir, setDir] = useState(() => sessionStorage.getItem('wdir') || 'ar');
    const list = useMemo(() => (words ?? []).filter((w) => unit === 'all' || w.unit === unit || (/^b\d$/.test(unit) && w.unit.startsWith(unit + 'u'))), [words, unit]);
    if (!words || !idx)
        return _jsx(Shell, { children: null });
    const units = idx.units.filter((u) => words.some((w) => w.unit === u.id));
    const other = lang === 'ar' ? 'EN' : lang.toUpperCase();
    const pick = (m) => (setMode(m), sessionStorage.setItem('wmode', m));
    const pickDir = (d) => (setDir(d), sessionStorage.setItem('wdir', d));
    const key = `${unit}/${dir}/${lang}`;
    return (_jsxs(Shell, { children: [_jsx(Crumbs, { items: [[t('home'), '/'], [t('words')]] }), _jsx("h1", { className: "display page-title", children: t('words') }), _jsx("div", { className: "w-modes", children: _jsx(PillToggle, { options: [
                        ['flash', t('wFlash')],
                        ['speed', t('wSpeed')],
                        ['type', t('wType')],
                    ], value: mode, onChange: pick }) }), _jsxs("div", { className: "filters", children: [_jsxs("select", { value: unit, onChange: (e) => (setUnit(e.target.value), sessionStorage.setItem('wunit', e.target.value)), children: [_jsx("option", { value: "all", children: t('all') }), [...new Set(units.map((u) => u.book))].map((b) => (_jsxs("option", { value: 'b' + b, children: [t('book'), " ", b] }, 'b' + b))), units.map((u) => (_jsxs("option", { value: u.id, children: [t('book'), " ", u.book, " \u00B7 ", t('unit'), " ", u.n] }, u.id)))] }), _jsx(PillToggle, { dense: true, options: [
                            ['ar', `ع → ${other}`],
                            ['tr', `${other} → ع`],
                        ], value: dir, onChange: pickDir })] }), !list.length ? (_jsx("p", { className: "muted center", children: t('wordsEmpty') })) : mode === 'flash' ? (_jsx(Flash, { list: list, dir: dir }, key)) : mode === 'speed' ? (_jsx(Speed, { list: list, dir: dir }, key)) : (_jsx(TypeIt, { list: list, dir: dir }, key))] }));
}
/** The prompt or answer side of a word: Arabic (with play button) or the meaning. */
function Side({ w, arabic, big }) {
    const { lang } = useI18n();
    return arabic ? _jsx(Ar, { big: big, children: w.ar }) : _jsx("span", { className: big ? 'w-mean big' : 'w-mean', children: meaningOf(w, lang) });
}
function Flash({ list, dir }) {
    const { t } = useI18n();
    const [order, setOrder] = useState(() => list.map((_, i) => i));
    const [i, setI] = useState(0);
    const [flip, setFlip] = useState(false);
    const w = list[order[i % order.length]];
    const move = (d) => {
        setFlip(false);
        setI((i + d + order.length) % order.length);
    };
    return (_jsxs("div", { className: "flash", children: [_jsx("p", { className: "hint", children: t('flipHint') }), _jsx("button", { className: `fcard ${flip ? 'flipped' : ''}`, onClick: () => setFlip(!flip), "aria-pressed": flip, children: _jsxs("span", { className: "fcard-in", children: [_jsx("span", { className: "fface front", children: _jsx(Side, { w: w, arabic: dir === 'ar', big: true }) }), _jsx("span", { className: "fface back", children: _jsx(Side, { w: w, arabic: dir !== 'ar', big: true }) })] }) }), _jsxs("div", { className: "flash-nav", children: [_jsxs("button", { className: "btn ghost", onClick: () => move(-1), children: [_jsx("span", { className: "flip", children: "\u2190" }), " ", t('back')] }), _jsx(Play, { text: w.ar }), _jsxs("span", { className: "muted small", dir: "ltr", children: [(i % order.length) + 1, " / ", order.length] }), _jsxs("button", { className: "btn", onClick: () => move(1), children: [t('next'), " ", _jsx("span", { className: "flip", children: "\u2192" })] })] }), _jsx("div", { className: "row-center", children: _jsxs("button", { className: "btn text", onClick: () => (setOrder(shuffle(order)), setI(0), setFlip(false)), children: ["\u292E ", t('shuffle')] }) })] }));
}
const ROUND = 60;
function Speed({ list, dir }) {
    const { t, lang } = useI18n();
    const label = (w) => (dir === 'ar' ? meaningOf(w, lang) : w.ar);
    const bestKey = `yusr.best.${dir}`;
    const [state, setState] = useState('intro');
    const [left, setLeft] = useState(ROUND);
    const [score, setScore] = useState(0);
    const [q, setQ] = useState(null);
    const [chosen, setChosen] = useState(null);
    const best = Number(localStorage.getItem(bestKey) || 0);
    const last = useRef(null);
    const next = () => {
        const pool = list.length > 1 ? list.filter((x) => x !== last.current) : list;
        const w = pool[Math.floor(Math.random() * pool.length)];
        last.current = w;
        const right = label(w);
        const wrong = shuffle([...new Set((list.length >= 4 ? list : list).map(label))].filter((x) => x !== right)).slice(0, 3);
        setQ({ w, opts: shuffle([right, ...wrong]) });
        setChosen(null);
    };
    useEffect(() => {
        if (state !== 'play')
            return;
        const id = setInterval(() => setLeft((s) => s - 1), 1000);
        return () => clearInterval(id);
    }, [state]);
    useEffect(() => {
        if (state === 'play' && left <= 0) {
            setState('end');
            if (score > best)
                localStorage.setItem(bestKey, String(score));
        }
    }, [left, state, score, best, bestKey]);
    if (state === 'intro' || state === 'end')
        return (_jsxs("div", { className: "panel speed-card center", children: [state === 'end' && _jsx("div", { className: "eyebrow", children: t('timeUp') }), state === 'end' ? _jsx("div", { className: "big-score", children: score }) : _jsx("p", { className: "lead", children: t('speedIntro') }), _jsxs("p", { className: "muted", children: [t('best'), ": ", Math.max(best, state === 'end' ? score : 0)] }), _jsx("button", { className: "btn", onClick: () => {
                        setScore(0);
                        setLeft(ROUND);
                        next();
                        setState('play');
                    }, children: state === 'end' ? t('playAgain') : t('go') })] }));
    if (!q)
        return null;
    const right = label(q.w);
    const answer = (o) => {
        if (chosen)
            return;
        setChosen(o);
        if (o === right)
            setScore((s) => s + 1);
        setTimeout(next, o === right ? 350 : 900);
    };
    return (_jsxs("div", { className: "speed", children: [_jsxs("div", { className: "speed-top", children: [_jsxs("span", { children: [t('score'), ": ", _jsx("b", { children: score })] }), _jsxs("span", { className: "timer", dir: "ltr", children: [left, "s"] })] }), _jsx("div", { className: "timebar", children: _jsx("span", { style: { width: `${(left / ROUND) * 100}%` } }) }), _jsx("div", { className: "panel speed-q", children: _jsx(Side, { w: q.w, arabic: dir === 'ar', big: true }) }), _jsx("div", { className: "speed-opts", children: q.opts.map((o) => (_jsx("button", { className: `opt ${chosen && o === right ? 'right' : ''} ${chosen === o && o !== right ? 'wrong' : ''}`, onClick: () => answer(o), children: dir === 'ar' ? _jsx("span", { className: "w-mean", children: o }) : _jsx(Ar, { children: o }) }, o))) })] }));
}
/** Loose check for a typed meaning: case, punctuation and the "(m.)" notes don't matter; any of the comma-separated variants counts. */
const normTr = (s) => s
    .toLowerCase()
    .replace(/ё/g, 'е')
    .replace(/\(.*?\)/g, '')
    .replace(/[.,!?;:"'«»\-–—?]/g, ' ')
    .replace(/\s+/g, ' ')
    .trim();
function checkTyped(input, w, toArabic, lang) {
    if (toArabic)
        return cleanAnswer(input) === cleanAnswer(w.ar) && input.trim() !== '';
    const want = meaningOf(w, lang).replace(/\(.*?\)/g, '');
    const variants = want.split(/[,;/]/).map(normTr).filter(Boolean);
    const got = normTr(input);
    return !!got && (variants.includes(got) || normTr(want) === got);
}
const KEYS = ['ض ص ث ق ف غ ع ه خ ح ج د', 'ش س ي ب ل ا ت ن م ك ط', 'ء ئ ؤ ر ى ة و ز ظ ذ أ إ آ'];
function TypeIt({ list, dir }) {
    const { t, lang } = useI18n();
    const toArabic = dir === 'tr';
    const [order, setOrder] = useState(() => shuffle(list));
    const [i, setI] = useState(0);
    const [text, setText] = useState('');
    const [res, setRes] = useState(null);
    const [ok, setOk] = useState(0);
    const input = useRef(null);
    const w = order[i % order.length];
    const check = () => {
        if (res !== null)
            return next();
        const r = checkTyped(text, w, toArabic, lang);
        setRes(r);
        if (r)
            setOk(ok + 1);
    };
    const next = () => {
        setRes(null);
        setText('');
        if (i + 1 >= order.length)
            setOrder(shuffle(list));
        setI((i + 1) % order.length);
        setTimeout(() => input.current?.focus(), 0);
    };
    return (_jsxs("div", { className: "typeit", children: [_jsxs("div", { className: "speed-top", children: [_jsxs("span", { className: "muted", dir: "ltr", children: [(i % order.length) + 1, " / ", order.length] }), _jsxs("span", { children: [ok, " ", t('correctOf')] })] }), _jsxs("div", { className: "panel speed-q", children: [_jsx(Side, { w: w, arabic: !toArabic, big: true }), !toArabic && _jsx(Play, { text: w.ar, small: true })] }), _jsxs("form", { className: "type-row", onSubmit: (e) => {
                    e.preventDefault();
                    check();
                }, children: [_jsx("input", { ref: input, className: `type-in ${res === true ? 'right' : res === false ? 'wrong' : ''} ${toArabic ? 'ar' : ''}`, dir: toArabic ? 'rtl' : 'auto', lang: toArabic ? 'ar' : lang, value: text, onChange: (e) => (setText(e.target.value), setRes(null)), placeholder: t('typeHere'), autoComplete: "off", autoCapitalize: "off", spellCheck: false, inputMode: toArabic ? 'none' : 'text' }), _jsx("button", { className: "btn", type: "submit", children: res === null ? t('check') : t('next') })] }), res !== null && (_jsxs("div", { className: `type-res ${res ? 'ok' : 'no'}`, children: [res ? `✓ ${t('correct')}` : `${t('rightAnswer')}:`, " ", !res && _jsx(Side, { w: w, arabic: toArabic }), res && _jsx(Side, { w: w, arabic: toArabic })] })), toArabic && (_jsxs("div", { className: "akeys", dir: "rtl", children: [KEYS.map((row, r) => (_jsx("div", { className: "akrow", children: row.split(' ').map((k) => (_jsx("button", { type: "button", className: "akey", onClick: () => (setText(text + k), setRes(null)), children: k }, k))) }, r))), _jsxs("div", { className: "akrow", children: [_jsx("button", { type: "button", className: "akey wide", onClick: () => setText(text + ' '), children: "\u2423" }), _jsx("button", { type: "button", className: "akey", onClick: () => setText([...text].slice(0, -1).join('')), "aria-label": "\u232B", children: "\u232B" })] })] })), _jsx("div", { className: "row-center", children: _jsxs("button", { className: "btn text", onClick: next, children: [t('skip'), " ", _jsx(Icon, { name: "arrow" })] }) })] }));
}
