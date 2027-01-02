import { useI18n } from '../i18n';

/** "b1u03/2" → «Уровень 1 · Юнит 3 · Урок 2» */
export function useWhere() {
  const { t } = useI18n();
  return (w: string) => {
    const m = /^b(\d+)([ux])(\d+)\/(\d+)$/.exec(w);
    return m ? `${t('book')} ${m[1]} · ${t('unit')} ${Number(m[3]) + (m[2] === 'x' ? 16 : 0)} · ${t('lesson')} ${m[4]}` : w;
  };
}
