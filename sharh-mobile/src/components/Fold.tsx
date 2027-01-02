// The sections of a lesson as tabs of a folder (owner 2027-01-01): the open tab and the page are ONE piece
// of glass, cut by one outline; the outline slides to the tab that is opened. More than five sections
// scroll sideways on a phone. The glass lies UNDER the page, never around it: windows that open from a
// page are position: fixed and would be caught in backdrop-filter.
import { useLayoutEffect, useRef, type ReactNode } from 'react';

/** Outline of a page W × H whose top edge is at T, with a tab from a to b (none: a = b). */
function outline(W: number, H: number, T: number, a: number, b: number) {
  const r = 18;
  const q = 14;
  const f = 9;
  const end = `Q${W} ${H} ${W - r} ${H}H${r}Q0 ${H} 0 ${H - r}Z`;
  if (b - a < 2 * q) return `M0 ${H - r}V${T + r}Q0 ${T} ${r} ${T}H${W - r}Q${W} ${T} ${W} ${T + r}V${H - r}${end}`;
  const L = a < r + f;
  const R = b > W - r - f;
  if (L) a = 0;
  if (R) b = W;
  return (
    `M0 ${H - r}V${L ? q : T + r}` +
    (L ? `Q0 0 ${q} 0` : `Q0 ${T} ${r} ${T}H${a - f}Q${a} ${T} ${a} ${T - f}V${q}Q${a} 0 ${a + q} 0`) +
    `H${b - q}` +
    (R ? `Q${W} 0 ${W} ${q}V${H - r}` : `Q${b} 0 ${b} ${q}V${T - f}Q${b} ${T} ${b + f} ${T}H${W - r}Q${W} ${T} ${W} ${T + r}V${H - r}`) +
    end
  );
}

export function Fold({ at, children }: { at: string; children: ReactNode }) {
  const box = useRef<HTMLDivElement>(null);
  const last = useRef<[number, number] | null>(null);
  useLayoutEffect(() => {
    const e = box.current!;
    const glass = e.querySelector<HTMLElement>(':scope > .fold-glass')!;
    const line = e.querySelector<SVGPathElement>(':scope > .fold-line path')!;
    const nav = e.querySelector<HTMLElement>('.lesson-secs')!;
    const cur = nav.querySelector<HTMLElement>('[aria-current]');
    const page = () => e.querySelector<HTMLElement>('.step-panel, .finish');
    const draw = ([a, b]: [number, number]) => {
      const p = page();
      if (!p) return;
      let top = 0; // from the folder's edge, through the boxes between
      for (let x: HTMLElement | null = p; x && x !== e; x = x.offsetParent as HTMLElement | null) top += x.offsetTop;
      const d = outline(e.clientWidth, top + p.offsetHeight, top, a, b);
      glass.style.clipPath = `path("${d}")`;
      line.setAttribute('d', d);
    };
    const W = () => e.clientWidth;
    const place = (): [number, number] => {
      if (!cur) return [0, 0];
      const x = nav.offsetLeft + cur.offsetLeft - nav.scrollLeft;
      return [Math.max(0, x), Math.min(W(), x + cur.offsetWidth)];
    };
    // the open tab is always in sight; the page itself does not move
    if (cur && nav.scrollWidth > nav.clientWidth + 1) {
      const x = cur.offsetLeft - nav.scrollLeft;
      const over = x < 0 ? x - 40 : x + cur.offsetWidth > nav.clientWidth ? x + cur.offsetWidth - nav.clientWidth + 40 : 0;
      if (over) nav.scrollLeft += over;
    }
    const from = last.current;
    const to = place();
    last.current = to;
    let frame = 0;
    if (from && to[1] && from[0] !== to[0] && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
      const began = performance.now();
      const step = (now: number) => {
        const q = Math.min(1, Math.max(0, now - began) / 300);
        const z = 1 - (1 - q) ** 3;
        draw([from[0] + (to[0] - from[0]) * z, from[1] + (to[1] - from[1]) * z]);
        frame = q < 1 ? requestAnimationFrame(step) : 0;
      };
      draw(from);
      frame = requestAnimationFrame(step);
    } else draw(to);
    const again = () => {
      if (!frame) draw((last.current = place()));
    };
    const seen = new ResizeObserver(again);
    seen.observe(e);
    const p = page();
    if (p) seen.observe(p);
    nav.addEventListener('scroll', again, { passive: true });
    return () => {
      cancelAnimationFrame(frame);
      seen.disconnect();
      nav.removeEventListener('scroll', again);
    };
  }, [at]);
  return (
    <div className="fold" ref={box}>
      <i className="fold-glass" aria-hidden="true" />
      <svg className="fold-line" aria-hidden="true">
        <defs>
          <linearGradient id="rim" x2="0" y2="1">
            <stop stopColor="#fff" stopOpacity=".95" /><stop offset=".2" stopColor="#fff" stopOpacity=".55" /><stop offset="1" stopColor="#fff" stopOpacity=".7" />
          </linearGradient>
        </defs>
        <path fill="none" stroke="url(#rim)" strokeWidth="1.5" />
      </svg>
      {children}
    </div>
  );
}
