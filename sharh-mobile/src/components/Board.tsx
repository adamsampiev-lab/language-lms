// Whiteboard: a full-screen drawing surface that opens over any page (lesson or home).
// Strokes are kept as vectors in logical units (page width = 1000), so a board looks the
// same on a phone and on a laptop. Saving is optional: the student or the tutor presses
// "Save", and the board goes to localStorage ('sharh.boards') with a small preview.
import { useEffect, useMemo, useRef, useState } from 'react';
import { useI18n } from '../i18n';
import { scoped } from '../store';
import { useAccount } from '../backend';
import { isGuest, noteState } from '../backend';
import { closeBoard, drafts, sendBoard, setBoardSink, type Bg, type BoardOp, type Paper, type Sheet, type Stroke } from './BoardHost';
import { Icon } from './ui';

type SavedBoard = { id: string; scope: string; title: string; at: number; who: string; bg: Bg; paper: Paper; strokes: Stroke[]; thumb: string };

const KEY = 'sharh.boards';
const LW = 1000; // logical width
const COLOURS = ['ink', '#D4A437', '#C8323C', '#2E6FB0', '#2E8B57'];
const SIZES = [3, 7, 16];

/** Every stroke has a name, so that "undo" takes the same one off both screens. */
const newId = () => Math.random().toString(36).slice(2, 9);
const named = (l: Stroke[]) => l.map((s) => (s.id ? s : { ...s, id: newId() }));

function listBoards(): SavedBoard[] {
  try {
    return JSON.parse(localStorage.getItem(scoped(KEY)) || '[]');
  } catch {
    return [];
  }
}
function writeBoards(b: SavedBoard[]) {
  localStorage.setItem(scoped(KEY), JSON.stringify(b));
}

const ink = (c: string, bg: Bg) => (c === 'ink' ? (bg === 'dark' ? '#F3EBD8' : '#15120D') : c);

