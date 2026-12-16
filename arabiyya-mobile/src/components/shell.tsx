// The frame around every screen, in the Çay & Türkçe style: a white top bar
// (logo + name, Words, display sheet, settings), a grey mode strip, then the page.
// Plus the small shared pieces: page width, breadcrumbs, eyebrow, tag, panel, pill toggle.
import { useEffect, useState, type ReactNode } from 'react';
import { APP } from '../config';
import { useI18n } from '../i18n';
import { go } from '../router';
import { setSetting, useSettings } from '../store';
import { Icon } from './ui';
import type { Lang } from '../types';

export function Shell({ children, banner = true }: { children: ReactNode; banner?: boolean }) {
  const { t } = useI18n();
  const [sheet, setSheet] = useState(false);
  return (
    <div className="shell">
      <header className="appbar">
        <div className="appbar-in">
          <a className="brand" href="#/">
            <BrandMark />
            <AppName />
          </a>
          <span className="spacer" />
          <button className="icon-btn accent" onClick={() => go('/words')} aria-label={t('words')} title={t('words')}>
            <Icon name="openbook" />
          </button>
          <button className="icon-btn" onClick={() => setSheet(true)} aria-label={t('settingsSheet')} title={t('settingsSheet')}>
            <Icon name="tune" />
          </button>
          <button className="icon-btn" onClick={() => go('/settings')} aria-label={t('profile')} title={t('profile')}>
            <Icon name="account" />
          </button>
        </div>
      </header>
      {banner && (
        <div className="modebar">
          <div className="page-w">{t('bannerSelf')}</div>
        </div>
      )}
      <main className="page-w page">{children}</main>
      {sheet && <DisplaySheet onClose={() => setSheet(false)} />}
    </div>
  );
}

export function BrandMark({ size = 32 }: { size?: number }) {
  return (
    <span className="mark" style={{ width: size, height: size, fontSize: size * 0.62 }} aria-hidden="true">
      ي
    </span>
  );
}

/** "Yusr يُسر": Latin name in ink, Arabic name in the accent colour (like the red "&"). */
export function AppName({ size = 19 }: { size?: number }) {
  const { lang } = useI18n();
  const latin = lang === 'ru' ? APP.nameRu : APP.name;
  return (
    <span className="app-name" style={{ fontSize: size }}>
      {lang !== 'ar' && <span>{latin} </span>}
      <span className="accent ar-name">{APP.nameAr}</span>
    </span>
  );
}

const LANGS: { id: Lang; label: string }[] = [
  { id: 'ar', label: 'AR' },
  { id: 'en', label: 'EN' },
  { id: 'ru', label: 'RU' },
];

/** Bottom sheet with the quick switches: language, vowel marks, light/dark. */
function DisplaySheet({ onClose }: { onClose: () => void }) {
  const { t } = useI18n();
  const s = useSettings();
  const dark = useIsDark();
  useEffect(() => {
    const k = (e: KeyboardEvent) => e.key === 'Escape' && onClose();
    addEventListener('keydown', k);
    return () => removeEventListener('keydown', k);
  }, [onClose]);
  return (
    <div className="sheet-bg" onClick={onClose}>
      <div className="sheet" onClick={(e) => e.stopPropagation()} role="dialog">
        <span className="sheet-handle" />
        <Row label={t('lang')}>
          <PillToggle options={LANGS.map((l) => [l.id, l.label])} value={s.lang} onChange={(v) => setSetting('lang', v)} />
        </Row>
        <Row label={t('harakat')}>
          <PillToggle
            options={[
              [true, t('on')],
              [false, t('off')],
            ]}
            value={s.harakat}
            onChange={(v) => setSetting('harakat', v)}
          />
        </Row>
        <Row label={t('translation')}>
          <PillToggle
            options={[
              [true, t('on')],
              [false, t('off')],
            ]}
            value={s.translation}
            onChange={(v) => setSetting('translation', v)}
          />
        </Row>
        <Row label={t('appearance')}>
          <PillToggle
            dense
            options={[
              ['light', '☀ ' + t('light')],
              ['dark', '☾ ' + t('dark')],
            ]}
            value={dark ? 'dark' : 'light'}
            onChange={(v) => setSetting('theme', v as 'light' | 'dark')}
          />
        </Row>
      </div>
    </div>
  );
}

function Row({ label, children }: { label: string; children: ReactNode }) {
  return (
    <div className="sheet-row">
      <span>{label}</span>
      {children}
    </div>
  );
}

const media = typeof matchMedia === 'function' ? matchMedia('(prefers-color-scheme: dark)') : null;
export function useIsDark() {
  const { theme } = useSettings();
  const [sys, setSys] = useState(media?.matches ?? false);
  useEffect(() => {
    if (!media) return;
    const f = () => setSys(media.matches);
    media.addEventListener('change', f);
    return () => media.removeEventListener('change', f);
  }, []);
  return theme === 'dark' || (theme === 'system' && sys);
}

/** Keeps <html data-theme> in step with the setting. */
export function useTheme() {
  const dark = useIsDark();
  useEffect(() => {
    document.documentElement.dataset.theme = dark ? 'dark' : 'light';
    document.querySelector('meta[name=theme-color]')?.setAttribute('content', dark ? '#1D1B1A' : '#FFFFFF');
  }, [dark]);
}

export function PillToggle<T>({
  options,
  value,
  onChange,
  dense,
}: {
  options: [T, string][];
  value: T;
  onChange: (v: T) => void;
  dense?: boolean;
}) {
  return (
    <div className={`pills ${dense ? 'dense' : ''}`}>
      {options.map(([v, label]) => (
        <button key={String(v)} className={v === value ? 'on' : ''} aria-pressed={v === value} onClick={() => onChange(v)}>
          {label}
        </button>
      ))}
    </div>
  );
}

/** "Home › Book 1 › Unit 1" */
export function Crumbs({ items }: { items: [string, string?][] }) {
  return (
    <nav className="crumbs">
      {items.map(([label, href], i) => (
        <span key={i}>
          {i > 0 && <span className="sep">›</span>}
          {href ? <a href={'#' + href}>{label}</a> : <span>{label}</span>}
        </span>
      ))}
    </nav>
  );
}

export const Eyebrow = ({ children }: { children: ReactNode }) => <div className="eyebrow">{children}</div>;
export const Tag = ({ children }: { children: ReactNode }) => <span className="ctag">{children}</span>;

export function Panel({
  children,
  onClick,
  className = '',
}: {
  children: ReactNode;
  onClick?: () => void;
  className?: string;
}) {
  if (onClick)
    return (
      <button className={`panel tap ${className}`} onClick={onClick}>
        {children}
      </button>
    );
  return <div className={`panel ${className}`}>{children}</div>;
}

/** Grey "YOU" box with the self-study instruction. */
export function InstructionBox({ text }: { text: string }) {
  const { t } = useI18n();
  return (
    <div className="ibox">
      <span className="ibox-tag">{t('you')}</span>
      <span>{text}</span>
    </div>
  );
}

export function Footer() {
  const { t } = useI18n();
  return (
    <footer className="foot">
      <span>© 2026 {APP.name}</span>
      <a href="#/words">{t('words')}</a>
      <a href="#/settings">{t('profile')}</a>
    </footer>
  );
}
