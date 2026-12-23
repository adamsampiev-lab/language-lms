// One "Send" button that opens a small menu: Copy, then only the ways of sending that exist.
// to = the person's own contacts (student -> tutor). Without "to" the menu shares a message the
// sender passes on to anyone (tutor -> student): Telegram/WhatsApp pick a chat, email asks the address.
import { useEffect, useRef, useState } from 'react';
import { useI18n } from '../i18n';
import type { TutorCard } from '../backend';
import { Icon } from './ui';

interface Item {
  key: string;
  label: string;
  icon: string;
  href?: string;
  run?: () => void;
}

export function ShareMenu({ label, text, subject, url, to }: { label: string; text: string; subject: string; url?: string; to?: TutorCard | null }) {
  const { t } = useI18n();
  const [open, setOpen] = useState(false);
  const [copied, setCopied] = useState(false);
  const box = useRef<HTMLDivElement>(null);
  useEffect(() => {
    if (!open) return;
    const close = (e: Event) => {
      if (!box.current?.contains(e.target as Node)) setOpen(false);
    };
    const esc = (e: KeyboardEvent) => e.key === 'Escape' && setOpen(false);
    document.addEventListener('pointerdown', close);
    document.addEventListener('keydown', esc);
    return () => {
      document.removeEventListener('pointerdown', close);
      document.removeEventListener('keydown', esc);
    };
  }, [open]);

  const full = url ? `${text}\n${url}` : text;
  const m = encodeURIComponent(full);
  const items: Item[] = [
    {
      key: 'copy',
      label: copied ? t('copied') : t('copy'),
      icon: copied ? 'check' : 'copy',
      run: () => {
        navigator.clipboard?.writeText(full).then(() => {
          setCopied(true);
          setTimeout(() => setCopied(false), 1600);
        });
      },
    },
  ];
  if (to) {
    if (to.telegram) items.push({ key: 'tg', label: 'Telegram', icon: 'send', href: `https://t.me/${to.telegram}?text=${m}` });
    if (to.whatsapp) items.push({ key: 'wa', label: 'WhatsApp', icon: 'chat', href: `https://wa.me/${to.whatsapp}?text=${m}` });
    if (to.email) items.push({ key: 'mail', label: t('email'), icon: 'mail', href: `mailto:${to.email}?subject=${encodeURIComponent(subject)}&body=${m}` });
  } else {
    const tg = url
      ? `https://t.me/share/url?url=${encodeURIComponent(url)}&text=${encodeURIComponent(text)}`
      : `https://t.me/share/url?url=${m}`;
    items.push({ key: 'tg', label: 'Telegram', icon: 'send', href: tg });
    items.push({ key: 'wa', label: 'WhatsApp', icon: 'chat', href: `https://wa.me/?text=${m}` });
    items.push({ key: 'mail', label: t('email'), icon: 'mail', href: `mailto:?subject=${encodeURIComponent(subject)}&body=${m}` });
    if (typeof navigator.share === 'function')
      items.push({ key: 'more', label: t('otherApp'), icon: 'share', run: () => navigator.share({ title: subject, text, url }).catch(() => {}) });
  }

  return (
    <div className="share-menu" ref={box}>
      <button className="btn block" aria-haspopup="menu" aria-expanded={open} onClick={() => setOpen(!open)}>
        <Icon name="send" /> {label}
      </button>
      {open && (
        <div className="share-pop" role="menu">
          {items.map((it) =>
            it.href ? (
              <a key={it.key} role="menuitem" className="share-item" href={it.href} target="_blank" rel="noopener" onClick={() => setOpen(false)}>
                <Icon name={it.icon} /> {it.label}
              </a>
            ) : (
              <button key={it.key} role="menuitem" className="share-item" onClick={it.run}>
                <Icon name={it.icon} /> {it.label}
              </button>
            ),
          )}
        </div>
      )}
    </div>
  );
}