function drawPaper(g: CanvasRenderingContext2D, w: number, h: number, bg: Bg, paper: Paper, k: number) {
  g.fillStyle = bg === 'dark' ? '#14201C' : '#FBF7EE';
  g.fillRect(0, 0, w, h);
  if (paper === 'plain') return;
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

const fontPx = (w: number) => (w <= 3 ? 22 : w <= 7 ? 34 : 56);
function drawStroke(g: CanvasRenderingContext2D, s: Stroke, k: number, bg: Bg) {
  if (s.tx !== undefined) {
    const px = fontPx(s.w);
    g.fillStyle = ink(s.c, bg);
    g.font = `${px * k}px 'Noto Naskh Arabic', Figtree, system-ui, sans-serif`;
    g.textBaseline = 'top';
    const rtl = /[\u0600-\u06ff]/.test(s.tx);
    g.direction = rtl ? 'rtl' : 'ltr';
    g.textAlign = 'left';
    s.tx.split('\n').forEach((line, i) => g.fillText(line, s.p[0] * k, (s.p[1] + i * px * 1.45) * k));
    g.direction = 'ltr';
    return;
  }
  g.globalCompositeOperation = s.e ? 'destination-out' : 'source-over';
  g.strokeStyle = ink(s.c, bg);
  g.lineWidth = s.w * k * (s.e ? 3 : 1);
  g.lineCap = 'round';
  g.lineJoin = 'round';
  const p = s.p;
  g.beginPath();
  g.moveTo(p[0] * k, p[1] * k);
  if (p.length === 2) g.lineTo(p[0] * k + 0.1, p[1] * k);
  for (let i = 2; i < p.length; i += 2) g.lineTo(p[i] * k, p[i + 1] * k);
  g.stroke();
  g.globalCompositeOperation = 'source-over';
}

/** given = the drawing the other person of a live lesson opened; shared = both draw on it. */
export function Board({ scope, title, given, shared }: { scope: string; title: string; given?: Sheet; shared: boolean }) {
  const { t } = useI18n();
  const { user } = useAccount();
  const wrap = useRef<HTMLDivElement>(null);
  const paperC = useRef<HTMLCanvasElement>(null);
  const inkC = useRef<HTMLCanvasElement>(null);
  const [strokes, setStrokes] = useState<Stroke[]>([]);
  const [redo, setRedo] = useState<Stroke[]>([]);
  const [colour, setColour] = useState('ink');
  const [size, setSize] = useState(SIZES[1]);
  const [eraser, setEraser] = useState(false);
  const [bg, setBg] = useState<Bg>('light');
  const [paper, setPaper] = useState<Paper>('lines');
  const [savedId, setSavedId] = useState<string | null>(null);
  const [dirty, setDirty] = useState(false);
  const [panel, setPanel] = useState<'none' | 'list' | 'leave'>('none');
  const [toast, setToast] = useState('');
  const [dims, setDims] = useState({ w: 0, h: 0 });
  const cur = useRef<Stroke | null>(null);
  // the height of a shared sheet; an older drawing may go lower
  const tall = useMemo(() => Math.max(LW, ...strokes.map((s) => Math.ceil((Math.max(...s.p.filter((_, i) => i % 2)) + 20) / 100) * 100)), [strokes]);
  const [textMode, setTextMode] = useState(false);
  const [typing, setTyping] = useState<{ x: number; y: number; v: string } | null>(null);
  const commitText = () => {
    if (typing && typing.v.trim()) {
      add({ c: colour, w: size, p: [typing.x, typing.y], tx: typing.v.replace(/\s+$/, '') });
    }
    setTyping(null);
  };

  const me = (user?.uid ?? '').slice(0, 8);
  const guest = shared && isGuest(); // a student in a group: the sheet belongs to everyone
  const gone = useRef(new Set<string>()); // taken off: a late copy does not bring them back
  // the drawing as it is this very moment: several actions may come before the next render
  const now = useRef(strokes);
  const change = (f: (a: Stroke[]) => Stroke[]) => setStrokes((now.current = f(now.current)));
  const add = (s0: Stroke) => {
    const s = { ...s0, id: newId(), ...(shared && me ? { u: me } : {}) };
    change((a) => [...a, s]);
    setRedo([]);
    setDirty(true);
    sendBoard({ op: 'add', s });
  };
  const put = (x: Sheet) => {
    change(() => x.strokes);
    setBg(x.bg);
    setPaper(x.paper);
  };
  /** The other person did something on the shared board. */
  const apply = (o: BoardOp) => {
    if (o.op === 'add') change((a) => (gone.current.has(o.s.id ?? '') || a.some((x) => x.id === o.s.id) ? a : [...a, o.s]));
    else if (o.op === 'del') gone.current.add(o.id), change((a) => a.filter((x) => x.id !== o.id));
    else if (o.op === 'look') return setBg(o.bg), setPaper(o.paper);
    else if (o.op === 'set') put(o.sheet);
    else if (o.op === 'save') return void save();
    setDirty(true);
  };
  const applyNow = useRef(apply);
  applyNow.current = apply;
  const opened = useRef(false);
  const tell = (x: Sheet) => {
    if (!opened.current) sendBoard({ op: 'open', scope, title, sheet: x });
    opened.current = true;
  };

  // the drawing the other person opened, else the unsaved drawing of this visit, else the latest board saved for this lesson, if any
  useEffect(() => {
    const d = drafts.get(scope);
    const last = listBoards().filter((b) => b.scope === scope).sort((a, b) => b.at - a.at)[0];
    if (given) put(given);
    else if (d) {
      put(d);
      setSavedId(d.savedId);
      setDirty(d.dirty);
      tell({ strokes: d.strokes, bg: d.bg, paper: d.paper });
    } else if (last) {
      const x = { strokes: named(last.strokes), bg: last.bg, paper: last.paper };
      put(x);
      setSavedId(last.id);
      tell(x);
    } else tell({ strokes: [], bg: 'light', paper: 'lines' });
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [scope]);
  useEffect(() => {
    if (strokes.length || dirty) drafts.set(scope, { strokes, bg, paper, savedId, dirty });
    else drafts.delete(scope);
    // for someone who joins or reloads the page while the board is open
    if (shared) noteState('*board', { op: 'open', scope, title, sheet: { strokes, bg, paper } });
  }, [scope, title, shared, strokes, bg, paper, savedId, dirty]);
  useEffect(() => {
    if (!shared) return;
    setBoardSink((o) => applyNow.current(o));
    return () => setBoardSink(null);
  }, [shared]);

  useEffect(() => {
    const el = wrap.current!;
    // a shared board is one sheet of the same proportions on a phone and on a computer: whatever one
    // draws, the other sees
    const fit = () => {
      const [w, h] = [el.clientWidth, el.clientHeight];
      const z = Math.min(w / LW, h / tall);
      setDims(shared ? { w: Math.round(LW * z), h: Math.round(tall * z) } : { w, h });
    };
    const ro = new ResizeObserver(fit);
    ro.observe(el);
    return () => ro.disconnect();
  }, [shared, tall]);

  const k = dims.w / LW;
  useEffect(() => {
    const dpr = window.devicePixelRatio || 1;
    for (const c of [paperC.current!, inkC.current!]) {
      c.width = dims.w * dpr;
      c.height = dims.h * dpr;
      c.getContext('2d')!.setTransform(dpr, 0, 0, dpr, 0, 0);
    }
    drawPaper(paperC.current!.getContext('2d')!, dims.w, dims.h, bg, paper, k);
    const g = inkC.current!.getContext('2d')!;
    g.clearRect(0, 0, dims.w, dims.h);
    strokes.forEach((s) => drawStroke(g, s, k, bg));
    if (cur.current) drawStroke(g, cur.current, k, bg); // the other person drew while I am drawing
  }, [dims, strokes, bg, paper, k]);

  const flash = (m: string) => {
    setToast(m);
    setTimeout(() => setToast(''), 1800);
  };

  const pos = (e: React.PointerEvent) => {
    const r = inkC.current!.getBoundingClientRect();
    return [Math.round(((e.clientX - r.left) / k) * 10) / 10, Math.round(((e.clientY - r.top) / k) * 10) / 10];
  };
  const down = (e: React.PointerEvent) => {
    if (e.button > 0) return;
    if (textMode) {
      e.preventDefault();
      commitText();
      const [x, y] = pos(e);
      setTyping({ x, y, v: '' });
      return;
    }
    (e.target as Element).setPointerCapture(e.pointerId);
    cur.current = { c: colour, w: size, ...(eraser ? { e: 1 as const } : {}), p: pos(e) };
    drawStroke(inkC.current!.getContext('2d')!, cur.current, k, bg);
  };
  const move = (e: React.PointerEvent) => {
    const s = cur.current;
    if (!s) return;
    const pts = (e.nativeEvent as PointerEvent).getCoalescedEvents?.() ?? [e.nativeEvent];
    const g = inkC.current!.getContext('2d')!;
    for (const pe of pts) {
      const r = inkC.current!.getBoundingClientRect();
      const x = Math.round(((pe.clientX - r.left) / k) * 10) / 10;
      const y = Math.round(((pe.clientY - r.top) / k) * 10) / 10;
      const n = s.p.length;
      drawStroke(g, { ...s, p: [s.p[n - 2], s.p[n - 1], x, y] }, k, bg);
      s.p.push(x, y);
    }
  };
  const up = () => {
    if (!cur.current) return;
    const s = cur.current;
    cur.current = null;
    add(s);
  };

  function load(b: SavedBoard) {
    const x = { strokes: named(b.strokes), bg: b.bg, paper: b.paper };
    put(x);
    sendBoard({ op: 'set', sheet: x });
    setSavedId(b.id);
    setRedo([]);
    setDirty(false);
    setPanel('none');
  }

  const image = (w: number) => {
    const c = document.createElement('canvas');
    const h = Math.round((dims.h / dims.w) * w);
    c.width = w;
    c.height = h;
    const g = c.getContext('2d')!;
    const kk = w / LW;
    drawPaper(g, w, h, bg, paper, kk);
    const layer = document.createElement('canvas');
    layer.width = w;
    layer.height = h;
    const lg = layer.getContext('2d')!;
    now.current.forEach((s) => drawStroke(lg, s, kk, bg));
    g.drawImage(layer, 0, 0);
    return c;
  };

  const save = () => {
    const all = listBoards();
    const who = user && user.role !== 'student' ? 'tutor' : 'student';
    const rec: SavedBoard = {
      id: savedId ?? Math.random().toString(36).slice(2, 10),
      scope, title, at: Date.now(), who, bg, paper, strokes: now.current,
      thumb: image(320).toDataURL('image/jpeg', 0.7),
    };
    try {
      writeBoards([rec, ...all.filter((b) => b.id !== rec.id)]);
      setSavedId(rec.id);
      setDirty(false);
      flash(t('boardSaved'));
      return true;
    } catch {
      flash(t('boardFull'));
      return false;
    }
  };

  const share = async () => {
    const blob: Blob = await new Promise((res) => image(1600).toBlob((b) => res(b!), 'image/png'));
    const file = new File([blob], `sharh-board-${new Date().toISOString().slice(0, 10)}.png`, { type: 'image/png' });
    if (navigator.canShare?.({ files: [file] })) {
      try {
        await navigator.share({ files: [file], title });
      } catch {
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

  // on a common board everyone takes back only what they drew
  const lastMine = [...strokes].reverse().find((s) => !shared || !s.u || s.u === me);
  const undo = () => {
    const s = lastMine;
    if (!s) return;
    setRedo((r) => [...r, s]);
    gone.current.add(s.id ?? '');
    change((a) => a.filter((x) => x !== s));
    sendBoard({ op: 'del', id: s.id ?? '' });
    setDirty(true);
  };
  const redoOne = () => {
    if (!redo.length) return;
    const s = { ...redo[redo.length - 1], id: newId() };
    change((a) => [...a, s]);
    sendBoard({ op: 'add', s });
    setRedo((r) => r.slice(0, -1));
    setDirty(true);
  };
  const clear = () => {
    if (!strokes.length) return;
    setRedo([]);
    setDirty(true);
    if (guest) {
      // a student clears only own strokes, not the tutor's or the others'
      const own = strokes.filter((s) => s.u === me);
      own.forEach((s) => (gone.current.add(s.id ?? ''), sendBoard({ op: 'del', id: s.id ?? '' })));
      return change((a) => a.filter((s) => !own.includes(s)));
    }
    change(() => []);
    sendBoard({ op: 'set', sheet: { strokes: [], bg, paper } });
  };
  const look = (b: Bg, p: Paper) => {
    setBg(b);
    setPaper(p);
    sendBoard({ op: 'look', bg: b, paper: p });
  };
  const fresh = () => {
    sendBoard({ op: 'set', sheet: { strokes: [], bg, paper } });
    change(() => []);
    setRedo([]);
    setSavedId(null);
    setDirty(false);
    setPanel('none');
  };
  const tryClose = () => (dirty && strokes.length ? setPanel('leave') : closeBoard());

  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape') tryClose();
      if ((e.metaKey || e.ctrlKey) && e.key === 'z') (e.shiftKey ? redoOne : undo)();
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  });

  return (
    <div className={`board board-${bg}`} role="dialog" aria-label={t('board')}>
      <div className="board-top">
        <button className="board-btn" onClick={tryClose} aria-label={t('close')} title={t('close')}>
          <Icon name="close" />
        </button>
        <div className="board-title">
          <b>{t('board')}</b>
          <span>{title}</span>
        </div>
        <button className="board-btn" onClick={undo} disabled={!lastMine} title={t('undo')} aria-label={t('undo')}>
          <Icon name="undo" />
        </button>
        <button className="board-btn" onClick={redoOne} disabled={!redo.length} title={t('redo')} aria-label={t('redo')}>
          <span className="flip-x">
            <Icon name="undo" />
          </span>
        </button>
        {!guest && (
        <button className="board-btn" onClick={() => setPanel(panel === 'list' ? 'none' : 'list')} title={t('boardSavedList')} aria-label={t('boardSavedList')}>
          <Icon name="folder" />
        </button>
        )}
        <button className="board-btn" onClick={share} title={t('boardShare')} aria-label={t('boardShare')}>
          <Icon name="share" />
        </button>
        <button className={`board-save ${dirty ? 'on' : ''}`} onClick={() => save() && sendBoard({ op: 'save' })}>
          <Icon name="save" /> <span>{t('save')}</span>
        </button>
      </div>

      <div className="board-area" ref={wrap}>
        <div className={`board-page ${shared ? 'one' : ''}`} style={shared ? { width: dims.w, height: dims.h } : undefined}>
        <canvas ref={paperC} className="board-canvas" />
        <canvas
          ref={inkC}
          className={`board-canvas ink ${eraser ? 'erasing' : ''}`}
          onPointerDown={down}
          onPointerMove={move}
          onPointerUp={up}
          onPointerCancel={up}
        />
        {typing && (
          <textarea
            className="board-type"
            autoFocus
            dir="auto"
            value={typing.v}
            placeholder={t('boardTypeHere')}
            style={{ left: typing.x * k, top: typing.y * k, fontSize: fontPx(size) * k, color: ink(colour, bg) }}
            onChange={(e) => setTyping({ ...typing, v: e.target.value })}
            onBlur={commitText}
            onKeyDown={(e) => e.key === 'Escape' && setTyping(null)}
          />
        )}
        {!strokes.length && !typing && <div className="board-hint">{textMode ? t('boardTextHint') : t('boardHint')}</div>}
        </div>
      </div>

      <div className="board-tools">
        <div className="board-group">
          {COLOURS.map((c) => (
            <button
              key={c}
              className={`swatch ${!eraser && colour === c ? 'on' : ''}`}
              style={{ background: ink(c, bg) }}
              onClick={() => (setColour(c), setEraser(false), typing && setTyping({ ...typing }))}
              aria-label={c}
            />
          ))}
        </div>
        <div className="board-group">
          {SIZES.map((s) => (
            <button key={s} className={`size ${size === s ? 'on' : ''}`} onClick={() => setSize(s)} aria-label={`${s}`}>
              <i style={{ width: s + 4, height: s + 4 }} />
            </button>
          ))}
        </div>
        <div className="board-group">
          <button className={`tool text-tool ${textMode ? 'on' : ''}`} onClick={() => (commitText(), setTextMode(!textMode), setEraser(false))} title={t('boardText')} aria-label={t('boardText')}>
            T
          </button>
          <button className={`tool ${eraser ? 'on' : ''}`} onClick={() => (setEraser(!eraser), setTextMode(false))} title={t('eraser')} aria-label={t('eraser')}>
            <Icon name="eraser" />
          </button>
          <button className="tool" onClick={clear} title={t('boardClear')} aria-label={t('boardClear')}>
            <Icon name="trash" />
          </button>
          <button className="tool" onClick={() => look(bg, paper === 'plain' ? 'lines' : paper === 'lines' ? 'grid' : 'plain')} title={t('boardPaper')} aria-label={t('boardPaper')}>
            <Icon name={paper === 'grid' ? 'grid' : paper === 'lines' ? 'lines' : 'square'} />
          </button>
          <button className="tool" onClick={() => look(bg === 'light' ? 'dark' : 'light', paper)} title={t('boardColour')} aria-label={t('boardColour')}>
            <Icon name={bg === 'light' ? 'moon' : 'sun'} />
          </button>
        </div>
      </div>

      {toast && <div className="board-toast">{toast}</div>}

      {panel === 'list' && <SavedList scope={scope} onOpen={load} onNew={fresh} onClose={() => setPanel('none')} />}

      {panel === 'leave' && (
        <div className="board-sheet-bg" onClick={() => setPanel('none')}>
          <div className="board-sheet" onClick={(e) => e.stopPropagation()}>
            <h3>{t('boardLeaveQ')}</h3>
            <div className="btn-row">
              <button className="btn" onClick={() => save() && (sendBoard({ op: 'save' }), closeBoard())}>
                {t('save')}
              </button>
              <button className="btn ghost" onClick={() => closeBoard(true)}>
                {t('boardDontSave')}
              </button>
              <button className="btn text" onClick={() => setPanel('none')}>
                {t('cancel')}
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

function SavedList({ scope, onOpen, onNew, onClose }: { scope: string; onOpen: (b: SavedBoard) => void; onNew: () => void; onClose: () => void }) {
  const { t, lang } = useI18n();
  const [all, setAll] = useState(listBoards);
  const [onlyHere, setOnlyHere] = useState(scope !== 'free');
  const items = all.filter((b) => !onlyHere || b.scope === scope).sort((a, b) => b.at - a.at);
  const del = (id: string) => {
    const next = all.filter((b) => b.id !== id);
    writeBoards(next);
    setAll(next);
  };
  const fmt = new Intl.DateTimeFormat(lang === 'ar' ? 'ar' : lang, { day: 'numeric', month: 'short', hour: '2-digit', minute: '2-digit' });
  return (
    <div className="board-sheet-bg" onClick={onClose}>
      <div className="board-sheet list" onClick={(e) => e.stopPropagation()}>
        <div className="board-sheet-head">
          <h3>{t('boardSavedList')}</h3>
          <button className="btn small" onClick={onNew}>
            + {t('boardNew')}
          </button>
        </div>
        {scope !== 'free' && (
          <div className="seg small">
            <span className={`seg-thumb ${onlyHere ? '' : 'end'}`} />
            <button className={onlyHere ? 'on' : ''} onClick={() => setOnlyHere(true)}>
              {t('boardThisLesson')}
            </button>
            <button className={!onlyHere ? 'on' : ''} onClick={() => setOnlyHere(false)}>
              {t('boardAll')}
            </button>
          </div>
        )}
        {!items.length && <p className="muted">{t('boardNone')}</p>}
        <div className="board-grid">
          {items.map((b) => (
            <div key={b.id} className="board-item">
              <button className="board-thumb" onClick={() => onOpen(b)}>
                <img src={b.thumb} alt="" />
              </button>
              <div className="board-meta">
                <span className="board-item-t">{b.title}</span>
                <span className="muted">
                  {fmt.format(b.at)} · {b.who === 'tutor' ? t('iAmTutor') : t('iAmStudent')}
                </span>
              </div>
              <button className="board-btn small" onClick={() => del(b.id)} aria-label={t('delete')}>
                <Icon name="trash" />
              </button>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
