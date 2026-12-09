// Live-class sync for the DEMO: a BroadcastChannel carries the teacher's position (and their vowel-mark and
// transliteration settings) to student tabs open on the same device. The real version replaces this with the
// backend's realtime feature.
export type LiveMsg =
  | { code: string; type: 'state'; path: string; i: number; marks: boolean; translit: boolean }
  | { code: string; type: 'hello' };

export function openLive(onMsg: (m: LiveMsg) => void) {
  const ch = typeof BroadcastChannel !== 'undefined' ? new BroadcastChannel('arabic-live') : null;
  if (ch) ch.onmessage = (e) => onMsg(e.data as LiveMsg);
  return {
    send: (m: LiveMsg) => ch?.postMessage(m),
    close: () => ch?.close(),
  };
}
