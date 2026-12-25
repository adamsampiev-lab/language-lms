// Opens the whiteboard over any page; the board itself (Board.tsx) is loaded when first opened.
import { lazy, Suspense, useEffect, useSyncExternalStore } from 'react';

const Board = lazy(() => import('./Board').then((m) => ({ default: m.Board })));

let req: { scope: string; title: string } | null = null;
const subs = new Set<() => void>();
// The phone's Back button closes the board (an extra history entry while it is open), and so does
// going to another address.
let pushed = false;
export function openBoard(scope: string, title: string) {
  req = { scope, title };
  if (!pushed) {
    history.pushState({ ...(history.state ?? {}), yusrBoard: true }, '');
    pushed = true;
  }
  subs.forEach((f) => f());
}
if (typeof window !== 'undefined') {
  window.addEventListener('popstate', () => {
    if (!req) return;
    pushed = false;
    req = null;
    subs.forEach((f) => f());
  });
  window.addEventListener('hashchange', () => {
    pushed = false;
    if (!req) return;
    req = null;
    subs.forEach((f) => f());
  });
}
/** The page's own board (a lesson sets it); the top-bar button opens it, else the free board. */
let here: { scope: string; title: string } | null = null;
export function setBoardHere(v: { scope: string; title: string } | null) {
  here = v;
}
export function openHereBoard(freeTitle: string) {
  openBoard(here?.scope ?? 'free', here?.title ?? freeTitle);
}
export function closeBoard() {
  req = null;
  subs.forEach((f) => f());
  if (pushed && history.state?.yusrBoard) {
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
      <Board key={r.scope} scope={r.scope} title={r.title} />
    </Suspense>
  ) : null;
}
