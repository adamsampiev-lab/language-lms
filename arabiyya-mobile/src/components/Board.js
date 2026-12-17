import { jsx as _jsx, jsxs as _jsxs } from "react/jsx-runtime";
// Whiteboard: a full-screen drawing surface that opens over any page (lesson or home).
// Strokes are kept as vectors in logical units (page width = 1000), so a board looks the
// same on a phone and on a laptop. Saving is optional: the student or the tutor presses
// "Save", and the board goes to localStorage ('yusr.boards') with a small preview.
import { useEffect, useRef, useState, useSyncExternalStore } from 'react';
import { useI18n } from '../i18n';
import { useSettings } from '../store';
import { Icon } from './ui';
const KEY = 'yusr.boards';
const LW = 1000; // logical width
const COLOURS = ['ink', '#D4A437', '#C8323C', '#2E6FB0', '#2E8B57'];
const SIZES = [3, 7, 16];
// ---------------------------------------------------------------- open/close from anywhere
let req = null;
const subs = new Set();
export function openBoard(scope, title) {
    req = { scope, title };
    subs.forEach((f) => f());
}
function closeBoard() {
    req = null;
    subs.forEach((f) => f());
}
const useBoardReq = () => useSyncExternalStore((f) => (subs.add(f), () => subs.delete(f)), () => req);
export function listBoards() {
    try {
        return JSON.parse(localStorage.getItem(KEY) || '[]');
    }
    catch {
        return [];
    }
}
function writeBoards(b) {
    localStorage.setItem(KEY, JSON.stringify(b));
}
/** Mounted once in the Shell; shows the board when someone calls openBoard(). */
export function BoardHost() {
    const r = useBoardReq();
    useEffect(() => {
        if (!r)
            return;
        const o = document.body.style.overflow;
        document.body.style.overflow = 'hidden';
        return () => {
            document.body.style.overflow = o;
        };
    }, [r]);
    return r ? _jsx(Board, { scope: r.scope, title: r.title }, r.scope) : null;
}
const ink = (c, bg) => (c === 'ink' ? (bg === 'dark' ? '#F3EBD8' : '#15120D') : c);
function drawPaper(g, w, h, bg, paper, k) {
    g.fillStyle = bg === 'dark' ? '#14201C' : '#FBF7EE';
    g.fillRect(0, 0, w, h);
    if (paper === 'plain')
        return;
    g.strokeStyle = bg === 'dark' ? 'rgba(243,235,216,.12)' : 'rgba(21,18,13,.1)';
    g.lineWidth = 1;
    const step = (paper === 'lines' ? 70 : 50) * k;
    for (let y = step; y < h; y += step) {
        g.beginPath();
        g.moveTo(0, y);
        g.lineTo(w, y);
        g.stroke();
    }
    if (paper === 'grid')
        for (let x = step; x < w; x += step) {
            g.beginPath();
            g.moveTo(x, 0);
            g.lineTo(x, h);
            g.stroke();
        }
}
function drawStroke(g, s, k, bg) {
    g.globalCompositeOperation = s.e ? 'destination-out' : 'source-over';
    g.strokeStyle = ink(s.c, bg);
    g.lineWidth = s.w * k * (s.e ? 3 : 1);
    g.lineCap = 'round';
    g.lineJoin = 'round';
    const p = s.p;
    g.beginPath();
    g.moveTo(p[0] * k, p[1] * k);
    if (p.length === 2)
        g.lineTo(p[0] * k + 0.1, p[1] * k);
    for (let i = 2; i < p.length; i += 2)
        g.lineTo(p[i] * k, p[i + 1] * k);
    g.stroke();
    g.globalCompositeOperation = 'source-over';
}
function Board({ scope, title }) {
    const { t } = useI18n();
    const { role, mode } = useSettings();
    const wrap = useRef(null);
    const paperC = useRef(null);
    const inkC = useRef(null);
    const [strokes, setStrokes] = useState([]);
    const [redo, setRedo] = useState([]);
    const [colour, setColour] = useState('ink');
    const [size, setSize] = useState(SIZES[1]);
    const [eraser, setEraser] = useState(false);
    const [bg, setBg] = useState('light');
    const [paper, setPaper] = useState('lines');
    const [savedId, setSavedId] = useState(null);
    const [dirty, setDirty] = useState(false);
    const [panel, setPanel] = useState('none');
    const [toast, setToast] = useState('');
    const [dims, setDims] = useState({ w: 0, h: 0 });
    const cur = useRef(null);
    // open the latest board saved for this lesson, if any
    useEffect(() => {
        const last = listBoards().filter((b) => b.scope === scope).sort((a, b) => b.at - a.at)[0];
        if (last)
            load(last);
        // eslint-disable-next-line react-hooks/exhaustive-deps
    }, [scope]);
    useEffect(() => {
        const el = wrap.current;
        const ro = new ResizeObserver(() => setDims({ w: el.clientWidth, h: el.clientHeight }));
        ro.observe(el);
        return () => ro.disconnect();
    }, []);
    const k = dims.w / LW;
    useEffect(() => {
        const dpr = window.devicePixelRatio || 1;
        for (const c of [paperC.current, inkC.current]) {
            c.width = dims.w * dpr;
            c.height = dims.h * dpr;
            c.getContext('2d').setTransform(dpr, 0, 0, dpr, 0, 0);
        }
        drawPaper(paperC.current.getContext('2d'), dims.w, dims.h, bg, paper, k);
        const g = inkC.current.getContext('2d');
        g.clearRect(0, 0, dims.w, dims.h);
        strokes.forEach((s) => drawStroke(g, s, k, bg));
    }, [dims, strokes, bg, paper, k]);
    const flash = (m) => {
        setToast(m);
        setTimeout(() => setToast(''), 1800);
    };
    const pos = (e) => {
        const r = inkC.current.getBoundingClientRect();
        return [Math.round(((e.clientX - r.left) / k) * 10) / 10, Math.round(((e.clientY - r.top) / k) * 10) / 10];
    };
    const down = (e) => {
        if (e.button > 0)
            return;
        e.target.setPointerCapture(e.pointerId);
        cur.current = { c: colour, w: size, ...(eraser ? { e: 1 } : {}), p: pos(e) };
        drawStroke(inkC.current.getContext('2d'), cur.current, k, bg);
    };
    const move = (e) => {
        const s = cur.current;
        if (!s)
            return;
        const pts = e.nativeEvent.getCoalescedEvents?.() ?? [e.nativeEvent];
        const g = inkC.current.getContext('2d');
        for (const pe of pts) {
            const r = inkC.current.getBoundingClientRect();
            const x = Math.round(((pe.clientX - r.left) / k) * 10) / 10;
            const y = Math.round(((pe.clientY - r.top) / k) * 10) / 10;
            const n = s.p.length;
            drawStroke(g, { ...s, p: [s.p[n - 2], s.p[n - 1], x, y] }, k, bg);
            s.p.push(x, y);
        }
    };
    const up = () => {
        if (!cur.current)
            return;
        const s = cur.current;
        cur.current = null;
        setStrokes((a) => [...a, s]);
        setRedo([]);
        setDirty(true);
    };
    function load(b) {
        setStrokes(b.strokes);
        setBg(b.bg);
        setPaper(b.paper);
        setSavedId(b.id);
        setRedo([]);
        setDirty(false);
        setPanel('none');
    }
    const image = (w) => {
        const c = document.createElement('canvas');
        const h = Math.round((dims.h / dims.w) * w);
        c.width = w;
        c.height = h;
        const g = c.getContext('2d');
        const kk = w / LW;
        drawPaper(g, w, h, bg, paper, kk);
        const layer = document.createElement('canvas');
        layer.width = w;
        layer.height = h;
        const lg = layer.getContext('2d');
        strokes.forEach((s) => drawStroke(lg, s, kk, bg));
        g.drawImage(layer, 0, 0);
        return c;
    };
    const save = () => {
        const all = listBoards();
        const who = mode === 'tutor' && role === 'tutor' ? 'tutor' : 'student';
        const rec = {
            id: savedId ?? Math.random().toString(36).slice(2, 10),
            scope, title, at: Date.now(), who, bg, paper, strokes,
            thumb: image(320).toDataURL('image/jpeg', 0.7),
        };
        try {
            writeBoards([rec, ...all.filter((b) => b.id !== rec.id)]);
            setSavedId(rec.id);
            setDirty(false);
            flash(t('boardSaved'));
            return true;
        }
        catch {
            flash(t('boardFull'));
            return false;
        }
    };
    const share = async () => {
        const blob = await new Promise((res) => image(1600).toBlob((b) => res(b), 'image/png'));
        const file = new File([blob], `yusr-board-${new Date().toISOString().slice(0, 10)}.png`, { type: 'image/png' });
        if (navigator.canShare?.({ files: [file] })) {
            try {
                await navigator.share({ files: [file], title });
            }
            catch {
                /* cancelled */
            }
            return;
        }
        const a = document.createElement('a');
        a.href = URL.createObjectURL(blob);
        a.download = file.name;
        a.click();
        setTimeout(() => URL.revokeObjectURL(a.href), 2000);
    };
    const undo = () => {
        if (!strokes.length)
            return;
        setRedo((r) => [...r, strokes[strokes.length - 1]]);
        setStrokes((a) => a.slice(0, -1));
        setDirty(true);
    };
    const redoOne = () => {
        if (!redo.length)
            return;
        setStrokes((a) => [...a, redo[redo.length - 1]]);
        setRedo((r) => r.slice(0, -1));
        setDirty(true);
    };
    const clear = () => {
        if (!strokes.length)
            return;
        setRedo([]);
        setStrokes([]);
        setDirty(true);
    };
    const fresh = () => {
        setStrokes([]);
        setRedo([]);
        setSavedId(null);
        setDirty(false);
        setPanel('none');
    };
    const tryClose = () => (dirty && strokes.length ? setPanel('leave') : closeBoard());
    useEffect(() => {
        const onKey = (e) => {
            if (e.key === 'Escape')
                tryClose();
            if ((e.metaKey || e.ctrlKey) && e.key === 'z')
                (e.shiftKey ? redoOne : undo)();
        };
        window.addEventListener('keydown', onKey);
        return () => window.removeEventListener('keydown', onKey);
    });
    return (_jsxs("div", { className: `board board-${bg}`, role: "dialog", "aria-label": t('board'), children: [_jsxs("div", { className: "board-top", children: [_jsx("button", { className: "board-btn", onClick: tryClose, "aria-label": t('close'), title: t('close'), children: _jsx(Icon, { name: "close" }) }), _jsxs("div", { className: "board-title", children: [_jsx("b", { children: t('board') }), _jsx("span", { children: title })] }), _jsx("button", { className: "board-btn", onClick: undo, disabled: !strokes.length, title: t('undo'), "aria-label": t('undo'), children: _jsx(Icon, { name: "undo" }) }), _jsx("button", { className: "board-btn", onClick: redoOne, disabled: !redo.length, title: t('redo'), "aria-label": t('redo'), children: _jsx("span", { className: "flip-x", children: _jsx(Icon, { name: "undo" }) }) }), _jsx("button", { className: "board-btn", onClick: () => setPanel(panel === 'list' ? 'none' : 'list'), title: t('boardSavedList'), "aria-label": t('boardSavedList'), children: _jsx(Icon, { name: "folder" }) }), _jsx("button", { className: "board-btn", onClick: share, title: t('boardShare'), "aria-label": t('boardShare'), children: _jsx(Icon, { name: "share" }) }), _jsxs("button", { className: `board-save ${dirty ? 'on' : ''}`, onClick: save, children: [_jsx(Icon, { name: "save" }), " ", _jsx("span", { children: t('save') })] })] }), _jsxs("div", { className: "board-area", ref: wrap, children: [_jsx("canvas", { ref: paperC, className: "board-canvas" }), _jsx("canvas", { ref: inkC, className: `board-canvas ink ${eraser ? 'erasing' : ''}`, onPointerDown: down, onPointerMove: move, onPointerUp: up, onPointerCancel: up }), !strokes.length && _jsx("div", { className: "board-hint", children: t('boardHint') })] }), _jsxs("div", { className: "board-tools", children: [_jsx("div", { className: "board-group", children: COLOURS.map((c) => (_jsx("button", { className: `swatch ${!eraser && colour === c ? 'on' : ''}`, style: { background: ink(c, bg) }, onClick: () => (setColour(c), setEraser(false)), "aria-label": c }, c))) }), _jsx("div", { className: "board-group", children: SIZES.map((s) => (_jsx("button", { className: `size ${size === s ? 'on' : ''}`, onClick: () => setSize(s), "aria-label": `${s}`, children: _jsx("i", { style: { width: s + 4, height: s + 4 } }) }, s))) }), _jsxs("div", { className: "board-group", children: [_jsx("button", { className: `tool ${eraser ? 'on' : ''}`, onClick: () => setEraser(!eraser), title: t('eraser'), "aria-label": t('eraser'), children: _jsx(Icon, { name: "eraser" }) }), _jsx("button", { className: "tool", onClick: clear, title: t('boardClear'), "aria-label": t('boardClear'), children: _jsx(Icon, { name: "trash" }) }), _jsx("button", { className: "tool", onClick: () => setPaper(paper === 'plain' ? 'lines' : paper === 'lines' ? 'grid' : 'plain'), title: t('boardPaper'), "aria-label": t('boardPaper'), children: _jsx(Icon, { name: paper === 'grid' ? 'grid' : paper === 'lines' ? 'lines' : 'square' }) }), _jsx("button", { className: "tool", onClick: () => setBg(bg === 'light' ? 'dark' : 'light'), title: t('boardColour'), "aria-label": t('boardColour'), children: _jsx(Icon, { name: bg === 'light' ? 'moon' : 'sun' }) })] })] }), toast && _jsx("div", { className: "board-toast", children: toast }), panel === 'list' && _jsx(SavedList, { scope: scope, onOpen: load, onNew: fresh, onClose: () => setPanel('none') }), panel === 'leave' && (_jsx("div", { className: "board-sheet-bg", onClick: () => setPanel('none'), children: _jsxs("div", { className: "board-sheet", onClick: (e) => e.stopPropagation(), children: [_jsx("h3", { children: t('boardLeaveQ') }), _jsxs("div", { className: "btn-row", children: [_jsx("button", { className: "btn", onClick: () => save() && closeBoard(), children: t('save') }), _jsx("button", { className: "btn ghost", onClick: closeBoard, children: t('boardDontSave') }), _jsx("button", { className: "btn text", onClick: () => setPanel('none'), children: t('cancel') })] })] }) }))] }));
}
function SavedList({ scope, onOpen, onNew, onClose }) {
    const { t, lang } = useI18n();
    const [all, setAll] = useState(listBoards);
    const [onlyHere, setOnlyHere] = useState(scope !== 'free');
    const items = all.filter((b) => !onlyHere || b.scope === scope).sort((a, b) => b.at - a.at);
    const del = (id) => {
        const next = all.filter((b) => b.id !== id);
        writeBoards(next);
        setAll(next);
    };
    const fmt = new Intl.DateTimeFormat(lang === 'ar' ? 'ar' : lang, { day: 'numeric', month: 'short', hour: '2-digit', minute: '2-digit' });
    return (_jsx("div", { className: "board-sheet-bg", onClick: onClose, children: _jsxs("div", { className: "board-sheet list", onClick: (e) => e.stopPropagation(), children: [_jsxs("div", { className: "board-sheet-head", children: [_jsx("h3", { children: t('boardSavedList') }), _jsxs("button", { className: "btn small", onClick: onNew, children: ["+ ", t('boardNew')] })] }), scope !== 'free' && (_jsxs("div", { className: "seg small", children: [_jsx("span", { className: `seg-thumb ${onlyHere ? '' : 'end'}` }), _jsx("button", { className: onlyHere ? 'on' : '', onClick: () => setOnlyHere(true), children: t('boardThisLesson') }), _jsx("button", { className: !onlyHere ? 'on' : '', onClick: () => setOnlyHere(false), children: t('boardAll') })] })), !items.length && _jsx("p", { className: "muted", children: t('boardNone') }), _jsx("div", { className: "board-grid", children: items.map((b) => (_jsxs("div", { className: "board-item", children: [_jsx("button", { className: "board-thumb", onClick: () => onOpen(b), children: _jsx("img", { src: b.thumb, alt: "" }) }), _jsxs("div", { className: "board-meta", children: [_jsx("span", { className: "board-item-t", children: b.title }), _jsxs("span", { className: "muted", children: [fmt.format(b.at), " \u00B7 ", b.who === 'tutor' ? t('iAmTutor') : t('iAmStudent')] })] }), _jsx("button", { className: "board-btn small", onClick: () => del(b.id), "aria-label": t('delete'), children: _jsx(Icon, { name: "trash" }) })] }, b.id))) })] }) }));
}
