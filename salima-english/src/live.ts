// Live-class sync for the DEMO: a BroadcastChannel carries the teacher's position to student tabs that
// are open on the same device. The real version replaces this with the backend's realtime feature.
export type LiveMsg =
  | { code: string; type: 'state'; path: string; i: number }
  | { code: string; type: 'hello' };

export function openLive(onMsg: (m: LiveMsg) => void) {
  const ch = typeof BroadcastChannel !== 'undefined' ? new BroadcastChannel('salima-live') : null;
  if (ch) ch.onmessage = (e) => onMsg(e.data as LiveMsg);
  return {
    send: (m: LiveMsg) => ch?.postMessage(m),
    close: () => ch?.close(),
  };
}
