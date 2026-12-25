// Small shared pieces: Arabic text, play button, pictures, top bar.
import { useEffect, useState, type ReactNode } from 'react';
import { useSettings } from '../store';
import { fullVowels, stripMarks } from '../script';
import { useI18n } from '../i18n';
import { play, sourceFor, type AudioSource } from '../audio';
import { imgUrl, picUnit } from '../content';
import { useSyncedEvent } from '../livesync';

/** Arabic text: honours the vowel-marks switch and the Arabic size setting. */
export function Ar({ children, big, className = '' }: { children: string; big?: boolean; className?: string }) {
  const { harakat, arSize } = useSettings();
  return (
    <span
      className={`ar ${big ? 'ar-big' : ''} ${className}`}
      dir="rtl"
      lang="ar"
      style={{ fontSize: `${(big ? 1.6 : 1.25) * arSize}rem` }}
    >
      {harakat ? fullVowels(children) : stripMarks(children)}
    </span>
  );
}

/** Isolates Arabic runs inside Russian/English text so quotes and commas stay in place. */
const AR_RUN = /([\u0600-\u06FF][\u0600-\u06FF\s/….]*[\u0600-\u06FF؟]|[\u0600-\u06FF])/g;
const BARE_MARK = /^ـ[\u064B-\u0652]$/;
export function Mixed({ text }: { text: string }) {
  const { lang } = useI18n();
  if (lang === 'ar') return <>{fullVowels(text)}</>;
  return (
    <>
      {text.split(AR_RUN).map((part, i) =>
        i % 2 ? (
          <bdi key={i} dir="rtl" lang="ar" className={`ar-in ${BARE_MARK.test(part) ? 'ar-mark' : ''}`}>
            {fullVowels(part)}
          </bdi>
        ) : (
          part
        ),
      )}
    </>
  );
}

/** Round play button. Shows "audio soon" when there is no recording and no device voice. */
export function Play({ text, small, label, quiet }: { text: string; small?: boolean; label?: boolean; quiet?: boolean }) {
  const { t } = useI18n();
  const [src, setSrc] = useState<AudioSource | null>(null);
  const [busy, setBusy] = useState(false);
  useEffect(() => {
    sourceFor(text).then(setSrc);
  }, [text]);
  // in a live lesson the other side hears it too
  const fire = useSyncedEvent<number>(`play:${text}`, async () => {
    setBusy(true);
    await play(text);
    setBusy(false);
  });
  if (src === 'none' && quiet) return <span />; // no recording: nothing instead of a crossed-out speaker
  if (src === 'none')
    return (
      <span className={`play off ${small ? 'small' : ''}`} title={t('audioSoon')}>
        <Icon name="mute" />
        {label && <span className="play-label">{t('audioSoon')}</span>}
      </span>
    );
  return (
    <button
      className={`play ${small ? 'small' : ''} ${busy ? 'busy' : ''}`}
      aria-label={t('listen')}
      onClick={(e) => {
        e.stopPropagation();
        fire(1);
      }}
    >
      <Icon name="play" />
      {label && <span className="play-label">{t('listen')}</span>}
      {src === 'synth' && !small && <span className="synth">{t('synth')}</span>}
    </button>
  );
}

// Demo builds (VITE_IMG_PACK=b1u02,b1u03,...) load a unit's pictures as one JSON file of data URIs,
// to stay under the file limit of the hosting used for previews. Normal builds use one file per picture.
const PACKED = new Set((import.meta.env.VITE_IMG_PACK || '').split(',').filter(Boolean));
const packs: Record<string, Promise<Record<string, string>>> = {};
function usePack(unit: string) {
  const [map, setMap] = useState<Record<string, string> | null>(null);
  useEffect(() => {
    if (!PACKED.has(unit)) return;
    packs[unit] ??= fetch(`img/${unit.slice(0, unit.indexOf('u'))}/${unit}.pack.json`).then((r) => r.json());
    let live = true;
    packs[unit].then((m) => live && setMap(m));
    return () => {
      live = false;
    };
  }, [unit]);
  return map;
}

