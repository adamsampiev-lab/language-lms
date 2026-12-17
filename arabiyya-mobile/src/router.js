// Minimal hash router: #/course, #/unit/b1u01, #/lesson/b1u01/3?s=2 ...
import { useSyncExternalStore } from 'react';
const read = () => location.hash.replace(/^#/, '') || '/';
const sub = (l) => {
    window.addEventListener('hashchange', l);
    return () => window.removeEventListener('hashchange', l);
};
export const useRoute = () => {
    const full = useSyncExternalStore(sub, read);
    const [path, query = ''] = full.split('?');
    return { parts: path.split('/').filter(Boolean), query: new URLSearchParams(query) };
};
export const go = (path, replace = false) => {
    if (replace)
        location.replace('#' + path);
    else
        location.hash = path;
};
