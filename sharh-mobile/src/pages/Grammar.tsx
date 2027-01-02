// Grammar: every unit's grammar lesson, level by level. From Level 2 on a unit has several:
// #/grammar/b2u01 lists them.
import { loadIndex, useLoad } from '../content';
import { useI18n } from '../i18n';
import { go } from '../router';
import { useProgress } from '../store';
import { Icon, Mixed } from '../components/ui';
import { Crumbs, Footer, Shell } from '../components/shell';
import { count, N_TOPICS, UnitList } from '../components/UnitList';
import { useAccess } from '../access';
import type { LessonMeta, UnitMeta } from '../types';

export function Grammar({ id }: { id?: string }) {
  const { t, tx, lang } = useI18n();
  const idx = useLoad(loadIndex, []);
  const prog = useProgress();
  const { isOpen, known } = useAccess();
  if (!idx) return <Shell>{null}</Shell>;
  const topic = (l: LessonMeta) => <Mixed text={tx(l.title).replace(/^Грамматика: |^Grammar: /, '')} />;
  const own = (u: UnitMeta) => u.lessons.filter((x) => x.kind === 'grammar' && x.steps > 0);
  const unit = idx.units.find((u) => u.id === id);
  if (unit)
    return (
      <Shell>
        <Crumbs items={[[t('home'), '/'], [t('grammar'), '/grammar'], [`${t('unit')} ${unit.n}`]]} />
        <h1 className="display page-title">
          {unit.n}. {tx(unit.title)}
        </h1>
        <div className="glist">
          {own(unit).map((l) => (
            <button key={l.n} className="grow-row" onClick={() => go(`/lesson/${unit.id}/${l.n}`)}>
              <span className={`g-n ${prog.done[`${unit.id}/${l.n}`] ? 'ok' : ''}`}>{l.n}</span>
              <span className="g-main">
                <span className="g-unit">
                  {t('lesson')} {l.n}
                </span>
                <span className="g-topic">{topic(l)}</span>
              </span>
              <span className="g-go">
                <Icon name={known && !isOpen(unit.id, l.n) ? 'lock' : 'arrow'} />
              </span>
            </button>
          ))}
        </div>
        <Footer />
      </Shell>
    );
  const row = (u: UnitMeta) => {
    const many = own(u);
    if (many.length > 1)
      return { text: count(many.length, lang, N_TOPICS), to: () => go(`/grammar/${u.id}`), done: many.every((l) => prog.done[`${u.id}/${l.n}`]) };
    const l = u.lessons.find((x) => x.kind === 'grammar');
    const ready = !!l && l.steps > 0;
    const generic = !l?.title.ru || l.title.ru === 'Грамматика';
    return {
      text: ready && !generic ? topic(l!) : ready ? t('grammar') : t('soon'),
      to: ready ? () => go(`/lesson/${u.id}/${l!.n}`) : undefined,
      done: !!prog.done[`${u.id}/${l?.n}`],
    };
  };
  return (
    <Shell>
      <Crumbs items={[[t('home'), '/'], [t('grammar')]]} />
      <h1 className="display page-title">{t('grammar')}</h1>
      <UnitList row={row} />
      <Footer />
    </Shell>
  );
}
