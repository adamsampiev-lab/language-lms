// «Библиотека» (the client's choice, 2027-01-02): a unit is a leather book. Cover = the chosen unit,
// Spine = a unit on the shelf. Drawn in SVG and CSS, so a new unit needs no picture.
import { useI18n } from '../i18n';
import { stripMarks } from '../script';

/** Leathers: light, middle, deep. Neighbours on the shelf never share one. */
const LEATHER = [['#6a9887', '#2f5a57', '#1d3f43'], ['#a0707c', '#694560', '#432f4a'], ['#7c93aa', '#47597c', '#2e3a59'], ['#bd9f72', '#876649', '#57413a'], ['#6fa0a4', '#356270', '#213f52'], ['#c08b74', '#86525a', '#553848']];
const ORDER = [0, 2, 1, 4, 3, 0, 5, 2, 4, 1, 0, 3, 2, 5, 4, 1];
const HEIGHT = [96, 90, 94, 88, 98, 92, 89, 95];
const leather = (n: number) => LEATHER[ORDER[(n - 1) % 16]] ?? LEATHER[0];
const vars = (n: number, h?: number) => {
  const [a, b, c] = leather(n);
  return { '--a': a, '--b': b, '--c': c, ...(h ? { '--h': `${h}%` } : {}) } as React.CSSProperties;
};

/** The lobed almond pressed into the cover (shamsa). */
const almond = (rx: number, ry: number, n = 18, d = 0.07) => {
  let s = '';
  for (let k = 0; k <= n * 8; k++) {
    const a = (k / (n * 8)) * 6.2832 - 1.5708;
    const q = Math.sin(a);
    const l = 1 + d * Math.abs(Math.sin((a * n) / 2));
    s += `${k ? 'L' : 'M'}${(Math.cos(a) * rx * l * (1 - Math.abs(q) ** 3 * 0.18)).toFixed(1)} ${(q * ry * l * (1 + 0.16 * Math.abs(q) ** 9)).toFixed(1)}`;
  }
  return s + 'Z';
};
const OUTER = almond(96, 122);
const INNER = almond(88, 113);
const Leaf = ({ x, y, r, s }: { x: number; y: number; r: number; s: number }) => <path transform={`translate(${x} ${y}) rotate(${r}) scale(${s})`} d="M0 0C5-4 5-12 0-18C-5-12-5-4 0 0Z" />;
const range = (n: number) => Array.from({ length: n }, (_, i) => i);

/** The title word by word, one under another; a short word («في», «عَنِ») stays with the next one. */
function lines(title: string) {
  const out: string[] = [];
  for (const w of title.split(/\s+/)) {
    const before = out[out.length - 1];
    if (before && stripMarks(before).length <= 3) out[out.length - 1] = `${before} ${w}`;
    else out.push(w);
  }
  return out;
}

export function Cover({ n, title }: { n: number; title: string }) {
  const [, b, c] = leather(n);
  const words = lines(title);
  // the longest word must fit across the almond, all of them one under another inside it
  const long = Math.max(...words.map((w) => stripMarks(w).length));
  const size = Math.min(17, 112 / long, 52 / (words.length * 1.4));
  return (
    <div className="cover" style={vars(n)}>
      <svg viewBox="0 0 300 420" aria-hidden="true">
        <defs>
          <linearGradient id="foil" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="300" y2="420">
            <stop stopColor="#f3e6c6" /><stop offset=".28" stopColor="#c9a878" /><stop offset=".5" stopColor="#efdcb4" /><stop offset=".74" stopColor="#b8946a" /><stop offset="1" stopColor="#e9d3a8" />
          </linearGradient>
          <linearGradient id="foil2" gradientUnits="userSpaceOnUse" x1="-96" y1="-122" x2="96" y2="122">
            <stop stopColor="#f3e6c6" /><stop offset=".35" stopColor="#c3a070" /><stop offset=".6" stopColor="#efdcb4" /><stop offset="1" stopColor="#b08c62" />
          </linearGradient>
          <radialGradient id="deep" cy=".3"><stop stopColor={b} /><stop offset="1" stopColor={c} /></radialGradient>
        </defs>
        <path className="ln" d="M14 14H286V406H14ZM20 20H280V400H20ZM34 34H266V386H34Z" />
        <g className="gd">
          {[[34, 34, 1, 1], [266, 34, -1, 1], [34, 386, 1, -1], [266, 386, -1, -1]].map(([x, y, p, q]) => (
            <g key={`${x}${y}`} transform={`translate(${x} ${y}) scale(${p} ${q})`}>
              <path d="M0 0H74C70 16 58 18 54 30C50 44 36 42 30 54C18 58 16 70 0 74Z" />
              <g className="cut"><Leaf x={14} y={14} r={135} s={1.5} /><Leaf x={18} y={10} r={100} s={1} /><Leaf x={10} y={18} r={170} s={1} /></g>
            </g>
          ))}
          {range(22).flatMap((k) => [27, 273].map((x) => <circle key={`${x}-${k}`} cx={x} cy={27 + k * 17.43} r="1.9" />))}
          {range(14).flatMap((k) => [27, 393].map((y) => <circle key={`${k}-${y}`} cx={44 + k * 16.3} cy={y} r="1.9" />))}
        </g>
        <g transform="translate(150 210)">
          <path className="med" d={OUTER} />
          <path className="mln" d={INNER} />
          {[0, 180].map((r) => (
            <g key={r} className="gd2" transform={`rotate(${r})`}>
              <path d="M0-176C9-166 12-156 0-146C-12-156-9-166 0-176Z" /><Leaf x={0} y={-146} r={90} s={0.7} /><Leaf x={0} y={-146} r={-90} s={0.7} />
            </g>
          ))}
        </g>
      </svg>
      <span className="cw" lang="ar" dir="rtl" style={{ fontSize: `${size.toFixed(1)}cqw` }}>
        {words.map((w, i) => <i key={i}>{w}</i>)}
      </span>
    </div>
  );
}

export function Spine({ n, title, label, done, now, soon, chosen, onClick }: { n: number; title: string; label: string; done: boolean; now: boolean; soon: boolean; chosen: boolean; onClick: () => void }) {
  const { lang } = useI18n();
  const bare = stripMarks(title);
  return (
    <li>
      <button type="button" className={`spine ${done ? 'on' : ''} ${now ? 'cu' : ''} ${soon ? 'soon' : ''}`} style={vars(n, HEIGHT[(n - 1) % 8])} aria-pressed={chosen} aria-label={label} onClick={onClick}>
        <u />
        <i className={bare.length > 15 ? 'two' : bare.length > 12 ? 'lgt' : ''} lang="ar" dir="rtl">{bare}</i>
        <b>{lang === 'ar' ? String(n).replace(/\d/g, (d) => '٠١٢٣٤٥٦٧٨٩'[Number(d)]) : n}</b>
      </button>
    </li>
  );
}
