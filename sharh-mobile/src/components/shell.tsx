// The frame around every screen, in the Çay & Türkçe style: a white top bar
// (logo + name, Words, display sheet, settings), a grey mode strip, then the page.
// Plus the small shared pieces: page width, breadcrumbs, eyebrow, tag, panel, pill toggle.
import { BoardHost, openHereBoard, setBoardHere } from './BoardHost';
import { LiveBanner } from './LiveBanner';
import { useInboxCount, useMyTasks, useStudentInbox } from '../work';
import { useAccount, useLive } from '../backend';
import { useA } from '../acc-strings';
import { useEffect, useRef, useState, useSyncExternalStore, type CSSProperties, type ReactNode } from 'react';
import { APP } from '../config';
import { useI18n } from '../i18n';
import { go, goBack, useRoute } from '../router';
import { currentOwner, onOwnerChange, resetProgress, setSetting, useProgress, useSettings } from '../store';
import { answerAdopt, useAdoptAsk } from '../sync';
import { Icon, Mixed } from './ui';
import type { Lang } from '../types';

export function Shell({ children, banner = true }: { children: ReactNode; banner?: boolean }) {
  const { t } = useI18n();
  const s = useSettings();
  const [sheet, setSheet] = useState(false);
  const { parts } = useRoute();
  const who = useSyncExternalStore(onOwnerChange, currentOwner);
  if (parts[0] !== 'lesson') setBoardHere(null);
  const live = useLive();
  const liveOn = !!(live.hosting || live.following);
  const { user } = useAccount();
  const staff = !!user && user.role !== 'student'; // during a live lesson the banner replaces the mode switch
  return (
    <div className="shell">
      <header className="appbar">
        <div className="appbar-in">
          {parts.length > 0 && (
            <button className="icon-btn flip appbar-back" onClick={goBack} aria-label={t('back')} title={t('back')}>
              <Icon name="back" />
            </button>
          )}
          <a className="brand" href="#/">
            <BrandMark />
            <AppName />
          </a>
          <span className="spacer" />
          <RefMenu at={parts[0] ?? ''} />
          <button className="icon-btn accent top-link" onClick={() => openHereBoard(t('boardFree'))} aria-label={t('board')} title={t('board')}>
            <Icon name="board" />
            <span className="ib-l">{t('board')}</span>
          </button>
          <span className="appbar-sep wide-only" />
          <button className="icon-btn" onClick={() => setSheet(true)} aria-label={t('settingsSheet')} title={t('settingsSheet')}>
            <Icon name="tune" />
            <span className="ib-l">{t('navSettings')}</span>
          </button>
          <button className={`icon-btn ${parts[0] === 'account' ? 'on' : ''}`} onClick={() => go('/account')} aria-label={t('navProfile')} title={t('navProfile')}>
            <Icon name="account" />
            <WorkCount />
            <span className="ib-l">{t('navProfile')}</span>
          </button>
        </div>
      </header>
      {banner && !staff && !liveOn && parts.length === 0 && (
        <div className="modebar" style={uiZoom(s.uiSize)}>
          <div className="page-w modebar-in">
            <div className="seg" role="tablist">
              <span className={`seg-thumb ${s.mode === 'tutor' ? 'end' : ''}`} />
              <button role="tab" aria-selected={s.mode === 'self'} className={s.mode === 'self' ? 'on' : ''} onClick={() => setSetting('mode', 'self')}>
                {t('modeSelf')}
              </button>
              <button role="tab" aria-selected={s.mode === 'tutor'} className={s.mode === 'tutor' ? 'on' : ''} onClick={() => setSetting('mode', 'tutor')}>
                {t('modeTutor')}
              </button>
            </div>
            <span className="modebar-text wide-only">{s.mode === 'tutor' ? t('bannerTutor') : t('bannerSelf')}</span>
          </div>
        </div>
      )}
      <LiveBanner />
      <main key={parts.join('/') + '|' + who} className="page-w page enter" style={uiZoom(s.uiSize)}>
        {children}
      </main>
      {sheet && <DisplaySheet onClose={() => setSheet(false)} />}
      <BoardHost />
      <AdoptAsk />
    </div>
  );
}

