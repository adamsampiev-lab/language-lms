// A text box with an on-screen Arabic keyboard (letters, vowel marks, space, delete), so students can
// answer without installing an Arabic keyboard on their phone or computer.
import { useRef } from 'react';
import { useI18n } from '../i18n';

const LETTERS = 'ا ب ت ث ج ح خ د ذ ر ز س ش ص ض ط ظ ع غ ف ق ك ل م ن ه و ي'.split(' ');
const EXTRA = ['ء', 'أ', 'إ', 'آ', 'ؤ', 'ئ', 'ة', 'ى'];
const MARKS = ['َ', 'ُ', 'ِ', 'ْ', 'ّ', 'ً', 'ٌ', 'ٍ']; // fatha damma kasra sukun shadda tanween x3

interface Props {
  value: string;
  onChange: (v: string) => void;
  rows?: number; // > 1 makes a text area
  placeholder?: string;
  label?: string;
  className?: string;
}

export function ArabicInput({ value, onChange, rows = 1, placeholder, label, className }: Props) {
  const { t } = useI18n();
  const ref = useRef<HTMLInputElement & HTMLTextAreaElement>(null);

  const edit = (fn: (before: string, after: string) => { text: string; caret: number }) => {
    const el = ref.current;
    const start = el?.selectionStart ?? value.length;
    const end = el?.selectionEnd ?? value.length;
    const r = fn(value.slice(0, start), value.slice(end));
    onChange(r.text);
    requestAnimationFrame(() => {
      el?.focus();
      el?.setSelectionRange(r.caret, r.caret);
    });
  };
  const insert = (s: string) => edit((b, a) => ({ text: b + s + a, caret: (b + s).length }));
  const backspace = () =>
    edit((b, a) => {
      const sel = ref.current && ref.current.selectionStart !== ref.current.selectionEnd;
      if (sel) return { text: b + a, caret: b.length };
      const chars = [...b];
      chars.pop();
      const nb = chars.join('');
      return { text: nb + a, caret: nb.length };
    });

  const common = {
    ref,
    value,
    dir: 'auto' as const,
    lang: 'ar',
    className: 'ar-input ar ' + (className ?? ''),
    placeholder,
    'aria-label': label ?? placeholder,
    autoCorrect: 'off',
    autoCapitalize: 'off',
    spellCheck: false,
    onChange: (e: { target: { value: string } }) => onChange(e.target.value),
  };

  // onMouseDown preventDefault: tapping a key must not take the cursor away from the text box.
  const keep = (e: React.MouseEvent) => e.preventDefault();
  const key = (label: string, onClick: () => void, extra = '', title?: string) => (
    <button key={label + extra} type="button" className={'key ar ' + extra} onMouseDown={keep} onClick={onClick} title={title} aria-label={title ?? label}>
      {label}
    </button>
  );

  return (
    <div className="ar-keyboard-wrap">
      {rows > 1 ? <textarea {...(common as object)} rows={rows} /> : <input {...(common as object)} type="text" />}
      <div className="ar-keys" dir="rtl">
        {LETTERS.map((l) => key(l, () => insert(l)))}
        {EXTRA.map((l) => key(l, () => insert(l)))}
        {MARKS.map((m) => key('\u0640' + m, () => insert(m), 'mark', t('keyboard.marks')))}
      </div>
      <div className="ar-keys bottom" dir="ltr">
        <button type="button" className="key wide" onMouseDown={keep} onClick={() => insert(' ')}>{t('keyboard.space')}</button>
        <button type="button" className="key" onMouseDown={keep} onClick={backspace} aria-label={t('keyboard.delete')} title={t('keyboard.delete')}>
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
            <path d="M21 5H9l-7 7 7 7h12z" />
            <path d="M16 9l-6 6M10 9l6 6" />
          </svg>
        </button>
      </div>
    </div>
  );
}
