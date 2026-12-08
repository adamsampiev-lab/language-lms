import { useEffect, useState } from 'react';
import { useParams } from 'react-router-dom';
import { sectionById } from '../config';
import { backend } from '../backend';
import { classId, loadClass } from '../content';
import { useI18n } from '../i18n';
import { ClassPlayer } from '../components/ClassPlayer';
import { Crumbs } from './Crumbs';
import { useAsync } from './useAsync';

export default function ClassPage() {
  const { section = '', level = '', unit = '', cls = '' } = useParams();
  const { t, tx } = useI18n();
  const cfg = sectionById(section);
  const lvl = cfg?.levels.find((l) => l.id === level);
  const id = classId(section, level, Number(unit), Number(cls));
  const data = useAsync(() => loadClass(section, level, Number(unit), Number(cls)), [section, level, unit, cls]);
  const [done, setDone] = useState(false);

  useEffect(() => {
    let live = true;
    backend.getDone().then((s) => live && setDone(s.has(id)));
    return () => { live = false; };
  }, [id]);

  if (!cfg || !lvl) return <p className="state">404</p>;
  const c = data.data;
  const toggleDone = async () => { await backend.markDone(id, !done); setDone(!done); };

  return (
    <div className="page class-page">
      <Crumbs
        items={[
          { to: `/${cfg.id}`, label: tx(cfg.title) },
          { to: `/${cfg.id}/${level}`, label: tx(lvl.label) },
          { to: `/${cfg.id}/${level}/${unit}`, label: `${unit}` },
          { label: c ? tx(c.title) : cls },
        ]}
      />
      {data.loading ? <p className="state">{t('loading')}</p> : null}
      {data.error ? <p className="state">{t('error')}</p> : null}
      {c ? (
        <>
          <h1>{tx(c.title)} <small>{c.minutes} {t('class.minutes')}</small></h1>
          <ClassPlayer key={id} c={c} done={done} onToggleDone={toggleDone} />
        </>
      ) : null}
    </div>
  );
}
