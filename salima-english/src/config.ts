// Per-tutor configuration. Levels, prices and languages live here, never hard-coded in screens.
import type { SectionConfig, Lang } from './types';

export const APP = {
  name: 'Salima English',
  languages: ['en', 'ru'] as Lang[],
  // Prices in RUB (decided 2026-12-08). Online payment providers are not connected yet.
  prices: { currency: 'RUB', oneOnOneHour: 1000, groupHour: 500, selfStudySubscription: 200 },
};

export const SECTIONS: SectionConfig[] = [
  {
    id: 'kids',
    title: { en: 'Kids', ru: 'Дети' },
    blurb: {
      en: 'Ages 6–12. Alphabet and phonics, songs, stories and games, with stars to collect.',
      ru: 'От 6 до 12 лет. Алфавит и фонетика, песенки, истории и игры.',
    },
    levels: [
      { id: 'alphabet', label: { en: 'Alphabet', ru: 'Алфавит' }, name: { en: 'Alphabet & Phonics', ru: 'Алфавит и звуки' } },
      { id: 'a1', label: { en: 'A1' }, name: { en: 'Beginner', ru: 'Начальный' } },
      { id: 'a2', label: { en: 'A2' }, name: { en: 'Elementary', ru: 'Элементарный' } },
      { id: 'b1', label: { en: 'B1' }, name: { en: 'Intermediate', ru: 'Средний' } },
      { id: 'b2', label: { en: 'B2' }, name: { en: 'Upper-intermediate', ru: 'Выше среднего' } },
    ],
  },
  {
    id: 'adults',
    title: { en: 'Adults', ru: 'Взрослые' },
    blurb: {
      en: 'Teens and adults. Real-life speaking, reading, listening and writing for work, travel and study.',
      ru: 'Подростки и взрослые. Живая речь, чтение, аудирование и письмо для работы, поездок и учёбы.',
    },
    levels: [
      { id: 'a1', label: { en: 'A1' }, name: { en: 'Beginner', ru: 'Начальный' } },
      { id: 'a2', label: { en: 'A2' }, name: { en: 'Elementary', ru: 'Элементарный' } },
      { id: 'b1', label: { en: 'B1' }, name: { en: 'Intermediate', ru: 'Средний' } },
      { id: 'b2', label: { en: 'B2' }, name: { en: 'Upper-intermediate', ru: 'Выше среднего' } },
      { id: 'c1', label: { en: 'C1' }, name: { en: 'Advanced', ru: 'Продвинутый' } },
      { id: 'c2', label: { en: 'C2' }, name: { en: 'Proficient', ru: 'В совершенстве' } },
    ],
  },
];

export const sectionById = (id: string) => SECTIONS.find((s) => s.id === id);
