// Arabic letter keys for typing on any device (Words, «Формы слова», the homework window).
import { useState } from 'react';
import { useI18n } from '../i18n';
const ROWS = ['ض ص ث ق ف غ ع ه خ ح ج د', 'ش س ي ب ل ا ت ن م ك ط', 'ء ئ ؤ ر ى ة و ز ظ ذ أ إ آ'].map((r) => r.split(' '));
const MARKS = ['َ', 'ِ', 'ُ', 'ْ', 'ّ', 'ً', 'ٍ', 'ٌ'];
const BELOW = ['ِ', 'ٍ'];

/** marks = a row of vowel signs; text = also a new line, a comma and a full stop. */
export function ArKeys({ onKey, onBack, marks, text }: { onKey: (k: string) => void; onBack: () => void; marks?: boolean; text?: boolean }) {
  const key = (k: string, cls = '', show = k) => (
    // the field keeps the focus and the place of the cursor
    <button key={k} type="button" className={`akey ${cls}`} onMouseDown={(e) => e.preventDefault()} onClick={() => onKey(k)}>
      {show}
    </button>
  );
  return (
    <div className="akeys" dir="rtl">
      {ROWS.map((row, r) => (
        <div key={r} className="akrow">
          {row.map((k) => key(k))}
        </div>
      ))}
      {marks && <div className="akrow">{MARKS.map((k) => key(k, BELOW.includes(k) ? 'sign low' : 'sign', 'ـ' + k))}</div>}
      <div className="akrow">
        {text && key('\n', '', '↵')}
        {text && key('،')}
        {key(' ', 'wide', '␣')}
        {text && key('.')}
        <button type="button" className="akey" onMouseDown={(e) => e.preventDefault()} onClick={onBack} aria-label="⌫">
          ⌫
        </button>
      </div>
    </div>
  );
}

/** Shown or hidden: the choice is remembered for every place with these keys (owner 2027-01-01). */
export function useArKeys(): [boolean, () => void] {
  const [on, setOn] = useState(() => localStorage.getItem('sharh.arkeys') !== '0');
  return [on, () => (localStorage.setItem('sharh.arkeys', on ? '0' : '1'), setOn(!on))];
}
export function KeysSwitch({ on, onFlip }: { on: boolean; onFlip: () => void }) {
  const { t } = useI18n();
  return (
    <button type="button" className="btn small ghost keys-switch" aria-pressed={on} onMouseDown={(e) => e.preventDefault()} onClick={onFlip}>
      ⌨ {t(on ? 'keysHide' : 'arKeys')}
    </button>
  );
}