// Pictures uploaded in the Tutor area: "cimg:<id>" (loaded from the database once) or a data URL.
const cimgs = new Map<string, Promise<string | null>>();
export const cimgSrc = (img: string) => {
  if (!cimgs.has(img))
    cimgs.set(
      img,
      import('../backend').then(async (m) => (await m.backend()).getImage(img.slice(5))).catch(() => null),
    );
  return cimgs.get(img)!;
};
function CPic({ img, className }: { img: string; className: string }) {
  const [src, setSrc] = useState<string | null>(img.startsWith('data:') ? img : null);
  useEffect(() => {
    if (img.startsWith('cimg:')) cimgSrc(img).then(setSrc);
  }, [img]);
  return src ? <img className={`pic ${className}`} src={src} alt="" draggable={false} /> : <span className={`pic pic-wait ${className}`} />;
}

export function Pic({ unit, img, className = '' }: { unit: string; img?: string; className?: string }) {
  if (img && (img.startsWith('cimg:') || img.startsWith('data:'))) return <CPic img={img} className={className} />;
  return <BookPic unit={unit} img={img} className={className} />;
}
function BookPic({ unit, img, className = '' }: { unit: string; img?: string; className?: string }) {
  const owner = picUnit(unit, img ?? '');
  const pack = usePack(owner);
  if (!img) return null;
  if (PACKED.has(owner)) {
    return pack?.[img] ? <img className={`pic ${className}`} src={pack[img]} alt="" draggable={false} /> : <span className={`pic pic-wait ${className}`} />;
  }
  return <img className={`pic ${className}`} src={imgUrl(unit, img)} alt="" loading="lazy" draggable={false} />;
}

