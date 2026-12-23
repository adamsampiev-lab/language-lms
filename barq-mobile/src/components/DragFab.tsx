// The whiteboard button: half see-through, and it can be dragged anywhere on the screen so it does
// not cover the lesson. A short tap opens the board; the place is remembered on this device.
import { useEffect, useRef, useState, type ReactNode } from 'react';

const KEY = 'barq.fab';
type Pos = { x: number; y: number } | null; // share of the screen (0..1), top-left corner
const load = (): Pos => {
  try {
    return JSON.parse(localStorage.getItem(KEY) || 'null');
  } catch {
    return null;
  }
};
const SIZE = 54;
const clamp = (v: number, max: number) => Math.min(Math.max(8, v), max - SIZE - 8);

export function DragFab({ onTap, label, children }: { onTap: () => void; label: string; children: ReactNode }) {
  const [pos, setPos] = useState<Pos>(load);
  const [, redraw] = useState(0);
  const drag = useRef<{ dx: number; dy: number; sx: number; sy: number; moved: boolean } | null>(null);
  const [dragging, setDragging] = useState(false);
  useEffect(() => {
    const r = () => redraw((n) => n + 1);
    window.addEventListener('resize', r);
    return () => window.removeEventListener('resize', r);
  }, []);
  const style = pos ? { left: clamp(pos.x * innerWidth, innerWidth), top: clamp(pos.y * innerHeight, innerHeight), right: 'auto', bottom: 'auto', insetInlineEnd: 'auto' } : undefined;

  const down = (e: React.PointerEvent<HTMLButtonElement>) => {
    const r = e.currentTarget.getBoundingClientRect();
    drag.current = { dx: e.clientX - r.left, dy: e.clientY - r.top, sx: e.clientX, sy: e.clientY, moved: false };
    e.currentTarget.setPointerCapture(e.pointerId);
  };
  const move = (e: React.PointerEvent) => {
    const d = drag.current;
    if (!d) return;
    if (!d.moved && Math.hypot(e.clientX - d.sx, e.clientY - d.sy) < 6) return;
    d.moved = true;
    setDragging(true);
    setPos({ x: clamp(e.clientX - d.dx, innerWidth) / innerWidth, y: clamp(e.clientY - d.dy, innerHeight) / innerHeight });
  };
  const up = () => {
    const d = drag.current;
    drag.current = null;
    setDragging(false);
    if (!d) return;
    if (d.moved) localStorage.setItem(KEY, JSON.stringify(pos));
    else onTap();
  };
  return (
    <button
      className={`board-fab ${dragging ? 'dragging' : ''}`}
      style={style}
      onPointerDown={down}
      onPointerMove={move}
      onPointerUp={up}
      onPointerCancel={() => ((drag.current = null), setDragging(false))}
      onKeyDown={(e) => (e.key === 'Enter' || e.key === ' ') && (e.preventDefault(), onTap())}
      aria-label={label}
      title={label}
    >
      {children}
    </button>
  );
}
