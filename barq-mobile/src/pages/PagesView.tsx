// The original book pages for a lesson (or the whole unit when lesson = 0). Pinch to zoom.
import { useEffect, useRef } from 'react';
import { loadIndex, pageUrl, useLoad } from '../content';
import { useI18n } from '../i18n';
import { go } from '../router';
import { Icon } from '../components/ui';
import { Crumbs, Shell } from '../components/shell';

export function PagesView({ unit, lesson, at }: { unit: string; lesson: number; at: number }) {
  const { t } = useI18n();
  const idx = useLoad(loadIndex, []);
  const box = useRef<HTMLDivElement>(null);
  useEffect(() => {
    if (at) document.getElementById(`pg-${at}`)?.scrollIntoView();
  }, [at, idx]);
  if (!idx) return <div className="loading" />;
  const u = idx.units.find((x) => x.id === unit);
  if (!u) return null;
  const l = u.lessons.find((x) => x.n === lesson);
  let pages: number[] = l?.pages ?? [];
  if (!pages.length && u.pages) for (let p = u.pages[0]; p <= u.pages[1]; p++) pages.push(p);
  const available = idx.books.find((b) => b.n === u.book)?.parts.find((p) => p.id === u.part)?.pagesAvailable;
  return (
    <Shell>
      <Crumbs
        items={[
          [t('home'), '/'],
          [`${t('book')} ${u.book} · ${t('unit')} ${u.n}`, `/unit/${unit}`],
          [lesson ? `${t('lesson')} ${lesson}` : t('bookPages')],
        ]}
      />
      <div className="h2-row">
        <h1 className="display page-title">{t('bookPages')}</h1>
        {l && l.steps > 0 && (
          <button className="btn small" onClick={() => go(`/lesson/${unit}/${lesson}`)}>
            <Icon name="play" /> {t('start')}
          </button>
        )}
      </div>
      <div className="pages-body" ref={box}>
        {available ? (
          pages.map((p) => <img key={p} id={`pg-${p}`} src={pageUrl(u.part, p)} alt={`${t('page')} ${p}`} loading="lazy" />)
        ) : (
          <div className="placeholder">{t('soon')}</div>
        )}
      </div>
    </Shell>
  );
}
