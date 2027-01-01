// One unit: header, then numbered lesson cards with tags and "Open →".
import { lessonNo } from '../custom';
import { loadIndex, useLessonLabel, useLoad } from '../content';
import { useI18n } from '../i18n';
import { useProgress } from '../store';
import { go } from '../router';
import { Ar, Icon, KIND_ICON } from '../components/ui';
import { Crumbs, Eyebrow, Footer, Panel, Shell, Tag } from '../components/shell';
import { KIND } from '../strings';
import { useHwLocks, type Before } from '../homework';
import { useOpen, useOpenReady } from '../access';
import { NotFound } from '../components/NotFound';

export function UnitPage({ id }: { id: string }) {
  const { t, tx, lang } = useI18n();
  const idx = useLoad(loadIndex, []);
  const prog = useProgress();
  const locks = useHwLocks(id);
  const isOpen = useOpen();
  const known = useOpenReady();
  if (!idx) return <Shell>{null}</Shell>;
  const u = idx.units.find((x) => x.id === id);
  if (!u) return <NotFound what="unit" />;
  return (
    <Shell>
      <Crumbs items={[[t('home'), '/'], [`${t('book')} ${u.book}`, `/book/${u.book}`], [`${t('unit')} ${u.n}`]]} />
      <Eyebrow>
        {t('book')} {u.book} · {t('unit')} {u.n}
      </Eyebrow>
      <Ar className="unit-title">{u.title.ar ?? ''}</Ar>
      {lang !== 'ar' && <div className="subtitle">{tx(u.title)}</div>}

      {u.lessons.length > 0 ? (
        <>
          <h2 className="h2">{t('lessons')}</h2>
          <div className="cards-col">
            {u.lessons.map((l, _, all) => {
              const next = all.find((x) => x.steps > 0 && (x.n > 0 || !all.some((y) => prog.done[`${u.id}/${y.n}`])) && !prog.done[`${u.id}/${x.n}`] && !locks?.[x.n] && isOpen(u.id, x.n)); // where to go on
              const done = prog.done[`${u.id}/${l.n}`];
              const interactive = l.steps > 0;
              const lock = locks?.[l.n];
              const paid = known && l.steps > 0 && !isOpen(u.id, l.n);
              return (
                <Panel
                  key={l.n}
                  className={`lesson-card ${done ? 'is-done' : ''} ${lock || paid ? 'is-locked' : ''}`}
                  onClick={() => interactive && go(`/lesson/${u.id}/${l.n}`)}
                >
                  <span className={`lesson-num ${done ? 'ok' : l === next ? 'cur' : ''}`} title={done ? t('doneShort') : undefined}>{(!done && lock) || paid ? <Icon name="lock" /> : lessonNo(l.n, u.lessons)}</span>
                  <span className="lesson-main">
                    <span className="lesson-title">{tx(l.title) || KIND[l.kind][lang]}</span>
                    <span className="tags">
                      <Tag>
                        <Icon name={KIND_ICON[l.kind]} /> {KIND[l.kind][lang]}
                      </Tag>
                      {interactive && (
                        <Tag>
                          {l.steps} {t('steps')}
                          {l.mins ? ` · ≈ ${l.mins} ${t('min')}` : ''}
                        </Tag>
                      )}
                    </span>
                    <span className="card-go">
                      {paid ? <span className="muted">{t('unitPaid')}</span> : lock ? <LockNote b={lock} /> : interactive ? (<>{t('open')} <Icon name="arrow" /></>) : <span className="muted">{t('soon')}</span>}
                    </span>
                  </span>
                </Panel>
              );
            })}
          </div>
        </>
      ) : (
<p className="lead">{t('soon')}</p>
      )}
      <Footer />
    </Shell>
  );
}

/** "First do the homework of lesson 5" under a closed lesson. */
function LockNote({ b }: { b: Before }) {
  const { t } = useI18n();
  return <span className="muted">{t('hwFirstOf').replace('{x}', useLessonLabel(b.unit, b.n))}</span>;
}
