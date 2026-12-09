import { useEffect, useState } from 'react';
import { useParams } from 'react-router-dom';
import { levelById } from '../config';
import { backend } from '../backend';
import { classId, loadClass } from '../content';
import { useI18n } from '../i18n';
import { ClassPlayer } from '../components/ClassPlayer';
import { Title } from '../components/script';
import { Crumbs } from './Crumbs';
import { useAsync } from './useAsync';

export default function ClassPage() {
  const { level = '', unit = '', cls = '' } = useParams();
  const { t, tx } = useI18n();
  const lvl = levelById(level);
  const id = classId(level, Number(unit), Number(cls));
  const data = useAsync(() => loadClass(level, Number(unit), Number(cls)), [level, unit, cls]);
  const [done, setDone] = useState(false);

  useEffect(() => {
    let live = true;
    backend.getDone().then((s) => live && setDone(s.has(id)));
    return () => { live = false; };
  }, [id]);

  if (!lvl) return <p className="state">404</p>;
  const c = data.data;
  const toggleDone = async () => { await backend.markDone(id, !done); setDone(!done); };

  return (
    <div className="page class-page">
      <Crumbs
        items={[
          { to: `/${level}`, label: lvl.label },
          { to: `/${level}/${unit}`, label: `${unit}` },
          { label: c ? tx({ en: c.title.en, ru: c.title.ru, ar: c.title.ar }) : cls },
        ]}
      />
      {data.loading ? <p className="state">{t('loading')}</p> : null}
      {data.error ? <p className="state">{t('error')}</p> : null}
      {c ? (
        <>
          <h1><Title v={c.title} /> <small>{c.estimatedMinutes ?? 45} {t('class.minutes')}</small></h1>
          <ClassPlayer key={id} c={c} done={done} onToggleDone={toggleDone} />
        </>
      ) : null}
    </div>
  );
}
