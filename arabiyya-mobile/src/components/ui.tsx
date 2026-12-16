// Small shared pieces: Arabic text, play button, pictures, top bar.
import { useEffect, useState, type ReactNode } from 'react';
import { useSettings } from '../store';
import { stripMarks } from '../script';
import { useI18n } from '../i18n';
import { play, sourceFor, type AudioSource } from '../audio';
import { imgUrl } from '../content';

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
      {harakat ? children : stripMarks(children)}
    </span>
  );
}

/** Round play button. Shows "audio soon" when there is no recording and no device voice. */
export function Play({ text, small, label }: { text: string; small?: boolean; label?: boolean }) {
  const { t } = useI18n();
  const [src, setSrc] = useState<AudioSource | null>(null);
  const [busy, setBusy] = useState(false);
  useEffect(() => {
    sourceFor(text).then(setSrc);
  }, [text]);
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
      onClick={async (e) => {
        e.stopPropagation();
        setBusy(true);
        await play(text);
        setBusy(false);
      }}
    >
      <Icon name="play" />
      {label && <span className="play-label">{t('listen')}</span>}
      {src === 'synth' && !small && <span className="synth">{t('synth')}</span>}
    </button>
  );
}

export function Pic({ unit, img, className = '' }: { unit: string; img?: string; className?: string }) {
  if (!img) return null;
  return <img className={`pic ${className}`} src={imgUrl(unit, img)} alt="" loading="lazy" draggable={false} />;
}

export function Icon({ name }: { name: string }) {
  const paths: Record<string, string> = {
    play: 'M8 5v14l11-7z',
    mute: 'M3 9v6h4l5 5V4L7 9H3zm13.6 3 2.7-2.7-1.4-1.4-2.7 2.7-2.7-2.7-1.4 1.4 2.7 2.7-2.7 2.7 1.4 1.4 2.7-2.7 2.7 2.7 1.4-1.4z',
    home: 'M10 20v-6h4v6h5v-8h3L12 3 2 12h3v8z',
    book: 'M18 2H6c-1.1 0-2 .9-2 2v16c0 1.1.9 2 2 2h12c1.1 0 2-.9 2-2V4c0-1.1-.9-2-2-2zM6 4h5v8l-2.5-1.5L6 12V4z',
    cards: 'M4 6H2v14c0 1.1.9 2 2 2h14v-2H4V6zm16-4H8c-1.1 0-2 .9-2 2v12c0 1.1.9 2 2 2h12c1.1 0 2-.9 2-2V4c0-1.1-.9-2-2-2z',
    gear: 'M19.4 13a7.5 7.5 0 0 0 0-2l2.1-1.6-2-3.4-2.5 1a7 7 0 0 0-1.7-1L15 3.3h-4l-.4 2.7a7 7 0 0 0-1.7 1l-2.5-1-2 3.4L6.6 11a7.5 7.5 0 0 0 0 2l-2.1 1.6 2 3.4 2.5-1a7 7 0 0 0 1.7 1l.4 2.7h4l.4-2.7a7 7 0 0 0 1.7-1l2.5 1 2-3.4zM13 15.5a3.5 3.5 0 1 1 0-7 3.5 3.5 0 0 1 0 7z',
    close: 'M19 6.4 17.6 5 12 10.6 6.4 5 5 6.4 10.6 12 5 17.6 6.4 19 12 13.4 17.6 19 19 17.6 13.4 12z',
    back: 'M20 11H7.8l5.6-5.6L12 4l-8 8 8 8 1.4-1.4L7.8 13H20z',
    page: 'M14 2H6c-1.1 0-2 .9-2 2v16c0 1.1.9 2 2 2h12c1.1 0 2-.9 2-2V8l-6-6zm2 16H8v-2h8v2zm0-4H8v-2h8v2zm-3-5V3.5L18.5 9H13z',
    check: 'M9 16.2 4.8 12l-1.4 1.4L9 19 21 7l-1.4-1.4z',
    eye: 'M12 4.5C7 4.5 2.7 7.6 1 12c1.7 4.4 6 7.5 11 7.5s9.3-3.1 11-7.5c-1.7-4.4-6-7.5-11-7.5zM12 17a5 5 0 1 1 0-10 5 5 0 0 1 0 10zm0-8a3 3 0 1 0 0 6 3 3 0 0 0 0-6z',
    mic: 'M12 14a3 3 0 0 0 3-3V5a3 3 0 0 0-6 0v6a3 3 0 0 0 3 3zm5.3-3c0 3-2.5 5.1-5.3 5.1S6.7 14 6.7 11H5c0 3.4 2.7 6.2 6 6.7V21h2v-3.3c3.3-.5 6-3.3 6-6.7h-1.7z',
    pen: 'M3 17.2V21h3.8l11-11-3.8-3.8-11 11zM20.7 7a1 1 0 0 0 0-1.4l-2.3-2.3a1 1 0 0 0-1.4 0l-1.8 1.8 3.8 3.8L20.7 7z',
    ear: 'M17 20c-.3 0-.6-.1-.8-.2-.7-.4-1.2-.9-1.7-2.4-.5-1.5-1.4-2.2-2.3-2.9-.8-.6-1.6-1.2-2.3-2.4-.5-1-.9-2-.9-3.1 0-3.4 2.6-6 6-6s6 2.6 6 6h-2c0-2.3-1.7-4-4-4s-4 1.7-4 4c0 .8.3 1.6.6 2.2.5 1 1.1 1.4 1.8 2 1 .7 2.2 1.6 2.9 3.6.4 1.2.7 1.5 1 1.6.1.1.2.1.3.1 1.1 0 2-.9 2-2h2c0 2.2-1.8 4-4 4z',
    chat: 'M20 2H4c-1.1 0-2 .9-2 2v18l4-4h14c1.1 0 2-.9 2-2V4c0-1.1-.9-2-2-2z',
    abc: 'M3 5v14h2v-5h4v5h2V5H3zm2 7V7h4v5H5zm8-7v14h6a3 3 0 0 0 1.8-5.4A3 3 0 0 0 19 5h-6zm2 2h4a1 1 0 0 1 0 2h-4V7zm0 4h4a1 1 0 0 1 0 2h-4v-2z',
    grammar: 'M4 4h16v2H4zm0 4h10v2H4zm0 4h16v2H4zm0 4h10v2H4z',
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
