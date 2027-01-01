// Scrolling in a live lesson: what one person scrolls to, the other sees too (one-to-one: both ways;
// a group follows the tutor). Screens differ in size, so the place is sent as "this block, this far into
// it", not in pixels. Only scrolling by hand is sent, so two screens never push each other.
import { onAct, scope, sendAct, sharesView } from './backend';

const BLOCKS = '.page-title, .unit-title, h2, h3, .panel, .line, .choice, .card, .abc-card, .qa, .rep, .m-item, .hw-li, .rule, .cards-col > *, .grow-row, .fm-tr, .fm-row, .wlist-row, .pick, .speed, .flash, .lesson-nav';
interface Spot {
  p: string; // the page
  i: number; // block number
  n: number; // blocks on the page: another number = the pages differ, then f counts
  o: number; // how far into the block, 0–1
  f: number; // how far down the page, 0–1
}
const blocks = () => [...document.querySelectorAll<HTMLElement>('main ' + BLOCKS.split(', ').join(', main '))].filter((e) => e.offsetHeight > 0);
/** The strip and the top bar cover the top of the page: look at the line just under them. */
const line = () => Math.max(0, document.querySelector('.live-banner')?.getBoundingClientRect().bottom ?? 0, document.querySelector('.appbar')?.getBoundingClientRect().bottom ?? 0) + 8;
const room = () => Math.max(1, document.documentElement.scrollHeight - innerHeight);

function spot(): Spot {
  const l = blocks();
  const y = line();
  let i = -1;
  l.forEach((e, k) => e.getBoundingClientRect().top <= y && (i = k)); // the innermost block that has begun
  const r = i >= 0 ? l[i].getBoundingClientRect() : null;
  return { p: scope(), i, n: l.length, o: r ? Math.min(1, (y - r.top) / Math.max(1, r.height)) : 0, f: scrollY / room() };
}
function show(s: Spot) {
  if (s.p !== scope()) return;
  const l = blocks();
  let top = s.f * room();
  if (s.f > 0.995) top = room();
  else if (s.f < 0.005) top = 0;
  else if (l.length === s.n && s.i >= 0) {
    const r = l[s.i].getBoundingClientRect();
    top = scrollY + r.top + s.o * r.height - line();
  }
  if (Math.abs(top - scrollY) > 2) window.scrollTo({ top, behavior: 'smooth' });
}

let hand = 0; // the last touch, wheel or key
let last = 0; // the last scroll event of a movement begun by hand (a phone rolls on after the finger is up)
let timer = 0;
const send = () => {
  timer = 0;
  if (sharesView()) sendAct('*scroll', spot(), true);
};
export function startScrollSync() {
  const touched = () => (hand = Date.now());
  for (const e of ['wheel', 'touchstart', 'touchmove', 'pointerdown', 'keydown']) window.addEventListener(e, touched, { passive: true, capture: true });
  window.addEventListener('pointermove', (e) => e.buttons && touched(), { passive: true, capture: true });
  window.addEventListener(
    'scroll',
    () => {
      const now = Date.now();
      if (now - hand > 400 && now - last > 200) return; // moved by the app
      last = now;
      if (!timer && sharesView()) timer = window.setTimeout(send, 300);
    },
    { passive: true },
  );
  onAct('*scroll', (v) => {
    last = 0;
    hand = 0;
    show(v as Spot);
  });
}
