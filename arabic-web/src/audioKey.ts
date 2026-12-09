// Maps a spoken text to its audio file name. MUST stay identical to tools/make-audio.mjs.
export function normalizeText(text: string): string {
  return text.replace(/\s+/g, ' ').trim();
}

function fnv(str: string, seed: number): string {
  let h = seed >>> 0;
  for (let i = 0; i < str.length; i++) {
    h ^= str.charCodeAt(i);
    h = Math.imul(h, 16777619) >>> 0;
  }
  return h.toString(16).padStart(8, '0');
}

export function audioKey(text: string): string {
  const s = normalizeText(text);
  return fnv(s, 2166136261) + fnv(s, 0x9747b28c);
}
