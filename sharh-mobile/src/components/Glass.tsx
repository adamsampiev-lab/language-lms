// The approved look «Тушь / Графит» (owner 2027-01-01): a fixed pattern behind everything and glass
// whose edge bends what is behind it where the browser can do that (Chromium; iPhones get blur and shine).
import { useEffect, type RefObject } from 'react';

/** One 16-point star medallion: four sizes, each drawn twice with a small turn. */
const star = (r: number) =>
  Array.from({ length: 16 }, (_, j) => {
    const g = (j * Math.PI) / 8;
    const q = j % 2 ? r * 0.765 : r;
    return `${j ? 'L' : 'M'}${(50 + q * Math.cos(g)).toFixed(2)} ${(50 + q * Math.sin(g)).toFixed(2)}`;
  }).join('') + 'Z';
const STARS = [46, 36, 26, 16].map(star);

export function Backdrop() {
  return (
    <div className="bgx" aria-hidden="true">
      <svg viewBox="0 0 100 100">
        {STARS.map((d) => [0, 22.5].map((a) => <path key={d.length + d + a} d={d} transform={`rotate(${a} 50 50)`} />))}
      </svg>
    </div>
  );
}

const CAN = typeof window !== 'undefined' && 'chrome' in window && !/iPhone|iPad/.test(navigator.userAgent);
const made = new Set<string>();

function map(w: number, h: number, r: number) {
  const b = Math.min(26, r, w / 2, h / 2);
  const c = document.createElement('canvas');
  c.width = w;
  c.height = h;
  const g = c.getContext('2d')!;
  const d = g.createImageData(w, h);
  for (let y = 0; y < h; y++)
    for (let x = 0; x < w; x++) {
      const cx = Math.max(r, Math.min(w - r, x + 0.5));
      const cy = Math.max(r, Math.min(h - r, y + 0.5));
      let nx = x + 0.5 - cx;
      let ny = y + 0.5 - cy;
      const l = Math.hypot(nx, ny);
      let e: number;
      if (l > 0) {
        e = r - l;
        nx /= l;
        ny /= l;
      } else {
        const q = [x, w - x, y, h - y];
        e = Math.min(...q);
        const i = q.indexOf(e);
        nx = [-1, 1, 0, 0][i];
        ny = [0, 0, -1, 1][i];
      }
      const k = e < b ? Math.pow(1 - Math.max(0, e) / b, 2.2) : 0;
      const o = (y * w + x) * 4;
      d.data[o] = 128 - nx * k * 127;
      d.data[o + 1] = 128 - ny * k * 127;
      d.data[o + 2] = 128;
      d.data[o + 3] = 255;
    }
  g.putImageData(d, 0, 0);
  return c.toDataURL();
}

/** Bends what scrolls behind the edge of a floating glass bar. */
export function useLens(ref: RefObject<HTMLElement | null>) {
  useEffect(() => {
    const e = ref.current;
    if (!CAN || !e || typeof ResizeObserver !== 'function') return;
    let wait = 0;
    const draw = () => {
      const w = Math.round(e.offsetWidth);
      const h = Math.round(e.offsetHeight);
      if (w < 20 || h < 20 || w * h > 260000) return;
      const r = Math.min(parseFloat(getComputedStyle(e).borderTopLeftRadius) || 20, w / 2, h / 2);
      const id = `lens-${w}-${h}-${Math.round(r)}`;
      if (!made.has(id)) {
        made.add(id);
        document.body.insertAdjacentHTML(
          'beforeend',
          `<svg width="0" height="0" style="position:absolute" aria-hidden="true"><filter id="${id}" x="0" y="0" width="${w}" height="${h}" filterUnits="userSpaceOnUse" color-interpolation-filters="sRGB"><feImage href="${map(w, h, r)}" x="0" y="0" width="${w}" height="${h}" result="m"/><feGaussianBlur in="SourceGraphic" stdDeviation="2.2" result="s"/><feDisplacementMap in="s" in2="m" scale="58" xChannelSelector="R" yChannelSelector="G"/></filter></svg>`,
        );
      }
      e.style.backdropFilter = `url(#${id}) saturate(1.5)`;
    };
    const seen = new ResizeObserver(() => {
      clearTimeout(wait);
      wait = window.setTimeout(draw, 120);
    });
    seen.observe(e);
    return () => (clearTimeout(wait), seen.disconnect());
  }, [ref]);
}
