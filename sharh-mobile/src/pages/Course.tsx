// One book: its units as cards (eyebrow, Arabic title, translation, lessons link).
import { counted, loadIndex, useLoad } from '../content';
import { useI18n } from '../i18n';
import { useProgress } from '../store';
import { go } from '../router';
import { count } from '../plural';
import { useAccess } from '../access';
import { Ar, Icon } from '../components/ui';
import { Crumbs, Eyebrow, Footer, Panel, PillToggle, Shell } from '../components/shell';

export function BookPage({ n }: { n: number }) {
  const { t, tx, lang } = useI18n();
  const idx = useLoad(loadIndex, []);
  const prog = useProgress();
  const { unitOpen, known } = useAccess();
  if (!idx) return <Shell>{null}</Shell>;
  const b = idx.books.find((x) => x.n === n) ?? idx.books[0];
  sessionStorage.setItem('book', String(b.n));
  const units = idx.units.filter((u) => u.book === b.n);
  const closed = (u: (typeof units)[number]) => known && u.ready && !unitOpen(u.id);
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
          const done = counted(u.lessons).filter((l) => prog.done[`${u.id}/${l.n}`]).length;
          return (
            <Panel key={u.id} className={`unit-card ${u.ready ? '' : 'dim'}`} onClick={() => go(`/unit/${u.id}`)}>
              <Eyebrow>
                {t('book')} {u.book} · {t('unit')} {u.n}
                {closed(u) && (<span className="lock-tag" title={t('unitPaid')} aria-label={t('unitPaid')}><Icon name="lock" /></span>)}
              </Eyebrow>
              <Ar className="card-ar">{u.title.ar ?? ''}</Ar>
              {lang !== 'ar' && <span className="card-sub">{tx(u.title)}</span>}
              <span className="card-go">
                {u.ready ? (
                  <>
                    {count(counted(u.lessons).length, 'lesson', lang)}
                    {done > 0 && ` · ${done}/${counted(u.lessons).length} ${t('doneShort').toLowerCase()}`} <Icon name="arrow" />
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

