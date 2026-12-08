// Lesson content is plain JSON under public/content, fetched on demand (and cached by the service worker),
// so lessons can be edited without rebuilding the app.
import type { ClassContent, ContentIndex, SectionId, UnitMeta } from './types';

const cache = new Map<string, Promise<unknown>>();

function getJson<T>(path: string): Promise<T> {
  let p = cache.get(path);
  if (!p) {
    p = fetch(`./content/${path}`).then((r) => {
      if (!r.ok) throw new Error(`${path}: ${r.status}`);
      return r.json();
    });
    p.catch(() => cache.delete(path)); // allow a retry after a failed load
    cache.set(path, p);
  }
  return p as Promise<T>;
}

export const loadIndex = () => getJson<ContentIndex>('index.json');

export async function unitsFor(section: SectionId, level: string): Promise<UnitMeta[]> {
  const idx = await loadIndex();
  return idx.units.filter((u) => u.section === section && u.level === level).sort((a, b) => a.unit - b.unit);
}

const pad = (n: number) => String(n).padStart(2, '0');

export const loadClass = (section: string, level: string, unit: number, cls: number) =>
  getJson<ClassContent>(`${section}/${level}/unit-${pad(unit)}/class-${pad(cls)}.json`);

export const classId = (section: string, level: string, unit: number, cls: number) => `${section}-${level}-u${pad(unit)}-c${pad(cls)}`;
