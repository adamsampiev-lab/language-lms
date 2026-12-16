// One book: its units as cards (eyebrow, Arabic title, translation, lessons link).
import { loadIndex, useLoad } from '../content';
import { useI18n } from '../i18n';
import { useProgress } from '../store';
import { go } from '../router';
import { Ar, Icon } from '../components/ui';
import { Crumbs, Eyebrow, Footer, Panel, PillToggle, Shell } from '../components/shell';

export function BookPage({ n }: { n: number }) {
  const { t, tx, lang } = useI18n();
  const idx = useLoad(loadIndex, []);
  const prog = useProgress();
  if (!idx) return <Shell>{null}</Shell>;
  const b = idx.books.find((x) => x.n === n) ?? idx.books[0];
  sessionStorage.setItem('book', String(b.n));
  const units = idx.units.filter((u) => u.book === b.n);
  return (
    <Shell>
      <Crumbs items={[[t('home'), '/'], [`${t('book')} ${b.n}`]]} />
      <h1 className="display page-title">
        {t('book')} {b.n} · {tx(b.level)}
      </h1>
      <div className="book-switch">
        <PillToggle options={idx.books.map((x) => [x.n, String(x.n)])} value={b.n} onChange={(v) => go(`/book/${v}`, true)} />
      </div>
      <div className="cards-col">
        {units.map((u) => {
          const done = u.lessons.filter((l) => prog.done[`${u.id}/${l.n}`]).length;
          const open = u.ready || !!u.pages;
          return (
            <Panel key={u.id} className={`unit-card ${open ? '' : 'dim'}`} onClick={() => go(`/unit/${u.id}`)}>
              <Eyebrow>
                {t('book')} {u.book} · {t('unit')} {u.n}
              </Eyebrow>
              <Ar className="card-ar">{u.title.ar ?? ''}</Ar>
              {lang !== 'ar' && <span className="card-sub">{tx(u.title)}</span>}
              <span className="card-go">
                {u.ready ? (
                  <>
                    {u.lessons.length} {t('lessons').toLowerCase()}
                    {done > 0 && ` · ${done}/${u.lessons.length} ${t('doneShort').toLowerCase()}`} <Icon name="arrow" />
                  </>
                ) : u.pages ? (
                  <>
                    {t('bookPages')} <Icon name="arrow" />
                  </>
                ) : (
                  <span className="muted">{t('soon')}</span>
                )}
              </span>
            </Panel>
          );
        })}
      </div>
      <Footer />
    </Shell>
  );
}
