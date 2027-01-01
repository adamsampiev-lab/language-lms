// Interface language helpers: t('key') for interface texts, tx(obj) for content translations.
import { useEffect } from 'react';
import { useSettings } from './store';
import { translate, type Key } from './strings';
import type { L } from './types';

export function useI18n() {
  const { lang } = useSettings();
  return {
    lang,
    t: (k: Key) => translate(k, lang),
    /** Content text in the interface language; Arabic UI shows the Arabic original. */
    tx: (v?: L) => (v ? v[lang] || v.en || v.ar || '' : ''),
    /** Translation of content (en/ru) only; '' in the Arabic interface. */
    tr: (v?: L) => (v && lang !== 'ar' ? v[lang] || '' : ''),
  };
}

/** Keep <html lang/dir> in step with the interface language. */
export function useDocumentLang() {
  const { lang } = useSettings();
  useEffect(() => {
    document.documentElement.lang = lang;
    document.documentElement.dir = lang === 'ar' ? 'rtl' : 'ltr';
  }, [lang]);
}
