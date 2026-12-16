// The original book pages for a lesson (or the whole unit when lesson = 0). Pinch to zoom.
import { useEffect, useRef } from 'react';
import { loadIndex, pageUrl, useLoad } from '../content';
import { useI18n } from '../i18n';
import { go } from '../router';
import { Icon } from '../components/ui';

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
  const back = () => (history.length > 1 ? history.back() : go(`/unit/${unit}`));
  return (
    <div className="pages">
      <header className="lesson-top">
        <button className="icon-btn" onClick={back} aria-label={t('close')}>
          <Icon name="close" />
        </button>
        <div className="topbar-title">
          {t('bookPages')} · {t('unit')} {u.n}
          {lesson ? ` · ${t('lesson')} ${lesson}` : ''}
        </div>
        {l && l.steps > 0 ? (
          <button className="icon-btn" onClick={() => go(`/lesson/${unit}/${lesson}`)} aria-label={t('start')}>
            <Icon name="play" />
          </button>
        ) : (
          <span className="topbar-pad" />
        )}
      </header>
      <div className="pages-body" ref={box}>
        {available ? (
          pages.map((p) => <img key={p} id={`pg-${p}`} src={pageUrl(u.part, p)} alt={`${t('page')} ${p}`} loading="lazy" />)
        ) : (
          <div className="placeholder">{t('soon')}</div>
        )}
      </div>
    </div>
  );
}
