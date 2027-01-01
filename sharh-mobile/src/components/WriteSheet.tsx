// Homework "write in the window": a sheet with a text box and Arabic letter keys. The keys can be
// hidden to type with the device's own keyboard. The text is kept in progress (texts) as it is typed.
import { useCallback, useEffect, useRef, useState } from 'react';
import { createPortal } from 'react-dom';
import { useI18n } from '../i18n';
import { useSharedText } from '../livesync';
import { ArKeys } from './ArKeys';
import { Icon } from './ui';

export function WriteSheet({ title, value, onChange, onClose: shut, check, share }: { title: string; value: string; onChange: (v: string) => void; onClose: () => void; check?: (text: string) => string; share?: { key: string; owner: boolean } }) {
  const { t } = useI18n();
  const [ar, setAr] = useState(() => localStorage.getItem('sharh.arkeys') !== '0');
  const [text, setText] = useState(value);
  const latest = useRef(value);
  const shutRef = useRef(shut);
  shutRef.current = shut;
  const box = useRef<HTMLTextAreaElement>(null);
  const sel = useRef<[number, number]>([value.length, value.length]);
  // in a live lesson the other person's typing appears here, and the cursor keeps its place
  const live = useSharedText(share, () => latest.current, (v) => {
    const old = latest.current;
    if (v === old) return;
    let same = 0;
    while (same < v.length && v[same] === old[same]) same++;
    const move = (p: number) => (p <= same ? p : Math.max(same, Math.min(v.length, p + v.length - old.length)));
    sel.current = [move(sel.current[0]), move(sel.current[1])];
    latest.current = v;
    setText(v);
    onChange(v);
    requestAnimationFrame(() => document.activeElement === box.current && box.current?.setSelectionRange(...sel.current));
  });
  const onClose = useCallback(() => (live.flush(), shutRef.current()), [live.flush]);
  useEffect(() => {
    document.body.classList.add('no-scroll');
    const esc = (e: KeyboardEvent) => e.key === 'Escape' && onClose();
    window.addEventListener('keydown', esc);
    return () => {
      document.body.classList.remove('no-scroll');
      window.removeEventListener('keydown', esc);
    };
  }, [onClose]);
  const set = (v: string) => {
    latest.current = v;
    setText(v);
    onChange(v);
    live.typed();
  };
  const remember = () => {
    const el = box.current;
    if (el) sel.current = [el.selectionStart, el.selectionEnd];
  };
  const put = (k: string) => {
    const [a, b] = sel.current;
    const v = text.slice(0, a) + k + text.slice(b);
    set(v);
    sel.current = [a + k.length, a + k.length];
    requestAnimationFrame(() => box.current?.setSelectionRange(a + k.length, a + k.length));
  };
  const back = () => {
    const [a, b] = sel.current;
    if (a !== b) {
      set(text.slice(0, a) + text.slice(b));
      sel.current = [a, a];
      return;
    }
    if (a === 0) return;
    const head = [...text.slice(0, a)];
    head.pop();
    const h = head.join('');
    set(h + text.slice(a));
    sel.current = [h.length, h.length];
  };
  const toggle = () => {
    localStorage.setItem('sharh.arkeys', ar ? '0' : '1');
    setAr(!ar);
    setTimeout(() => box.current?.focus(), 0);
  };
  return createPortal(
    <div className="fm-sheet-bg" onClick={onClose}>
      <div className="fm-sheet write-sheet" role="dialog" aria-label={t('writeTitle')} onClick={(e) => e.stopPropagation()}>
        <div className="fm-sheet-top">
          <b>{t('writeTitle')}</b>
          <button className="icon-btn" onClick={onClose} aria-label={t('close')}>
            <Icon name="close" />
          </button>
        </div>
        <p className="muted small">{title}</p>
        <textarea
          ref={box}
          className="write-box"
          dir="auto"
          lang="ar"
          rows={4}
          value={text}
          inputMode={ar ? 'none' : 'text'}
          onChange={(e) => (set(e.target.value), remember())}
          onSelect={remember}
          onKeyUp={remember}
          onClick={remember}
          placeholder="…"
          spellCheck={false}
        />
        <div className="write-bar">
          <button className="btn small ghost" onClick={toggle}>
            ⌨ {ar ? t('devKeys') : t('arKeys')}
          </button>
          <span className="muted small">{text.trim() ? `✓ ${t('saved')}` : ''}</span>
        </div>
        {check && text.trim() && (() => {
          const miss = check(text);
          return <p className={`write-check ${miss ? 'no' : 'ok'}`}>{miss || `✓ ${t('writeOk')}`}</p>;
        })()}
        {ar && <ArKeys marks text onKey={put} onBack={back} />}
        <button className="btn block" onClick={onClose}>
          {t('ready')}
        </button>
      </div>
    </div>,
    document.body,
  );
}
