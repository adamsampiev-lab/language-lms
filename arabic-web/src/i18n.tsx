// Tiny interface-language layer: `t('key')` for interface texts, `tx(obj)` for content texts.
// The Arabic interface mirrors the whole layout (dir="rtl").
import { createContext, useCallback, useContext, useEffect, useMemo, useState, type ReactNode } from 'react';
import type { L10n, Lang } from './types';
import { translate } from './strings';

const KEY = 'arabic.lang';
const isLang = (v: unknown): v is Lang => v === 'en' || v === 'ru' || v === 'ar';

function initialLang(): Lang {
  const saved = localStorage.getItem(KEY);
  if (isLang(saved)) return saved;
  const nav = navigator.language.toLowerCase();
  return nav.startsWith('ru') ? 'ru' : nav.startsWith('ar') ? 'ar' : 'en';
}

interface Ctx {
  lang: Lang;
  setLang: (l: Lang) => void;
  t: (key: string) => string;
  /** Content text in the interface language, falling back to English. */
  tx: (v: L10n | string | undefined) => string;
  /** Content text in one given language only ('' when it does not exist). */
  txOnly: (v: L10n | string | undefined, lang: Lang) => string;
}

const I18nContext = createContext<Ctx | null>(null);

export function I18nProvider({ children }: { children: ReactNode }) {
  const [lang, setLangState] = useState<Lang>(initialLang);
  const setLang = useCallback((l: Lang) => {
    localStorage.setItem(KEY, l);
    setLangState(l);
  }, []);
  useEffect(() => {
    document.documentElement.lang = lang;
    document.documentElement.dir = lang === 'ar' ? 'rtl' : 'ltr';
  }, [lang]);
  const value = useMemo<Ctx>(
    () => ({
      lang,
      setLang,
      t: (key) => translate(key, lang),
      tx: (v) => (v === undefined ? '' : typeof v === 'string' ? v : v[lang] || v.en || ''),
      txOnly: (v, l) => (v === undefined ? '' : typeof v === 'string' ? v : v[l] || ''),
    }),
    [lang, setLang],
  );
  return <I18nContext.Provider value={value}>{children}</I18nContext.Provider>;
}

export function useI18n(): Ctx {
  const c = useContext(I18nContext);
  if (!c) throw new Error('useI18n outside I18nProvider');
  return c;
}
