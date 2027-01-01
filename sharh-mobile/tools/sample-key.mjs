// The same key as audioKey() in src/audio.ts.
export function audioKey(ar, who) {
  const norm = (x) => x.replace(/[^\u0621-\u065f\u0670 0-9]/g, '').replace(/\s+/g, ' ').trim();
  const s = norm(ar) + (who ? '|' + norm(who) : '');
  let h = 2166136261;
  for (const c of s) h = Math.imul(h ^ c.codePointAt(0), 16777619);
  return (h >>> 0).toString(36);
}
