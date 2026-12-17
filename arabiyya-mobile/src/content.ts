// Loads the content index and unit files (cached in memory; the service worker caches them offline).
import { useEffect, useState } from 'react';
import type { ContentIndex, UnitContent } from './types';

let indexP: Promise<ContentIndex> | null = null;
// Book page scans are not shown in the app (owner, 2026-12-17: nothing should look like it comes from a book),
// so units that only have scans count as "coming soon".
export const loadIndex = (): Promise<ContentIndex> =>
  (indexP ??= fetch('content/index.json')
    .then((r) => r.json() as Promise<ContentIndex>)
    .then((ix) => ({ ...ix, units: ix.units.map((u) => ({ ...u, pages: undefined })) })));

const units = new Map<string, Promise<UnitContent>>();
export function loadUnit(id: string): Promise<UnitContent> {
  const book = id.slice(0, id.indexOf('u'));
  if (!units.has(id)) units.set(id, fetch(`content/${book}/${id}.json`).then((r) => r.json() as Promise<UnitContent>));
  return units.get(id)!;
}

export interface WordEntry {
  ar: string;
  tr?: { en?: string; ru?: string };
  img?: string;
  unit: string;
}
let wordsP: Promise<WordEntry[]> | null = null;
export const loadWords = (): Promise<WordEntry[]> => (wordsP ??= fetch('content/words.json').then((r) => r.json()));

export function useLoad<T>(f: () => Promise<T>, deps: unknown[]): T | undefined {
  const [v, setV] = useState<T>();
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

export const imgUrl = (unit: string, img: string) => `img/${unit.slice(0, unit.indexOf('u'))}/${unit}/${img}.webp?v=3`;
export const pageUrl = (part: string, page: number) => `pages/${part}/${String(page).padStart(3, '0')}.webp`;
