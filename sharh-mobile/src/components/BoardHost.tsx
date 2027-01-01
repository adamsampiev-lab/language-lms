// Opens the whiteboard over any page; the board itself (Board.tsx) is loaded when first opened.
// In a live lesson the board is one for both (owner 2026-12-28): it opens, is drawn on, saved and closed
// on both screens. In a group too (owner 2026-12-30): everyone draws on one board. A student's action goes
// to the tutor's app, which passes it on to the others; until it comes back, the student's app sends it
// again (two students acting at once overwrite each other's message).
import { lazy, Suspense, useEffect, useSyncExternalStore } from 'react';
import { inLive, isGuest, leadsGroup, noteState, onAct, sendAct, sharedState } from '../backend';

const Board = lazy(() => import('./Board').then((m) => ({ default: m.Board })));

export type Stroke = { c: string; w: number; e?: 1; p: number[]; tx?: string; id?: string; u?: string }; // tx: typed text at p[0], p[1]; u: who drew it
export type Bg = 'light' | 'dark';
export type Paper = 'plain' | 'lines' | 'grid';
export interface Sheet {
  strokes: Stroke[];
  bg: Bg;
  paper: Paper;
}
/** What one person does on a shared board. */
export type BoardOp =
  | { op: 'open'; scope: string; title: string; sheet: Sheet }
  | { op: 'close'; drop: boolean } // drop = "don't save": nothing of it is kept
  | { op: 'add'; s: Stroke }
  | { op: 'del'; id: string }
  | { op: 'look'; bg: Bg; paper: Paper }
  | { op: 'set'; sheet: Sheet }
  | { op: 'save' };

// An unsaved drawing stays as a draft for this visit and comes back when the same board is opened
// again (closed with the phone's Back button, another page). «Don't save» drops it.
export type Draft = Sheet & { savedId: string | null; dirty: boolean };
export const drafts = new Map<string, Draft>();

interface Req {
  scope: string;
  title: string;
  sheet?: Sheet; // given = the other person opened it
  shared: boolean;
}
let req: Req | null = null;
const subs = new Set<() => void>();
const show = (r: Req | null) => {
  req = r;
  subs.forEach((f) => f());
};
// the other person's strokes that came before the board was drawn on the screen
let queue: BoardOp[] = [];
let sink: ((o: BoardOp) => void) | null = null;
export function setBoardSink(f: typeof sink) {
  sink = f;
  if (f) queue.splice(0).forEach(f);
}
type Sent = BoardOp & { n?: string; back?: 1 }; // n = the name of a group student's action; back = what is really on the board
let waiting: Sent[] = []; // my actions the tutor's app has not passed on yet
let again = 0;
let tries = 0;
const got = new Set<string>();
function resend() {
  clearTimeout(again);
  if (!waiting.length || !isGuest()) return void (waiting = []);
  again = window.setTimeout(() => {
    if (++tries > 8) return void (waiting = []);
    waiting.forEach((o) => sendAct('*board', o));
    resend();
  }, 2500);
}
export function sendBoard(o: BoardOp) {
  if (!req?.shared) return;
  if (!isGuest()) return sendAct('*board', o);
  const x: Sent = { ...o, n: Math.random().toString(36).slice(2, 10) };
  got.add(x.n!);
  waiting.push(x);
  tries = 0;
  sendAct('*board', x);
  resend();
}

// The phone's Back button closes the board (an extra history entry while it is open), and so does
// going to another address.
let pushed = false;
function open(r: Req) {
  if (!pushed) {
    history.pushState({ ...(history.state ?? {}), sharhBoard: true }, '');
    pushed = true;
  }
  queue = [];
  show(r);
}
export function openBoard(scope: string, title: string) {
  open({ scope, title, shared: inLive() });
}
function shut(drop: boolean) {
  if (drop && req) drafts.delete(req.scope);
  noteState('*board', null);
  show(null);
}
if (typeof window !== 'undefined') {
  window.addEventListener('popstate', () => {
    if (!req) return;
    pushed = false;
    sendBoard({ op: 'close', drop: false });
    shut(false);
  });
  window.addEventListener('hashchange', () => {
    pushed = false;
    if (req) shut(false);
  });
}
onAct(
  '*board',
  (v) => {
    const o = v as Sent;
    if (o.n) {
      waiting = waiting.filter((x) => x.n !== o.n);
      const known = got.has(o.n);
      got.add(o.n);
      // a student in a group: the others get it from here (a repeated one only goes round again)
      if (leadsGroup()) {
        // the board is open already (the student came back to it): what is on it stays
        const cur = o.op === 'open' && req?.shared ? (sharedState('*board') as BoardOp | undefined) : undefined;
        sendAct('*board', cur ? { ...cur, n: o.n, back: 1 } : o);
        if (cur) return;
      }
      if (known && !o.back) return;
    }
    if (o.op === 'open') {
      if (req?.scope === o.scope && req.shared) return void (sink ?? ((x) => queue.push(x)))({ op: 'set', sheet: o.sheet });
      return open({ scope: o.scope, title: o.title, sheet: o.sheet, shared: true });
    }
    if (!req?.shared) return;
    if (o.op === 'close') return closeBoard(o.drop, true);
    if (sink) sink(o);
    else queue.push(o);
  },
  false,
);
/** The page's own board (a lesson sets it); the top-bar button opens it, else the free board. */
let here: { scope: string; title: string } | null = null;
export function setBoardHere(v: { scope: string; title: string } | null) {
  here = v;
}
export function openHereBoard(freeTitle: string) {
  openBoard(here?.scope ?? 'free', here?.title ?? freeTitle);
}
/** drop = without saving; remote = the other person closed it. */
export function closeBoard(drop = false, remote = false) {
  // «don't save» of a student in a group drops only the own copy
  if (!remote) sendBoard({ op: 'close', drop: drop && !isGuest() });
  shut(drop);
  if (pushed && history.state?.sharhBoard) {
    pushed = false;
    history.back();
  }
  pushed = false;
}
const useBoardReq = () => useSyncExternalStore((f) => (subs.add(f), () => subs.delete(f)), () => req);

/** Mounted once in the Shell; shows the board when someone calls openBoard(). */
export function BoardHost() {
  const r = useBoardReq();
  useEffect(() => {
    if (!r) return;
    const o = document.body.style.overflow;
    document.body.style.overflow = 'hidden';
    return () => {
      document.body.style.overflow = o;
    };
  }, [r]);
  return r ? (
    <Suspense fallback={null}>
      <Board key={r.scope} scope={r.scope} title={r.title} given={r.sheet} shared={r.shared && inLive()} />
    </Suspense>
  ) : null;
}
