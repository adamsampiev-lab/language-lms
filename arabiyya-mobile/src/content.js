// Loads the content index and unit files (cached in memory; the service worker caches them offline).
import { useEffect, useState } from 'react';
let indexP = null;
// Book page scans are not shown in the app (owner, 2026-12-17: nothing should look like it comes from a book),
// so units that only have scans count as "coming soon".
export const loadIndex = () => (indexP ?? (indexP = fetch('content/index.json')
    .then((r) => r.json())
    .then((ix) => ({ ...ix, units: ix.units.map((u) => ({ ...u, pages: undefined })) }))));
const units = new Map();
export function loadUnit(id) {
    const book = id.slice(0, id.indexOf('u'));
    if (!units.has(id))
        units.set(id, fetch(`content/${book}/${id}.json`).then((r) => r.json()));
    return units.get(id);
}
let wordsP = null;
export const loadWords = () => (wordsP ?? (wordsP = fetch('content/words.json').then((r) => r.json())));
export function useLoad(f, deps) {
    const [v, setV] = useState();
    useEffect(() => {
        let live = true;
        setV(undefined);
        f().then((x) => live && setV(x));
        return () => {
            live = false;
        };
        // eslint-disable-next-line react-hooks/exhaustive-deps
    }, deps);
    return v;
}
export const imgUrl = (unit, img) => `img/${unit.slice(0, unit.indexOf('u'))}/${unit}/${img}.webp?v=3`;
export const pageUrl = (part, page) => `pages/${part}/${String(page).padStart(3, '0')}.webp`;
