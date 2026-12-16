// One unit: a list of its lessons, same icons in every book. Tap a lesson to open it.
import { loadIndex, useLoad } from '../content';
import { useI18n } from '../i18n';
import { useProgress } from '../store';
import { go } from '../router';
import { Ar, Icon, KIND_ICON, TopBar } from '../components/ui';
import { KIND } from '../strings';

export function UnitPage({ id }: { id: string }) {
  const { t, tx, lang } = useI18n();
  const idx = useLoad(loadIndex, []);
  const prog = useProgress();
  if (!idx) return <div className="loading" />;
  const u = idx.units.find((x) => x.id === id);
  if (!u) return <TopBar title="?" onBack={() => go('/course')} />;
  return (
    <div>
      <TopBar
        title={`${t('book')} ${u.book} · ${t('unit')} ${u.n}`}
        onBack={() => go('/course')}
      />
      <div className="unit-head">
        <Ar big>{u.title.ar ?? ''}</Ar>
        {lang !== 'ar' && <div className="muted">{tx(u.title)}</div>}
        {!u.ready && u.pages && <p className="note">{t('pagesOnly')}</p>}
      </div>
      {u.lessons.length > 0 ? (
        <ul className="lessons">
          {u.lessons.map((l) => {
            const key = `${u.id}/${l.n}`;
            const done = prog.done[key];
            const interactive = l.steps > 0;
            return (
              <li key={l.n}>
                <button
                  className={`lesson-row ${done ? 'done' : ''}`}
                  onClick={() => go(interactive ? `/lesson/${u.id}/${l.n}` : `/pages/${u.id}/${l.n}`)}
                >
                  <span className={`kind k-${l.kind}`}>
                    <Icon name={done ? 'check' : KIND_ICON[l.kind]} />
                  </span>
                  <span className="lesson-t">
                    <span className="lesson-n">
                      {t('lesson')} {l.n} · {KIND[l.kind][lang]}
                    </span>
                    <span className="lesson-title">{tx(l.title)}</span>
                  </span>
                  <span className="muted small">{interactive ? `${l.steps}` : <Icon name="page" />}</span>
                </button>
              </li>
            );
          })}
        </ul>
      ) : (
        u.pages && (
          <button className="btn wide" onClick={() => go(`/pages/${u.id}/0`)}>
            <Icon name="page" /> {t('bookPages')}
          </button>
        )
      )}
    </div>
  );
}
