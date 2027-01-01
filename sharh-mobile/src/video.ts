// Lesson videos (owner 2026-12-23): link providers, demo file store, "watched" tracking, cached lists.
import { useEffect, useSyncExternalStore } from 'react';
import { backend, type LessonVideo } from './backend';
import { onOwnerChange, scoped } from './store';

export type Provider = 'youtube' | 'rutube' | 'vk' | 'drive' | 'vimeo' | 'file' | 'other';
export interface Parsed {
  provider: Provider;
  embed: string; // iframe src ('' = plain <video>, or open in a new tab for 'other')
  thumb: string; // automatic preview picture ('' = none)
}

/** What a pasted link is and how to show it. */
export function parseLink(raw: string): Parsed {
  const u = raw.trim();
  let m: RegExpMatchArray | null;
  if ((m = u.match(/(?:youtube\.com\/(?:watch\?(?:.*&)?v=|embed\/|shorts\/|live\/)|youtu\.be\/)([\w-]{11})/)))
    return {
      provider: 'youtube',
      embed: `https://www.youtube.com/embed/${m[1]}?enablejsapi=1&rel=0&playsinline=1&origin=${encodeURIComponent(location.origin)}`,
      thumb: `https://i.ytimg.com/vi/${m[1]}/hqdefault.jpg`,
    };
  if ((m = u.match(/rutube\.ru\/(?:video|play\/embed|shorts)\/([\da-f]{20,40})/i)))
    return { provider: 'rutube', embed: `https://rutube.ru/play/embed/${m[1]}`, thumb: `https://rutube.ru/api/video/${m[1]}/thumbnail/?redirect=1` };
  if ((m = u.match(/(?:vk\.com|vk\.ru|vkvideo\.ru)\/(?:.*[?&]z=)?video(-?\d+)_(\d+)/)))
    return { provider: 'vk', embed: `https://vk.com/video_ext.php?oid=${m[1]}&id=${m[2]}&hd=2`, thumb: '' };
  if ((m = u.match(/drive\.google\.com\/(?:file\/d\/|open\?id=|uc\?(?:.*&)?id=)([\w-]{20,})/)))
    return { provider: 'drive', embed: `https://drive.google.com/file/d/${m[1]}/preview`, thumb: `https://drive.google.com/thumbnail?id=${m[1]}&sz=w640` };
  if ((m = u.match(/vimeo\.com\/(?:video\/)?(\d{5,})/))) return { provider: 'vimeo', embed: `https://player.vimeo.com/video/${m[1]}`, thumb: `https://vumbnail.com/${m[1]}.jpg` };
  if (/^idb:|\.(mp4|webm|mov|m4v|ogv)(\?|#|$)/i.test(u) || /firebasestorage\.googleapis\.com|\.firebasestorage\.app/.test(u)) return { provider: 'file', embed: '', thumb: '' };
  return { provider: 'other', embed: '', thumb: '' };
}
export const PROVIDER_NAME: Record<Provider, string> = { youtube: 'YouTube', rutube: 'Rutube', vk: 'VK Видео', drive: 'Google Drive', vimeo: 'Vimeo', file: 'Видеофайл', other: 'Ссылка' };

// ---- demo: files kept in this browser ----
const DBN = 'sharh-videos';
function idb(): Promise<IDBDatabase> {
  return new Promise((ok, no) => {
    const r = indexedDB.open(DBN, 1);
    r.onupgradeneeded = () => r.result.createObjectStore('f');
    r.onsuccess = () => ok(r.result);
    r.onerror = () => no(r.error);
  });
}
export async function idbPut(k: string, v: Blob) {
  const d = await idb();
  await new Promise((ok, no) => {
    const t = d.transaction('f', 'readwrite');
    t.objectStore('f').put(v, k);
    t.oncomplete = ok;
    t.onerror = () => no(t.error);
  });
}
export async function idbDel(k: string) {
  const d = await idb();
  d.transaction('f', 'readwrite').objectStore('f').delete(k);
}
const blobUrls = new Map<string, string>();
/** A playable URL (demo files come from IndexedDB). */
export async function playUrl(url: string): Promise<string> {
  if (!url.startsWith('idb:')) return url;
  if (blobUrls.has(url)) return blobUrls.get(url)!;
  const d = await idb();
  const b = await new Promise<Blob | undefined>((ok) => {
    const r = d.transaction('f').objectStore('f').get(url.slice(4));
    r.onsuccess = () => ok(r.result as Blob | undefined);
    r.onerror = () => ok(undefined);
  });
  const o = b ? URL.createObjectURL(b) : '';
  blobUrls.set(url, o);
  return o;
}

// ---- how much of each video I watched (this device), for the homework tick ----
const WKEY = 'sharh.vwatch';
const readWatched = (): Record<string, number> => {
  try {
    return JSON.parse(localStorage.getItem(scoped(WKEY)) || '{}');
  } catch {
    return {};
  }
};
let watched = readWatched();
const wsubs = new Set<() => void>();
onOwnerChange(() => {
  watched = readWatched();
  wsubs.forEach((f) => f());
});
export function setWatched(id: string, pct: number) {
  const p = Math.min(100, Math.round(pct));
  if (p <= (watched[id] ?? 0)) return;
  watched = { ...watched, [id]: p };
  localStorage.setItem(scoped(WKEY), JSON.stringify(watched));
  wsubs.forEach((f) => f());
}
export const useWatched = () =>
  useSyncExternalStore(
    (f) => (wsubs.add(f), () => wsubs.delete(f)),
    () => watched,
  );
export const WATCHED_OK = 90;

// ---- lesson videos, cached per lesson ----
const cache = new Map<string, LessonVideo[]>();
const lsubs = new Set<() => void>();
let ver = 0;
const lk = (u: string, n: number) => `${u}/${n}`;
export function refreshVideos(unit?: string, n?: number) {
  if (unit) cache.delete(lk(unit, n ?? 0));
  else cache.clear();
  ver++;
  lsubs.forEach((f) => f());
}
export function useLessonVideos(unit: string, n: number): LessonVideo[] | null {
  const k = lk(unit, n);
  useSyncExternalStore(
    (f) => (lsubs.add(f), () => lsubs.delete(f)),
    () => ver,
  );
  useEffect(() => {
    if (cache.has(k)) return;
    backend()
      .then((b) => b.lessonVideos(unit, n))
      .then(
        (l) => (cache.set(k, l), ver++, lsubs.forEach((f) => f())),
        () => (cache.set(k, []), ver++, lsubs.forEach((f) => f())),
      );
  }, [k]); // eslint-disable-line react-hooks/exhaustive-deps
  return cache.get(k) ?? null;
}

/** Shrink a picture (file or canvas) to a small JPEG data URL for the thumbnail. */
export function shrinkCanvas(src: CanvasImageSource, w: number, h: number, max = 480): string {
  const k = Math.min(1, max / w);
  const c = document.createElement('canvas');
  c.width = Math.round(w * k);
  c.height = Math.round(h * k);
  c.getContext('2d')!.drawImage(src, 0, 0, c.width, c.height);
  return c.toDataURL('image/jpeg', 0.72);
}
export function imageToThumb(file: File): Promise<string> {
  return new Promise((ok, no) => {
    const img = new Image();
    img.onload = () => (ok(shrinkCanvas(img, img.naturalWidth, img.naturalHeight)), URL.revokeObjectURL(img.src));
    img.onerror = no;
    img.src = URL.createObjectURL(file);
  });
}

// ---- one video by id (a «Видео» block placed in a lesson) ----
const one = new Map<string, LessonVideo | null>();
onOwnerChange(() => one.clear());
export function forgetVideo(id: string) {
  one.delete(id);
  ver++;
  lsubs.forEach((f) => f());
}
/** undefined = loading, null = gone or not for me */
export function useVideo(id: string): LessonVideo | null | undefined {
  useSyncExternalStore(
    (f) => (lsubs.add(f), () => lsubs.delete(f)),
    () => ver,
  );
  useEffect(() => {
    if (!id || one.has(id)) return;
    backend()
      .then((b) => b.getVideo(id))
      .then(
        (v) => (one.set(id, v), ver++, lsubs.forEach((f) => f())),
        () => (one.set(id, null), ver++, lsubs.forEach((f) => f())),
      );
  }, [id]);
  return id ? one.get(id) : null;
}
