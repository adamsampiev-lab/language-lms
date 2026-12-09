// Per-tutor configuration. Levels, prices and languages live here, never hard-coded in screens.
import type { L10n, Lang, LevelConfig } from './types';

export const APP = {
  // "Arabic MSA" for now; the Russian interface shows the Russian equivalent.
  name: { en: 'Arabic MSA', ru: 'Арабский MSA', ar: 'العربية الفصحى' } as Required<L10n>,
  languages: ['en', 'ru', 'ar'] as Lang[],
  // Prices in RUB, same as the Salima app (placeholder until the tutor confirms). Online payment is not
  // connected: the tutor confirms each payment by hand on the Students page.
  prices: { currency: 'RUB', oneOnOneHour: 1000, groupHour: 500, selfStudySubscription: 200 },
};

export const LEVELS: LevelConfig[] = [
  { id: 'a1', label: 'A1', name: { en: 'Beginner', ru: 'Начальный', ar: 'مبتدئ' }, transliteration: true },
  { id: 'a2', label: 'A2', name: { en: 'Elementary', ru: 'Элементарный', ar: 'ابتدائي' }, transliteration: true },
];

export const levelById = (id: string) => LEVELS.find((l) => l.id === id);
export const LANG_LABEL: Record<Lang, string> = { en: 'EN', ru: 'RU', ar: 'ع' };
