// Everything that shows Arabic text: the vowel-marks switch, transliteration (with hide / tap-to-see),
// and meanings. One place, so every section behaves the same.
import { createContext, useCallback, useContext, useEffect, useMemo, useState, type ReactNode } from 'react';
import { useI18n } from '../i18n';
import { hasArabic, stripMarks } from '../script';
import type { L10n, Phrase } from '../types';

const MARKS_KEY = 'arabic.marks';
const TL_KEY = 'arabic.translit';

interface ScriptCtx {
  marks: boolean;
  translit: boolean;
  setMarks: (v: boolean) => void;
  setTranslit: (v: boolean) => void;
}
const Ctx = createContext<ScriptCtx | null>(null);

const read = (k: string) => localStorage.getItem(k) !== 'off'; // both are on by default

export function ScriptProvider({ children }: { children: ReactNode }) {
  const [marks, setM] = useState(() => read(MARKS_KEY));
  const [translit, setT] = useState(() => read(TL_KEY));
  const setMarks = useCallback((v: boolean) => {
    localStorage.setItem(MARKS_KEY, v ? 'on' : 'off');
    setM(v);
  }, []);
  const setTranslit = useCallback((v: boolean) => {
    localStorage.setItem(TL_KEY, v ? 'on' : 'off');
    setT(v);
  }, []);
  const value = useMemo(() => ({ marks, translit, setMarks, setTranslit }), [marks, translit, setMarks, setTranslit]);
  return <Ctx.Provider value={value}>{children}</Ctx.Provider>;
}

export function useScript(): ScriptCtx {
  const c = useContext(Ctx);
  if (!c) throw new Error('useScript outside ScriptProvider');
  return c;
}

/** True while the section's "Hide transliteration" button is on. */
export const TlHiddenCtx = createContext(false);

/** Arabic text: target font, right-to-left, marks removed when the switch is off. */
export function Ar({ text, className }: { text: string; className?: string }) {
  const { marks } = useScript();
  return (
    <span className={'ar' + (className ? ' ' + className : '')} lang="ar" dir="rtl">
      {marks ? text : stripMarks(text)}
    </span>
  );
}

/** Text that may be Arabic or not (quiz options, table cells): Arabic gets the Arabic treatment. */
export function Auto({ text, className }: { text: string; className?: string }) {
  return hasArabic(text) ? <Ar text={text} className={className} /> : <span className={className}>{text}</span>;
}

/** Content text in the interface language; Arabic-script strings inside get the Arabic font. */
export function Tx({ v }: { v: L10n | string | undefined }) {
  const { tx } = useI18n();
  return <>{tx(v)}</>;
}

/** Transliteration under an Arabic line: Latin in the English interface, Cyrillic in the Russian one. */
export function Translit({ item, text, centered }: { item?: { tl?: { en?: string; ru?: string } }; text?: string; centered?: boolean }) {
  const { lang, t } = useI18n();
  const { translit } = useScript();
  const hidden = useContext(TlHiddenCtx);
  const [open, setOpen] = useState(false);
  useEffect(() => {
    if (hidden) setOpen(false);
  }, [hidden]);
  if (!translit || lang === 'ar') return null;
  const s = text ?? (lang === 'ru' ? item?.tl?.ru : item?.tl?.en) ?? '';
  if (!s) return null;
  if (hidden && !open) {
    return (
      <button type="button" className={'tl-eye' + (centered ? ' c' : '')} onClick={() => setOpen(true)} aria-label={t('translit.tap')} title={t('translit.tap')}>
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
          <path d="M1 12s4-7 11-7 11 7 11 7-4 7-11 7S1 12 1 12z" />
          <circle cx="12" cy="12" r="3" />
        </svg>
      </button>
    );
  }
  return <div className={'tl' + (centered ? ' c' : '')}>{s}</div>;
}

/** Meaning of a phrase. In the Arabic interface it sits behind a tap (English, or Russian if that is all there is). */
export function Meaning({ item, className }: { item: { en?: string; ru?: string }; className?: string }) {
  const { lang, t } = useI18n();
  const [open, setOpen] = useState(false);
  const text = lang === 'ru' ? item.ru || item.en : item.en || item.ru;
  if (!text) return null;
  if (lang === 'ar' && !open) {
    return (
      <button type="button" className="meaning-tap" onClick={() => setOpen(true)}>
        {t('translation.tap')}
      </button>
    );
  }
  return (
    <div className={'meaning' + (className ? ' ' + className : '')} dir={lang === 'ar' ? 'ltr' : undefined}>
      {text}
    </div>
  );
}

/** Convenience: pick the right meaning text for a phrase in the current interface language. */
export function phraseMeaning(p: Phrase, lang: string): string {
  return (lang === 'ru' ? p.ru || p.en : p.en || p.ru) ?? '';
}

/** A title with an Arabic version: Arabic only in the Arabic interface, otherwise the translation with the Arabic beside it. */
export function Title({ v }: { v: L10n }) {
  const { lang } = useI18n();
  if (lang === 'ar') return v.ar ? <Ar text={v.ar} /> : <>{v.en}</>;
  const ui = v[lang] || v.en || '';
  return (
    <>
      {ui}
      {v.ar ? <> <Ar text={v.ar} className="title-ar" /></> : null}
    </>
  );
}