export function Icon({ name }: { name: string }) {
  const paths: Record<string, string> = {
    openbook: 'M21 5c-1.1-.35-2.3-.5-3.5-.5-1.95 0-4.05.4-5.5 1.5-1.45-1.1-3.55-1.5-5.5-1.5S2.45 4.9 1 6v14.65c0 .25.25.5.5.5.1 0 .15-.05.25-.05C3.1 20.45 5.05 20 6.5 20c1.95 0 4.05.4 5.5 1.5 1.35-.85 3.8-1.5 5.5-1.5 1.65 0 3.35.3 4.75 1.05.1.05.15.05.25.05.25 0 .5-.25.5-.5V6c-.6-.45-1.25-.75-2-1zm0 13.5c-1.1-.35-2.3-.5-3.5-.5-1.7 0-4.15.65-5.5 1.5V8c1.35-.85 3.8-1.5 5.5-1.5 1.2 0 2.4.15 3.5.5v11.5z',
    tune: 'M3 17v2h6v-2H3zM3 5v2h10V5H3zm10 16v-2h8v-2h-8v-2h-2v6h2zM7 9v2H3v2h4v2h2V9H7zm14 4v-2H11v2h10zm-6-4h2V7h4V5h-4V3h-2v6z',
    account: 'M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zM7.07 18.28c.43-.9 3.05-1.78 4.93-1.78s4.51.88 4.93 1.78A7.9 7.9 0 0 1 12 20c-1.86 0-3.57-.64-4.93-1.72zm11.29-1.45c-1.43-1.74-4.9-2.33-6.36-2.33s-4.93.59-6.36 2.33A7.95 7.95 0 0 1 4 12c0-4.41 3.59-8 8-8s8 3.59 8 8c0 1.82-.62 3.49-1.64 4.83zM12 6c-1.94 0-3.5 1.56-3.5 3.5S10.06 13 12 13s3.5-1.56 3.5-3.5S13.94 6 12 6zm0 5c-.83 0-1.5-.67-1.5-1.5S11.17 8 12 8s1.5.67 1.5 1.5S12.83 11 12 11z',
    search: 'M15.5 14h-.79l-.28-.27A6.47 6.47 0 0 0 16 9.5 6.5 6.5 0 1 0 9.5 16c1.61 0 3.09-.59 4.23-1.57l.27.28v.79l5 4.99L20.49 19l-4.99-5zm-6 0C7.01 14 5 11.99 5 9.5S7.01 5 9.5 5 14 7.01 14 9.5 11.99 14 9.5 14z',
    arrow: 'M12 4l-1.41 1.41L16.17 11H4v2h12.17l-5.58 5.59L12 20l8-8z',
    radio: 'M12 7a5 5 0 1 0 0 10 5 5 0 0 0 0-10zm0-5C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm0 18c-4.42 0-8-3.58-8-8s3.58-8 8-8 8 3.58 8 8-3.58 8-8 8z',
    circle: 'M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm0 18c-4.42 0-8-3.58-8-8s3.58-8 8-8 8 3.58 8 8-3.58 8-8 8z',
    checkcircle: 'M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-2 15-5-5 1.41-1.41L10 14.17l7.59-7.59L19 8l-9 9z',
    play: 'M8 5v14l11-7z',
    sound: 'M3 9v6h4l5 5V4L7 9H3zm13.5 3A4.5 4.5 0 0 0 14 8v8a4.5 4.5 0 0 0 2.5-4zM14 3.2v2.1a7 7 0 0 1 0 13.4v2.1a9 9 0 0 0 0-17.6z',
    mute: 'M3 9v6h4l5 5V4L7 9H3zm13.6 3 2.7-2.7-1.4-1.4-2.7 2.7-2.7-2.7-1.4 1.4 2.7 2.7-2.7 2.7 1.4 1.4 2.7-2.7 2.7 2.7 1.4-1.4z',
    home: 'M10 20v-6h4v6h5v-8h3L12 3 2 12h3v8z',
    book: 'M18 2H6c-1.1 0-2 .9-2 2v16c0 1.1.9 2 2 2h12c1.1 0 2-.9 2-2V4c0-1.1-.9-2-2-2zM6 4h5v8l-2.5-1.5L6 12V4z',
    cards: 'M4 6H2v14c0 1.1.9 2 2 2h14v-2H4V6zm16-4H8c-1.1 0-2 .9-2 2v12c0 1.1.9 2 2 2h12c1.1 0 2-.9 2-2V4c0-1.1-.9-2-2-2z',
    gear: 'M19.4 13a7.5 7.5 0 0 0 0-2l2.1-1.6-2-3.4-2.5 1a7 7 0 0 0-1.7-1L15 3.3h-4l-.4 2.7a7 7 0 0 0-1.7 1l-2.5-1-2 3.4L6.6 11a7.5 7.5 0 0 0 0 2l-2.1 1.6 2 3.4 2.5-1a7 7 0 0 0 1.7 1l.4 2.7h4l.4-2.7a7 7 0 0 0 1.7-1l2.5 1 2-3.4zM13 15.5a3.5 3.5 0 1 1 0-7 3.5 3.5 0 0 1 0 7z',
    close: 'M19 6.4 17.6 5 12 10.6 6.4 5 5 6.4 10.6 12 5 17.6 6.4 19 12 13.4 17.6 19 19 17.6 13.4 12z',
    image: 'M21 19V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2zM8.5 13.5l2.5 3 3.5-4.5 4.5 6H5l3.5-4.5z',
    plus: 'M19 13h-6v6h-2v-6H5v-2h6V5h2v6h6v2z',
    back: 'M20 11H7.8l5.6-5.6L12 4l-8 8 8 8 1.4-1.4L7.8 13H20z',
    page: 'M14 2H6c-1.1 0-2 .9-2 2v16c0 1.1.9 2 2 2h12c1.1 0 2-.9 2-2V8l-6-6zm2 16H8v-2h8v2zm0-4H8v-2h8v2zm-3-5V3.5L18.5 9H13z',
    check: 'M9 16.2 4.8 12l-1.4 1.4L9 19 21 7l-1.4-1.4z',
    eyeoff: 'M2.1 3.5 3.5 2.1l18.4 18.4-1.4 1.4-3.3-3.3A11.6 11.6 0 0 1 12 19.5c-5 0-9.3-3.1-11-7.5a12.4 12.4 0 0 1 3.6-4.9L2.1 3.5zM12 4.5c5 0 9.3 3.1 11 7.5a12.3 12.3 0 0 1-3.2 4.6l-3.3-3.3A5 5 0 0 0 10.7 7.6L8.4 5.3A11.7 11.7 0 0 1 12 4.5zM7.3 9.5A5 5 0 0 0 14.5 16.7l-1.6-1.6A3 3 0 0 1 8.9 11.1L7.3 9.5z',
    eye: 'M12 4.5C7 4.5 2.7 7.6 1 12c1.7 4.4 6 7.5 11 7.5s9.3-3.1 11-7.5c-1.7-4.4-6-7.5-11-7.5zM12 17a5 5 0 1 1 0-10 5 5 0 0 1 0 10zm0-8a3 3 0 1 0 0 6 3 3 0 0 0 0-6z',
    mic: 'M12 14a3 3 0 0 0 3-3V5a3 3 0 0 0-6 0v6a3 3 0 0 0 3 3zm5.3-3c0 3-2.5 5.1-5.3 5.1S6.7 14 6.7 11H5c0 3.4 2.7 6.2 6 6.7V21h2v-3.3c3.3-.5 6-3.3 6-6.7h-1.7z',
    pen: 'M3 17.2V21h3.8l11-11-3.8-3.8-11 11zM20.7 7a1 1 0 0 0 0-1.4l-2.3-2.3a1 1 0 0 0-1.4 0l-1.8 1.8 3.8 3.8L20.7 7z',
    ear: 'M17 20c-.3 0-.6-.1-.8-.2-.7-.4-1.2-.9-1.7-2.4-.5-1.5-1.4-2.2-2.3-2.9-.8-.6-1.6-1.2-2.3-2.4-.5-1-.9-2-.9-3.1 0-3.4 2.6-6 6-6s6 2.6 6 6h-2c0-2.3-1.7-4-4-4s-4 1.7-4 4c0 .8.3 1.6.6 2.2.5 1 1.1 1.4 1.8 2 1 .7 2.2 1.6 2.9 3.6.4 1.2.7 1.5 1 1.6.1.1.2.1.3.1 1.1 0 2-.9 2-2h2c0 2.2-1.8 4-4 4z',
    chat: 'M20 2H4c-1.1 0-2 .9-2 2v18l4-4h14c1.1 0 2-.9 2-2V4c0-1.1-.9-2-2-2z',
    abc: 'M3 5v14h2v-5h4v5h2V5H3zm2 7V7h4v5H5zm8-7v14h6a3 3 0 0 0 1.8-5.4A3 3 0 0 0 19 5h-6zm2 2h4a1 1 0 0 1 0 2h-4V7zm0 4h4a1 1 0 0 1 0 2h-4v-2z',
    grammar: 'M4 4h16v2H4zm0 4h10v2H4zm0 4h16v2H4zm0 4h10v2H4z',
    forms: 'M3 5h6v6H3zm2 2v2h2V7zm6-2h10v2H11zm0 4h7v2h-7zM3 13h6v6H3zm2 2v2h2v-2zm6-2h10v2H11zm0 4h7v2h-7z',
    video: 'M17 10.5V7a1 1 0 0 0-1-1H4a1 1 0 0 0-1 1v10a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1v-3.5l4 4v-11l-4 4z',
    link: 'M3.9 12a3.1 3.1 0 0 1 3.1-3.1h4V7H7a5 5 0 0 0 0 10h4v-1.9H7A3.1 3.1 0 0 1 3.9 12zM8 13h8v-2H8v2zm9-6h-4v1.9h4a3.1 3.1 0 0 1 0 6.2h-4V17h4a5 5 0 0 0 0-10z',
    send: 'M2 21l21-9L2 3v7l15 2-15 2z',
    copy: 'M16 1H4a2 2 0 0 0-2 2v14h2V3h12V1zm3 4H8a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h11a2 2 0 0 0 2-2V7a2 2 0 0 0-2-2zm0 16H8V7h11v14z',
    clock: 'M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zm0 18a8 8 0 1 1 0-16 8 8 0 0 1 0 16zm.5-13H11v6l5.2 3.2.8-1.3-4.5-2.7V7z',
    mail: 'M20 4H4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V6a2 2 0 0 0-2-2zm0 4-8 5-8-5V6l8 5 8-5v2z',
    calendar: 'M19 4h-1V2h-2v2H8V2H6v2H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6a2 2 0 0 0-2-2zm0 16H5V10h14v10zm0-12H5V6h14v2z',
    person: 'M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8zm0 2c-2.7 0-8 1.3-8 4v2h16v-2c0-2.7-5.3-4-8-4z',
    undo: 'M12.5 8c-2.65 0-5.05 1-6.9 2.6L2 7v9h9l-3.62-3.62A7.96 7.96 0 0 1 12.5 10c3.54 0 6.55 2.31 7.6 5.5l2.37-.78C21.08 10.53 17.15 8 12.5 8z',
    folder: 'M10 4H4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-8l-2-2z',
    share: 'M18 16.1c-.8 0-1.4.3-2 .8l-7.1-4.2c.1-.2.1-.5.1-.7s0-.5-.1-.7L16 7.2c.5.5 1.2.8 2 .8a3 3 0 1 0-3-3c0 .2 0 .5.1.7L8 9.8C7.5 9.3 6.8 9 6 9a3 3 0 1 0 0 6c.8 0 1.5-.3 2-.8l7.1 4.2c-.1.2-.1.4-.1.6a2.9 2.9 0 1 0 3-2.9z',
    save: 'M17 3H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V7l-4-4zm-5 16a3 3 0 1 1 0-6 3 3 0 0 1 0 6zm3-10H5V5h10v4z',
    eraser: 'M16.2 3.6 21 8.4a2 2 0 0 1 0 2.8L12.4 20H20v2H8l-4.2-4.2a2 2 0 0 1 0-2.8l9.6-9.6a2 2 0 0 1 2.8 0zM5.2 16.4 8.8 20h.8l4.6-4.6-4.4-4.4-4.6 4.6v.8z',
    trash: 'M6 19a2 2 0 0 0 2 2h8a2 2 0 0 0 2-2V7H6v12zM19 4h-3.5l-1-1h-5l-1 1H5v2h14V4z',
    grid: 'M3 3h18v18H3V3zm2 2v4h4V5H5zm6 0v4h4V5h-4zm6 0v4h2V5h-2zM5 11v4h4v-4H5zm6 0v4h4v-4h-4zm6 0v4h2v-4h-2zM5 17v2h4v-2H5zm6 0v2h4v-2h-4zm6 0v2h2v-2h-2z',
    lines: 'M3 5h18v2H3V5zm0 6h18v2H3v-2zm0 6h18v2H3v-2z',
    square: 'M3 3h18v18H3V3zm2 2v14h14V5H5z',
    moon: 'M12 3a9 9 0 1 0 9 9c0-.5 0-.9-.1-1.4A5.5 5.5 0 0 1 13.4 3.1C12.9 3 12.5 3 12 3z',
    sun: 'M12 7a5 5 0 1 0 0 10 5 5 0 0 0 0-10zM11 1h2v3h-2V1zm0 19h2v3h-2v-3zM1 11h3v2H1v-2zm19 0h3v2h-3v-2zM4.2 5.6l1.4-1.4 2.1 2.1-1.4 1.4-2.1-2.1zm12.1 12.1 1.4-1.4 2.1 2.1-1.4 1.4-2.1-2.1zM18.4 4.2l1.4 1.4-2.1 2.1-1.4-1.4 2.1-2.1zM6.3 16.3l1.4 1.4-2.1 2.1-1.4-1.4 2.1-2.1z',
    board: 'M21 3H3a2 2 0 0 0-2 2v11a2 2 0 0 0 2 2h7l-2 3h2l2-3 2 3h2l-2-3h7a2 2 0 0 0 2-2V5a2 2 0 0 0-2-2zm0 13H3V5h18v11zM6 13.5l3-3 2 2 4.5-4.5 1.4 1.4-5.9 5.9-2-2-1.6 1.6L6 13.5z',
    lock: 'M18 8h-1V6A5 5 0 0 0 7 6v2H6a2 2 0 0 0-2 2v10a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V10a2 2 0 0 0-2-2zM9 6a3 3 0 0 1 6 0v2H9V6zm3 11a2 2 0 1 1 0-4 2 2 0 0 1 0 4z',
    users: 'M16 11a3 3 0 1 0 0-6 3 3 0 0 0 0 6zm-8 0a3 3 0 1 0 0-6 3 3 0 0 0 0 6zm0 2c-2.3 0-7 1.2-7 3.5V19h14v-2.5C15 14.2 10.3 13 8 13zm8 0c-.3 0-.6 0-1 .1 1.2.8 2 1.9 2 3.4V19h6v-2.5c0-2.3-4.7-3.5-7-3.5z',
    star: 'M12 17.3 18.2 21l-1.6-7L22 9.2l-7.2-.6L12 2 9.2 8.6 2 9.2 7.4 14l-1.6 7z',
  };
  return (
    <svg className="icon" viewBox="0 0 24 24" aria-hidden="true">
      <path d={paths[name] || paths.star} />
    </svg>
  );
}

export const KIND_ICON: Record<string, string> = {
  dialogue: 'chat',
  vocab: 'cards',
  grammar: 'grammar',
  sounds: 'ear',
  listening: 'ear',
  speaking: 'mic',
  reading: 'eye',
  writing: 'pen',
  video: 'video',
  test: 'star',
};

export function TopBar({ title, onBack, right }: { title: ReactNode; onBack?: () => void; right?: ReactNode }) {
  const { t } = useI18n();
  return (
    <header className="topbar">
      {onBack ? (
        <button className="icon-btn flip" onClick={onBack} aria-label={t('back')}>
          <Icon name="back" />
        </button>
      ) : (
        <span className="topbar-pad" />
      )}
      <div className="topbar-title">{title}</div>
      {right ?? <span className="topbar-pad" />}
    </header>
  );
}
