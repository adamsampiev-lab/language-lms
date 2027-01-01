// Minimal hash router: #/course, #/unit/b1u01, #/lesson/b1u01/3?s=2 ...
import { useSyncExternalStore } from 'react';

const read = () => location.hash.replace(/^#/, '') || '/';
const sub = (l: () => void) => {
  window.addEventListener('hashchange', l);
  return () => window.removeEventListener('hashchange', l);
};
export const useRoute = () => {
  const full = useSyncExternalStore(sub, read);
  const [path, query = ''] = full.split('?');
  return { parts: path.split('/').filter(Boolean), query: new URLSearchParams(query) };
};
// In-app history, so the top-bar Back button can step back or, on a fresh page, go up a level.
const stack: string[] = [read()];
window.addEventListener('hashchange', () => {
  const h = read();
  if (stack.length > 1 && stack[stack.length - 2] === h) stack.pop();
  else if (stack[stack.length - 1] !== h) stack.push(h);
});
const parentOf = (path: string) => {
  const p = path.split('?')[0].split('/').filter(Boolean);
  if (p[0] === 'lesson' && p[1]) return '/unit/' + p[1];
  if (p[0] === 'unit') return '/course';
  if (p.length > 1) return '/' + p[0];
  return '/';
};
export const goBack = () => {
  if (stack.length > 1) history.back();
  else {
    stack.pop(); // the replaced entry leaves the history
    go(parentOf(read()), true);
  }
};
export const go = (path: string, replace = false) => {
  if (replace) location.replace('#' + path);
  else location.hash = path;
};
