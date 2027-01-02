// One layout for «Слова», «Формы слова» and «Грамматика» (owner 2026-12-25): search, levels 1-4,
// then the units of the level with their numbers. Tapping a unit opens its content.
import type { ReactNode } from 'react';
import { loadIndex, useLoad } from '../content';
import { useSynced } from '../livesync';
import { inLive } from '../backend';
import { useI18n } from '../i18n';
import { Ar, Icon } from './ui';
import { PillToggle } from './shell';
import { useAccess } from '../access';
import type { UnitMeta } from '../types';

export interface UnitRow { text: ReactNode; to?: () => void; done?: boolean }

export function UnitList({ row, all, search, results }: {
  row: (u: UnitMeta) => UnitRow;
  all?: (book: number) => { title: string; text: ReactNode; to: () => void } | null;
  search?: { q: string; onChange: (q: string) => void; placeholder: string };
  results?: ReactNode; // shown instead of the units while something is typed in the search
}) {
  const { t, tx, lang } = useI18n();
  const idx = useLoad(loadIndex, []);
  const { unitOpen, known } = useAccess();
  const [book, setBook] = useSynced('gbook', () => (!inLive() && Number(sessionStorage.getItem('gbook'))) || 1);
  if (!idx) return null;
  const units = idx.units.filter((u) => u.book === book);
  const first = all?.(book);
  return (
    <>
      {search && (
        <label className="wlist-search ul-search">
          <Icon name="search" />
          <input type="search" value={search.q} onChange={(e) => search.onChange(e.target.value)} placeholder={search.placeholder} aria-label={search.placeholder} dir="auto" />
        </label>
      )}
      {results ?? (
        <>
          <div className="book-switch">
            <PillToggle
              options={idx.books.filter((b) => !b.custom).map((b) => [b.n, `${t('book')} ${b.n}`])}
              value={book}
              onChange={(v) => (setBook(v), sessionStorage.setItem('gbook', String(v)))}
            />
          </div>
          <div className="glist">
            {first && (
              <button className="grow-row ul-all" onClick={first.to}>
                <span className="g-n ul-range">{units[0].n}–{units[units.length - 1].n}</span>
                <span className="g-main">
                  <span className="g-topic">{first.title}</span>
                  <span className="g-unit">{first.text}</span>
                </span>
                <span className="g-go"><Icon name="arrow" /></span>
              </button>
            )}
            {units.map((u) => {
              const r0 = row(u);
              const shut = known && !!r0.to && !unitOpen(u.id);
              const r = shut ? { text: t('unitPaid') } as UnitRow : r0;
              return (
                <button key={u.id} className={`grow-row ${r.to ? '' : 'dim'}`} disabled={!r.to} onClick={r.to}>
                  <span className={`g-n ${r.done ? 'ok' : ''}`}>{u.n}</span>
                  <span className="g-main">
                    <span className="g-unit">
                      {t('unit')} {u.n} · <Ar>{u.title.ar ?? ''}</Ar>
                      {lang !== 'ar' && ` · ${tx(u.title)}`}
                    </span>
                    <span className="g-topic">{r.text}</span>
                  </span>
                  <span className="g-go">{shut ? <Icon name="lock" /> : r.to ? <Icon name="arrow" /> : null}</span>
                </button>
              );
            })}
          </div>
        </>
      )}
    </>
  );
}

const rules: Record<string, Intl.PluralRules> = {};
/** «1 слово, 2 слова, 5 слов» in the interface language. */
export function count(n: number, lang: string, f: Record<string, string[]>) {
  const c = (rules[lang] ??= new Intl.PluralRules(lang)).select(n);
  const w = f[lang];
  const s = lang === 'ru' ? w[c === 'one' ? 0 : c === 'few' ? 1 : 2] : lang === 'ar' ? w[c === 'few' ? 1 : c === 'many' ? 2 : 0] : w[c === 'one' ? 0 : 1];
  return `${n} ${s}`;
}
export const N_WORDS = { ru: ['слово', 'слова', 'слов'], en: ['word', 'words'], ar: ['كَلِمَةٍ', 'كَلِماتٍ', 'كَلِمَةً'] };
export const N_VERBS = { ru: ['глагол', 'глагола', 'глаголов'], en: ['verb', 'verbs'], ar: ['فِعْلٍ', 'أَفْعالٍ', 'فِعْلًا'] };
export const N_NOUNS = { ru: ['имя', 'имени', 'имён'], en: ['noun', 'nouns'], ar: ['اسْمٍ', 'أَسْماءٍ', 'اسْمًا'] };
export const N_TOPICS = { ru: ['тема', 'темы', 'тем'], en: ['topic', 'topics'], ar: ['مَوْضوعٍ', 'مَوْضوعاتٍ', 'مَوْضوعًا'] };