/** «Справочник» (owner 2026-12-30): words, grammar and word forms under one button; each row opens its own page. */
const REF = [
  ['words', 'openbook', 'words', 'refWords'],
  ['grammar', 'grammar', 'grammar', 'refGrammar'],
  ['forms', 'forms', 'formsShort', 'refForms'],
] as const;
function RefMenu({ at }: { at: string }) {
  const { t } = useI18n();
  const [open, setOpen] = useState(false);
  const box = useRef<HTMLDivElement>(null);
  useEffect(() => {
    if (!open) return;
    const away = (e: Event) => !box.current?.contains(e.target as Node) && setOpen(false);
    const esc = (e: KeyboardEvent) => e.key === 'Escape' && (setOpen(false), box.current?.querySelector('button')?.focus());
    const shut = () => setOpen(false);
    document.addEventListener('pointerdown', away);
    document.addEventListener('focusin', away);
    document.addEventListener('keydown', esc);
    window.addEventListener('hashchange', shut);
    return () => {
      document.removeEventListener('pointerdown', away);
      document.removeEventListener('focusin', away);
      document.removeEventListener('keydown', esc);
      window.removeEventListener('hashchange', shut);
    };
  }, [open]);
  const here = REF.some(([r]) => r === at);
  return (
    <div className="ref" ref={box}>
      <button className={`icon-btn accent top-link ${open || here ? 'on' : ''}`} onClick={() => setOpen(!open)} aria-expanded={open} aria-label={t('refMenu')} title={t('refMenu')}>
        <Icon name="book" />
        <span className="ib-l">{t('refMenu')}</span>
      </button>
      {open && (
        <nav className="ref-menu" aria-label={t('refMenu')}>
          {REF.map(([r, icon, name, sub]) => (
            <button key={r} aria-current={at === r ? 'page' : undefined} onClick={() => (setOpen(false), go(`/${r}`))}>
              <Icon name={icon} />
              <span>
                <b>{t(name)}</b>
                <small>{t(sub)}</small>
              </span>
            </button>
          ))}
        </nav>
      )}
    </div>
  );
}

/** "Move the progress from this device?" after signing in to an account (sync.ts). */
function AdoptAsk() {
  const ask = useAdoptAsk();
  const a = useA();
  if (!ask) return null;
  return (
    <div className="sheet-bg">
      <div className="sheet adopt" role="dialog" aria-modal="true" aria-labelledby="adopt-t">
        <span className="sheet-handle" />
        <h3 id="adopt-t">{a('adoptTitle')}</h3>
        <p className="muted">{a('adoptText')}</p>
        <div className="row-btns">
          <button className="btn" onClick={() => answerAdopt(true)}>{a('adoptYes')}</button>
          <button className="btn ghost" onClick={() => answerAdopt(false)}>{a('adoptNo')}</button>
        </div>
      </div>
    </div>
  );
}

/** Interface size (owner 2026-12-23): the page content is zoomed; the top bar and the board stay as they are. */
const uiZoom = (z = 1) => (z === 1 ? undefined : ({ zoom: z, '--ui': z } as CSSProperties));

export function BrandMark({ size = 32 }: { size?: number }) {
  return (
    <span className="mark" style={{ width: size, height: size, fontSize: size * 0.62 }} aria-hidden="true">
      ش
    </span>
  );
}

/** "Sharh شَرْح": Latin name in ink, Arabic name in the accent colour (like the red "&"). */
export function AppName({ size = 19 }: { size?: number }) {
  const { lang } = useI18n();
  const latin = lang === 'ru' ? APP.nameRu : APP.name;
  return (
    <span className="app-name" style={{ fontSize: size }}>
      <span className="ar-name gold-text">{APP.nameAr}</span>
      {lang !== 'ar' && <span className="lat-name">{latin}</span>}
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
  const { user } = useAccount();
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
        <Row label={t('textSize')}>
          <PillToggle dense options={[0.9, 1, 1.2, 1.4].map((v) => [v, <span key={v} className="ar" style={{ fontSize: `${v}rem`, lineHeight: 1 }}>أ</span>])} value={s.arSize} onChange={(v) => setSetting('arSize', v)} />
        </Row>
        <Row label={t('uiSize')}>
          <PillToggle dense options={[0.9, 1, 1.1, 1.25].map((v) => [v, <span key={v} style={{ fontSize: `${v * 13}px` }}>Aa</span>])} value={s.uiSize ?? 1} onChange={(v) => setSetting('uiSize', v)} />
        </Row>
        <details className="sheet-more">
          <summary>{t('install')}</summary>
          <p className="muted">{t('installHint')}</p>
        </details>
        {/* it also empties the account, for good: not for students (owner 2026-12-30) */}
        {user && user.role !== 'student' && (
          <details className="sheet-more">
            <summary>{t('resetProgress')}</summary>
            <p className="muted">{t('resetConfirm')}</p>
            <button className="btn small ghost danger" onClick={() => (resetProgress(), onClose())}>
              {t('resetProgress')}
            </button>
          </details>
        )}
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
    document.querySelector('meta[name=theme-color]')?.setAttribute('content', '#0B0B0B');
  }, [dark]);
}

export function PillToggle<T>({
  options,
  value,
  onChange,
  dense,
}: {
  options: [T, ReactNode][];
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
      <span><Mixed text={text} /></span>
    </div>
  );
}

/** What waits in the profile: homework to do and new messages (student) or new works in the inbox
 *  (tutor, admin). */
export function useWorkCount() {
  const { user } = useAccount();
  const tasks = useMyTasks();
  const prog = useProgress();
  const inbox = useInboxCount();
  const { unread } = useStudentInbox();
  const todo = (tasks ?? []).filter((x) => !x.items.every((_, i) => prog.hw[`${x.unit}/${x.lesson}`]?.includes(i))).length;
  return !user ? 0 : user.role === 'student' ? todo + unread : inbox;
}
export function WorkCount() {
  const n = useWorkCount();
  return n ? <span className="count-badge">{n}</span> : null;
}

export function Footer() {
  return (
    <footer className="foot">
      <span>© 2026 {APP.name}</span>
    </footer>
  );
}
