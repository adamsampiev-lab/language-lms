// One unit: header, then numbered lesson cards with tags and "Open →".
import { loadIndex, useLoad } from '../content';
import { useI18n } from '../i18n';
import { useProgress } from '../store';
import { go } from '../router';
import { Ar, Icon, KIND_ICON } from '../components/ui';
import { Crumbs, Eyebrow, Footer, Panel, Shell, Tag } from '../components/shell';
import { KIND } from '../strings';

export function UnitPage({ id }: { id: string }) {
  const { t, tx, lang } = useI18n();
  const idx = useLoad(loadIndex, []);
  const prog = useProgress();
  if (!idx) return <Shell>{null}</Shell>;
  const u = idx.units.find((x) => x.id === id);
  if (!u) return <Shell>?</Shell>;
  return (
    <Shell>
      <Crumbs items={[[t('home'), '/'], [`${t('book')} ${u.book}`, `/book/${u.book}`], [`${t('unit')} ${u.n}`]]} />
      <Eyebrow>
        {t('book')} {u.book} · {t('unit')} {u.n}
      </Eyebrow>
      <Ar className="unit-title">{u.title.ar ?? ''}</Ar>
      {lang !== 'ar' && <div className="subtitle">{tx(u.title)}</div>}
      {!u.ready && u.pages && <p className="lead">{t('pagesOnly')}</p>}

      {u.lessons.length > 0 ? (
        <>
          <h2 className="h2">{t('lessons')}</h2>
          <div className="cards-col">
            {u.lessons.map((l) => {
              const done = prog.done[`${u.id}/${l.n}`];
              const interactive = l.steps > 0;
              return (
                <Panel
                  key={l.n}
                  className={`lesson-card ${done ? 'is-done' : ''}`}
                  onClick={() => go(interactive ? `/lesson/${u.id}/${l.n}` : `/pages/${u.id}/${l.n}`)}
                >
                  <span className="lesson-num">{done ? <Icon name="check" /> : l.n}</span>
                  <span className="lesson-main">
                    <span className="lesson-title">{tx(l.title) || KIND[l.kind][lang]}</span>
                    <span className="tags">
                      <Tag>
                        <Icon name={KIND_ICON[l.kind]} /> {KIND[l.kind][lang]}
                      </Tag>
                      {interactive && (
                        <Tag>
                          {l.steps} {t('steps')}
                        </Tag>
                      )}
                      {l.pages.length > 0 && u.part === 'b1a' && (
                        <Tag>
                          {t('page')} {l.pages[0] - 22}
                          {l.pages.length > 1 ? `–${l.pages[l.pages.length - 1] - 22}` : ''}
                        </Tag>
                      )}
                    </span>
                    <span className="card-go">
                      {interactive ? t('open') : t('bookPages')} <Icon name="arrow" />
                    </span>
                  </span>
                </Panel>
              );
            })}
          </div>
        </>
      ) : (
        u.pages && (
          <button className="btn" onClick={() => go(`/pages/${u.id}/0`)}>
            <Icon name="page" /> {t('bookPages')}
          </button>
        )
      )}
      <Footer />
    </Shell>
  );
}
