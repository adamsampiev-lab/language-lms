// Grammar: every unit's grammar lesson, level by level.
import { loadIndex, useLoad } from '../content';
import { useI18n } from '../i18n';
import { go } from '../router';
import { useProgress } from '../store';
import { Mixed } from '../components/ui';
import { Crumbs, Footer, Shell } from '../components/shell';
import { UnitList } from '../components/UnitList';
import type { UnitMeta } from '../types';

export function Grammar() {
  const { t, tx } = useI18n();
  const idx = useLoad(loadIndex, []);
  const prog = useProgress();
  if (!idx) return <Shell>{null}</Shell>;
  const row = (u: UnitMeta) => {
    const l = u.lessons.find((x) => x.kind === 'grammar');
    const ready = !!l && l.steps > 0;
    const generic = !l?.title.ru || l.title.ru === 'Грамматика';
    return {
      text: ready && !generic ? <Mixed text={tx(l!.title).replace(/^Грамматика: |^Grammar: /, '')} /> : ready ? t('grammar') : t('soon'),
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
