// Homework "write in the window": a sheet with a text box and Arabic letter keys. The keys can be
// hidden to type with the device's own keyboard. The text is kept in progress (texts) as it is typed.
import { useEffect, useRef, useState } from 'react';
import { createPortal } from 'react-dom';
import { useI18n } from '../i18n';
import { Icon } from './ui';

const KEYS = ['ض ص ث ق ف غ ع ه خ ح ج د', 'ش س ي ب ل ا ت ن م ك ط', 'ء ئ ؤ ر ى ة و ز ظ ذ أ إ آ'];
const MARKS = ['َ', 'ِ', 'ُ', 'ْ', 'ّ', 'ً', 'ٍ', 'ٌ'];

export function WriteSheet({ title, value, onChange, onClose, check }: { title: string; value: string; onChange: (v: string) => void; onClose: () => void; check?: (text: string) => string }) {
  const { t } = useI18n();
  const [ar, setAr] = useState(() => localStorage.getItem('yusr.arkeys') !== '0');
  const [text, setText] = useState(value);
  const box = useRef<HTMLTextAreaElement>(null);
  const sel = useRef<[number, number]>([value.length, value.length]);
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
    setText(v);
    onChange(v);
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
    localStorage.setItem('yusr.arkeys', ar ? '0' : '1');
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
          rows={6}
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
        {ar && (
          <div className="akeys" dir="rtl">
            {KEYS.map((row, r) => (
              <div key={r} className="akrow">
                {row.split(' ').map((k) => (
                  <button key={k} type="button" className="akey" onMouseDown={(e) => e.preventDefault()} onClick={() => put(k)}>
                    {k}
                  </button>
                ))}
              </div>
            ))}
            <div className="akrow">
              {MARKS.map((k) => (
                <button key={k} type="button" className="akey mark" onMouseDown={(e) => e.preventDefault()} onClick={() => put(k)}>
                  {'ـ' + k}
                </button>
              ))}
            </div>
            <div className="akrow">
              <button type="button" className="akey" onClick={() => put('\n')} aria-label="↵">
                ↵
              </button>
              <button type="button" className="akey" onClick={() => put('،')}>
                ،
              </button>
              <button type="button" className="akey wide" onClick={() => put(' ')}>
                ␣
              </button>
              <button type="button" className="akey" onClick={() => put('.')}>
                .
              </button>
              <button type="button" className="akey" onClick={back} aria-label="⌫">
                ⌫
              </button>
            </div>
          </div>
        )}
        <button className="btn block" onClick={onClose}>
          {t('ready')}
        </button>
      </div>
    </div>,
    document.body,
  );
}
