import { jsx as _jsx, jsxs as _jsxs } from "react/jsx-runtime";
// One renderer per step type. Every step is usable alone (self-study) and on a shared screen (live class).
import { Fragment, useEffect, useMemo, useRef, useState } from 'react';
import { Ar, Icon, Pic, Play } from '../components/ui';
import { useI18n } from '../i18n';
import { useSettings } from '../store';
import { TUTOR } from '../config';
import { play, sourceFor, stopAudio } from '../audio';
import { stripMarks } from '../script';
/** Stable shuffle (same order every time for the same content). */
function shuffled(xs, seed) {
    let h = 7;
    for (const c of seed)
        h = (h * 31 + c.charCodeAt(0)) | 0;
    const a = [...xs];
    for (let i = a.length - 1; i > 0; i--) {
        h = (h * 1103515245 + 12345) | 0;
        const j = Math.abs(h) % (i + 1);
        [a[i], a[j]] = [a[j], a[i]];
    }
    // never leave it identical to the original when there is a choice
    if (a.length > 1 && a.every((x, i) => x === xs[i]))
        a.push(a.shift());
    return a;
}
// ---------------- Dialogue ----------------
const SPEAKER_COLORS = ['sp-a', 'sp-b', 'sp-c'];
function Dialogue({ step, unit }) {
    const { tr, t } = useI18n();
    const [src, setSrc] = useState(null);
    useEffect(() => {
        sourceFor(step.lines[0].ar).then(setSrc);
    }, [step]);
    const { translation } = useSettings();
    const [playing, setPlaying] = useState(-1);
    const speakers = useMemo(() => [...new Set(step.lines.map((l) => l.s))], [step.lines]);
    const stop = useRef(false);
    useEffect(() => () => {
        stop.current = true;
        stopAudio();
    }, []);
    async function playAll() {
        stop.current = false;
        for (let i = 0; i < step.lines.length && !stop.current; i++) {
            setPlaying(i);
            await play(step.lines[i].ar);
        }
        setPlaying(-1);
    }
    return (_jsxs("div", { className: "dialogue", children: [_jsx(Pic, { unit: unit, img: step.img, className: "hero" }), _jsx("div", { className: "row-center", children: src === 'none' ? (_jsx("span", { className: "badge", children: t('audioSoon') })) : (_jsxs("button", { className: "btn ghost", onClick: playAll, children: [_jsx(Icon, { name: "play" }), " ", t('listen'), src === 'synth' && _jsx("span", { className: "synth", children: t('synth') })] })) }), _jsx("ol", { className: "lines", children: step.lines.map((l, i) => (_jsxs("li", { className: `line ${SPEAKER_COLORS[speakers.indexOf(l.s) % 3]} ${playing === i ? 'now' : ''}`, onClick: () => play(l.ar), children: [_jsx("div", { className: "who", children: _jsx(Ar, { children: l.s }) }), _jsxs("div", { className: "say", children: [_jsx(Ar, { children: l.ar }), translation && tr(l.tr) && _jsx("div", { className: "trans", children: tr(l.tr) })] })] }, i))) })] }));
}
// ---------------- Vocabulary cards ----------------
function Vocab({ step, unit }) {
    const { tr } = useI18n();
    const { translation } = useSettings();
    return (_jsx("div", { className: "grid cards", children: step.items.map((w, i) => (_jsxs("button", { className: "card word", onClick: () => play(w.ar), children: [w.img ? _jsx(Pic, { unit: unit, img: w.img }) : _jsx("div", { className: "pic-blank" }), _jsx(Ar, { children: w.ar }), translation && tr(w.tr) && _jsx("span", { className: "trans", children: tr(w.tr) })] }, i))) }));
}
// ---------------- Multiple choice (text, pictures or audio prompt) ----------------
function ChoiceOne({ item, unit, n }) {
    const { t } = useI18n();
    const [picked, setPicked] = useState(null);
    const [reveal, setReveal] = useState(false);
    const solved = picked === item.a;
    const audio = item.say ?? (item.hideText ? item.q : undefined);
    const imgs = item.opts.some((o) => o.img);
    return (_jsxs("div", { className: `choice ${solved ? 'solved' : ''}`, children: [_jsxs("div", { className: "choice-q", children: [_jsx("span", { className: "num", children: n }), audio && _jsx(Play, { text: audio, label: true }), item.img && _jsx(Pic, { unit: unit, img: item.img, className: "q-pic" }), item.q && (!item.hideText || solved) && _jsx(Ar, { children: item.q }), item.say && !item.q && !reveal && (_jsx("button", { className: "icon-btn", onClick: () => setReveal(true), title: t('showText'), "aria-label": t('showText'), children: _jsx(Icon, { name: "eye" }) }))] }), item.say && !item.q && (reveal || solved) && (_jsx("div", { className: "said", children: _jsx(Ar, { children: item.say }) })), _jsx("div", { className: imgs ? 'opts opts-img' : 'opts', children: item.opts.map((o, i) => (_jsxs("button", { className: `opt ${picked === i ? (i === item.a ? 'right' : 'wrong') : ''} ${solved && i === item.a ? 'right' : ''}`, onClick: () => setPicked(i), children: [o.img && _jsx(Pic, { unit: unit, img: o.img }), o.ar && _jsx(Ar, { children: o.ar })] }, i))) }), picked !== null && _jsx("div", { className: `feedback ${solved ? 'ok' : 'no'}`, children: solved ? t('correct') : t('wrong') })] }));
}
function Choice({ step, unit }) {
    return (_jsxs("div", { className: "stack", children: [step.img && _jsx(Pic, { unit: unit, img: step.img, className: "q-pic" }), step.text && (_jsxs("div", { className: "card read-text", children: [_jsx(Play, { text: step.text, small: true }), _jsx(Ar, { children: step.text })] })), step.items.map((it, i) => (_jsx(ChoiceOne, { item: it, unit: unit, n: i + 1 }, i)))] }));
}
// ---------------- Matching ----------------
function Match({ step, unit }) {
    const { t, lang } = useI18n();
    const seed = step.pairs.map((p) => p.ar).join();
    const left = useMemo(() => shuffled(step.pairs.map((_, i) => i), seed + 'L'), [seed]);
    const right = useMemo(() => shuffled(step.pairs.map((_, i) => i), seed + 'R'), [seed]);
    const [sel, setSel] = useState(null);
    const [done, setDone] = useState([]);
    const [bad, setBad] = useState(null);
    function pickRight(i) {
        if (sel === null || done.includes(i))
            return;
        if (sel === i) {
            navigator.vibrate?.(8);
            setDone([...done, i]);
            play(step.pairs[i].ar);
        }
        else {
            navigator.vibrate?.([18, 40, 18]);
            setBad(i);
            setTimeout(() => setBad(null), 500);
        }
        setSel(null);
    }
    return (_jsxs("div", { children: [_jsx("p", { className: "hint", children: t('tapPair') }), _jsx("div", { className: `match ${step.pairs.some((p) => p.img) ? 'match-img' : ''}`, children: left.map((li, k) => {
                    const ri = right[k];
                    return (_jsxs(Fragment, { children: [_jsx("button", { className: `m-item ${sel === li ? 'sel' : ''} ${done.includes(li) ? 'done c' + (done.indexOf(li) % 6) : ''}`, onClick: () => !done.includes(li) && setSel(li), children: _jsx(Ar, { children: step.pairs[li].ar }) }), _jsx("button", { className: `m-item ${step.pairs[ri].img ? 'm-img' : ''} ${done.includes(ri) ? 'done c' + (done.indexOf(ri) % 6) : ''} ${bad === ri ? 'shake' : ''}`, onClick: () => pickRight(ri), children: step.pairs[ri].img ? (_jsx(Pic, { unit: unit, img: step.pairs[ri].img })) : step.pairs[ri].bt ? (_jsx("span", { className: "m-tr", children: lang === 'ru' ? step.pairs[ri].bt.ru : step.pairs[ri].bt.en })) : (_jsx(Ar, { children: step.pairs[ri].b ?? '' })) })] }, k));
                }) }), done.length === step.pairs.length && _jsx("div", { className: "feedback ok", children: t('done') })] }));
}
// ---------------- Put in order ----------------
function Order({ step }) {
    const { t } = useI18n();
    const pool = useMemo(() => step.start ?? shuffled(step.items, step.items.join()), [step]);
    const [got, setGot] = useState([]);
    const [bad, setBad] = useState(null);
    function tap(i) {
        if (got.includes(i))
            return;
        if (pool[i] === step.items[got.length]) {
            setGot([...got, i]);
            play(pool[i]);
        }
        else {
            setBad(i);
            setTimeout(() => setBad(null), 500);
        }
    }
    return (_jsxs("div", { children: [_jsx("p", { className: "hint", children: t('tapOrder') }), _jsx("div", { className: "tiles", children: pool.map((x, i) => (_jsx("button", { className: `tile ${got.includes(i) ? 'used' : ''} ${bad === i ? 'shake' : ''}`, onClick: () => tap(i), children: _jsx(Ar, { children: x }) }, i))) }), _jsx("div", { className: "tiles slots", children: step.items.map((x, i) => (_jsx("span", { className: `tile slot ${i < got.length ? 'filled' : ''}`, children: i < got.length ? _jsx(Ar, { children: x }) : '' }, i))) }), got.length === step.items.length && _jsx("div", { className: "feedback ok", children: t('done') })] }));
}
// ---------------- Speaking / sentence drill: cue → say it → reveal model ----------------
function Drill({ step, unit }) {
    const { t } = useI18n();
    const [open, setOpen] = useState({});
    return (_jsxs("div", { className: "stack", children: [_jsxs("div", { className: "example", children: [_jsx("span", { className: "tag", children: t('example') }), step.example.map((l, i) => (_jsx("div", { className: "ex-line", onClick: () => play(l), children: _jsx(Ar, { children: l }) }, i)))] }), _jsx("p", { className: "hint", children: t('sayFirst') }), _jsx("div", { className: "grid drills", children: step.items.map((it, i) => (_jsxs("div", { className: `card drill ${open[i] ? 'open' : ''}`, children: [it.img && _jsx(Pic, { unit: unit, img: it.img }), it.cue && _jsx(Ar, { className: "cue", children: it.cue }), open[i] ? (_jsx("div", { className: "model", children: it.model.map((m, j) => (_jsxs("div", { className: "model-line", children: [_jsx(Ar, { children: m }), " ", _jsx(Play, { text: m, small: true })] }, j))) })) : (_jsx("button", { className: "btn small", onClick: () => setOpen({ ...open, [i]: true }), children: t('show') }))] }, i))) })] }));
}
// ---------------- Grammar summary table ----------------
function Table({ step }) {
    return (_jsx("div", { className: "gtable", children: step.rows.map((row, i) => (_jsx("div", { className: "grow", children: row.map((cell, j) => (_jsx("div", { className: `gcell ${cell.length === 1 ? 'single' : ''}`, children: cell.map((l, k) => (_jsx("div", { onClick: () => play(l), children: _jsx(Ar, { children: l }) }, k))) }, j))) }, i))) }));
}
// ---------------- Sound contrast (minimal pairs) ----------------
function Sounds({ step }) {
    return (_jsx("div", { className: "stack", children: step.pairs.map((p, i) => (_jsxs("div", { className: "sounds", children: [_jsxs("div", { className: "sounds-head", children: [_jsx(Ar, { big: true, children: p.a }), _jsx(Ar, { big: true, children: p.b })] }), p.words.map(([a, b], j) => (_jsxs("div", { className: "sounds-row", children: [_jsx("button", { className: "chip", onClick: () => play(a), children: _jsx(Ar, { children: a }) }), _jsx("button", { className: "chip alt", onClick: () => play(b), children: _jsx(Ar, { children: b }) })] }, j)))] }, i))) }));
}
// ---------------- Listen and repeat (words, sentences, verses) ----------------
function Repeat({ step, unit }) {
    const { tr } = useI18n();
    const { translation } = useSettings();
    const imgs = step.items.some((x) => x.img);
    return (_jsx("div", { className: imgs ? 'grid cards' : 'stack', children: step.items.map((x, i) => imgs ? (_jsxs("button", { className: "card word", onClick: () => play(x.ar), children: [_jsx(Pic, { unit: unit, img: x.img }), _jsx(Ar, { children: x.ar })] }, i)) : (_jsxs("div", { className: "rep", onClick: () => play(x.ar), children: [_jsx(Play, { text: x.ar, small: true }), _jsxs("div", { children: [_jsx(Ar, { big: step.big, children: x.ar }), x.ref && _jsx("div", { className: "ref", children: x.ref }), translation && tr(x.tr) && _jsx("div", { className: "trans", children: tr(x.tr) })] })] }, i))) }));
}
// ---------------- Answer the question (open, self-checked) ----------------
function Answer({ step, unit }) {
    const { t } = useI18n();
    const [open, setOpen] = useState({});
    return (_jsxs("div", { className: "stack", children: [step.img && _jsx(Pic, { unit: unit, img: step.img, className: "q-pic" }), step.text && (_jsxs("div", { className: "card read-text", children: [_jsx(Play, { text: step.text, small: true }), _jsx(Ar, { children: step.text })] })), step.items.map((x, i) => (_jsxs("div", { className: "qa", children: [_jsxs("div", { className: "qa-q", children: [_jsx("span", { className: "num", children: i + 1 }), _jsx(Play, { text: x.q, small: true }), _jsx(Ar, { children: x.q })] }), open[i] ? (_jsx("div", { className: "qa-a", onClick: () => play(x.a), children: _jsx(Ar, { children: x.a }) })) : (_jsx("button", { className: "btn small ghost", onClick: () => setOpen({ ...open, [i]: true }), children: t('show') }))] }, i)))] }));
}
// ---------------- Letter presentation ----------------
function Letters({ step }) {
    return (_jsx("div", { className: "stack", children: step.groups.map((g, i) => (_jsxs("div", { className: "letter", children: [_jsx("button", { className: "letter-big", onClick: () => play(g.letter), children: _jsx(Ar, { big: true, children: g.letter }) }), _jsx("div", { className: "forms", children: g.forms.map((f, j) => (_jsx("span", { className: "form", children: _jsx(Ar, { children: f }) }, j))) }), _jsx("div", { className: "lwords", children: g.words.map((w, j) => (_jsx("button", { className: "chip", onClick: () => play(w), children: _jsx(Ar, { children: w }) }, j))) })] }, i))) }));
}
// ---------------- Trace with a finger ----------------
function TraceOne({ text }) {
    const { t } = useI18n();
    const ref = useRef(null);
    const drawing = useRef(false);
    const plain = stripMarks(text);
    function setup() {
        const c = ref.current;
        const r = c.getBoundingClientRect();
        const dpr = window.devicePixelRatio || 1;
        c.width = r.width * dpr;
        c.height = r.height * dpr;
        const g = c.getContext('2d');
        g.scale(dpr, dpr);
        g.clearRect(0, 0, r.width, r.height);
        const css = getComputedStyle(document.documentElement);
        g.fillStyle = css.getPropertyValue('--line').trim() || '#d9d2c5';
        const size = Math.min(r.height * 0.62, (r.width * 1.6) / Math.max(plain.length, 1));
        g.font = `${size}px "Noto Naskh Arabic", serif`;
        g.textAlign = 'center';
        g.textBaseline = 'middle';
        g.direction = 'rtl';
        g.fillText(plain, r.width / 2, r.height / 2);
        g.strokeStyle = css.getPropertyValue('--accent').trim() || '#C9982E';
        g.lineWidth = Math.max(6, size / 14);
        g.lineCap = 'round';
        g.lineJoin = 'round';
    }
    useEffect(() => {
        setup();
        // draw again once the Arabic font is ready (canvas does not wait for web fonts)
        document.fonts?.load('40px "Noto Naskh Arabic"', plain).then(setup).catch(() => { });
        // eslint-disable-next-line react-hooks/exhaustive-deps
    }, [plain]);
    const pos = (e) => {
        const r = ref.current.getBoundingClientRect();
        return [e.clientX - r.left, e.clientY - r.top];
    };
    return (_jsxs("div", { className: "trace", children: [_jsx("canvas", { ref: ref, onPointerDown: (e) => {
                    drawing.current = true;
                    ref.current.setPointerCapture(e.pointerId);
                    const g = ref.current.getContext('2d');
                    g.beginPath();
                    g.moveTo(...pos(e));
                }, onPointerMove: (e) => {
                    if (!drawing.current)
                        return;
                    const g = ref.current.getContext('2d');
                    g.lineTo(...pos(e));
                    g.stroke();
                }, onPointerUp: () => (drawing.current = false) }), _jsxs("div", { className: "trace-bar", children: [_jsx(Play, { text: text, small: true }), _jsx(Ar, { children: text }), _jsx("button", { className: "btn small ghost", onClick: setup, children: t('clear') })] })] }));
}
function Trace({ step }) {
    const { t } = useI18n();
    const [i, setI] = useState(0);
    return (_jsxs("div", { children: [_jsx("p", { className: "hint", children: t('draw') }), _jsx("div", { className: "tiles", children: step.items.map((x, j) => (_jsx("button", { className: `tile ${i === j ? 'sel' : ''}`, onClick: () => setI(j), children: _jsx(Ar, { children: x }) }, j))) }), _jsx(TraceOne, { text: step.items[i] }, i)] }));
}
// ---------------- Pick in each group (odd one out / matching word / circle the letter) ----------------
function Pick({ step }) {
    const { t } = useI18n();
    const [picked, setPicked] = useState({});
    return (_jsxs("div", { className: "stack", children: [step.items.map((g, i) => {
                const mine = picked[i] ?? [];
                const ok = g.a.every((a) => mine.includes(a));
                return (_jsxs("div", { className: `pick ${ok ? 'solved' : ''}`, children: [_jsx("span", { className: "num", children: i + 1 }), g.q && (_jsx("span", { className: "pick-q", children: _jsx(Ar, { children: g.q }) })), _jsx("div", { className: "tiles", children: g.opts.map((o, j) => {
                                const on = mine.includes(j);
                                return (_jsx("button", { className: `tile ${on ? (g.a.includes(j) ? 'right' : 'wrong') : ''}`, onClick: () => setPicked({ ...picked, [i]: on ? mine.filter((x) => x !== j) : [...mine, j] }), children: _jsx(Ar, { children: o }) }, j));
                            }) }), ok && _jsx("span", { className: "tick", children: _jsx(Icon, { name: "check" }) })] }, i));
            }), Object.keys(picked).length === step.items.length &&
                step.items.every((g, i) => g.a.every((a) => (picked[i] ?? []).includes(a))) && (_jsx("div", { className: "feedback ok", children: t('done') }))] }));
}
// ---------------- Placeholders ----------------
function Media({ step }) {
    const { t } = useI18n();
    if (step.src)
        return step.kind === 'video' ? (_jsx("video", { className: "media", src: step.src, controls: true, playsInline: true })) : (_jsx("audio", { className: "media", src: step.src, controls: true }));
    return _jsx("div", { className: "placeholder", children: step.kind === 'video' ? t('videoSoon') : t('audioSoon') });
}
// ---------------- Homework ----------------
const HW_KEY = 'yusr.hw';
function Homework({ step, where }) {
    const { t, tx } = useI18n();
    const [done, setDone] = useState(() => {
        try {
            return JSON.parse(localStorage.getItem(HW_KEY) || '{}')[where] || [];
        }
        catch {
            return [];
        }
    });
    const toggle = (i) => {
        const next = done.includes(i) ? done.filter((x) => x !== i) : [...done, i];
        setDone(next);
        try {
            const all = JSON.parse(localStorage.getItem(HW_KEY) || '{}');
            all[where] = next;
            localStorage.setItem(HW_KEY, JSON.stringify(all));
        }
        catch {
            /* storage full or blocked: keep it for this visit */
        }
    };
    const report = `${t('homework')} (${where}): ${done.length}/${step.items.length} ✓`;
    const msg = encodeURIComponent(report);
    const send = [];
    if (TUTOR.telegram)
        send.push(['Telegram', `https://t.me/${TUTOR.telegram}?text=${msg}`]);
    if (TUTOR.whatsapp)
        send.push(['WhatsApp', `https://wa.me/${TUTOR.whatsapp}?text=${msg}`]);
    send.push([t('email'), `mailto:${TUTOR.email}?subject=${encodeURIComponent(t('homework'))}&body=${msg}`]);
    return (_jsxs("div", { className: "stack", children: [_jsx("p", { className: "hint", children: t('homeworkHint') }), _jsx("ul", { className: "hw-list", children: step.items.map((it, i) => (_jsx("li", { children: _jsxs("button", { className: `hw-item ${done.includes(i) ? 'on' : ''}`, onClick: () => toggle(i), "aria-pressed": done.includes(i), children: [_jsx("span", { className: "hw-box", children: done.includes(i) && _jsx(Icon, { name: "check" }) }), _jsx("span", { children: tx(it) })] }) }, i))) }), _jsxs("div", { className: "hw-send", children: [_jsx("span", { className: "muted small", children: t('sendTutor') }), _jsx("div", { className: "btn-row", children: send.map(([name, url]) => (_jsxs("a", { className: "btn ghost", href: url, target: "_blank", rel: "noopener", children: [_jsx(Icon, { name: name === t('email') ? 'mail' : 'send' }), " ", name] }, name))) })] })] }));
}
export function StepView({ step, unit, lesson }) {
    switch (step.t) {
        case 'homework':
            return _jsx(Homework, { step: step, where: `${unit}/${lesson ?? 0}` });
        case 'dialogue':
            return _jsx(Dialogue, { step: step, unit: unit });
        case 'vocab':
            return _jsx(Vocab, { step: step, unit: unit });
        case 'choice':
            return _jsx(Choice, { step: step, unit: unit });
        case 'match':
            return _jsx(Match, { step: step, unit: unit });
        case 'order':
            return _jsx(Order, { step: step, unit: unit });
        case 'drill':
            return _jsx(Drill, { step: step, unit: unit });
        case 'table':
            return _jsx(Table, { step: step, unit: unit });
        case 'sounds':
            return _jsx(Sounds, { step: step, unit: unit });
        case 'repeat':
            return _jsx(Repeat, { step: step, unit: unit });
        case 'answer':
            return _jsx(Answer, { step: step, unit: unit });
        case 'letters':
            return _jsx(Letters, { step: step, unit: unit });
        case 'trace':
            return _jsx(Trace, { step: step, unit: unit });
        case 'pick':
            return _jsx(Pick, { step: step, unit: unit });
        case 'media':
            return _jsx(Media, { step: step, unit: unit });
        default:
            return null;
    }
}
