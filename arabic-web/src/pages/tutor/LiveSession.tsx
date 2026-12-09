// The tutor's live class: the open sub-section is broadcast to students who joined with the class code.
import { useEffect, useRef, useState } from 'react';
import { Link, useParams } from 'react-router-dom';
import { backend, type LiveClass } from '../../backend';
import { loadClass } from '../../content';
import { ClassPlayer } from '../../components/ClassPlayer';
import { openLive } from '../../live';
import { useI18n } from '../../i18n';
import { useScript } from '../../components/script';
import { useAsync } from '../useAsync';

export default function LiveSession() {
  const { id = '' } = useParams();
  const { t } = useI18n();
  const cls = useAsync(async () => (await backend.listLive()).find((l) => l.id === id) ?? null, [id]);
  const lc: LiveClass | null | undefined = cls.data;
  if (cls.loading) return <p className="state">{t('loading')}</p>;
  if (!lc) return <p className="state">404</p>;
  return <Session lc={lc} />;
}

function Session({ lc }: { lc: LiveClass }) {
  const { t, tx } = useI18n();
  const [level, unit, c] = lc.lesson.split('/');
  const content = useAsync(() => loadClass(level, Number(unit), Number(c)), [lc.lesson]);
  const { marks, translit } = useScript();
  const flags = useRef({ marks, translit });
  flags.current = { marks, translit };
  const [i, setI] = useState(0);
  const iRef = useRef(0);
  iRef.current = i;
  const path = `/${lc.lesson}`;
  const live = useRef<ReturnType<typeof openLive> | null>(null);

  useEffect(() => {
    const ch = openLive((m) => {
      // A student who just joined asks where we are.
      if (m.code === lc.code && m.type === 'hello') ch.send({ code: lc.code, type: 'state', path, i: iRef.current, ...flags.current });
    });
    live.current = ch;
    ch.send({ code: lc.code, type: 'state', path, i: 0, ...flags.current });
    return () => ch.close();
  }, [lc.code, path]);

  // The tutor's vowel-mark and transliteration switches follow to the students' screens.
  useEffect(() => {
    live.current?.send({ code: lc.code, type: 'state', path, i: iRef.current, marks, translit });
  }, [marks, translit, lc.code, path]);

  const move = (k: number) => {
    setI(k);
    live.current?.send({ code: lc.code, type: 'state', path, i: k, ...flags.current });
  };

  return (
    <>
      <h1>{lc.who} <small>{lc.date} · {lc.time}</small></h1>
      <div className="card plain session-bar">
        <div><span className="meta">{t('live.code')}</span><div className="big-code">{lc.code}</div></div>
        <div className="actions">
          <a className="btn small" href={`#/live/${lc.code}`} target="_blank" rel="noreferrer">{t('live.student')}</a>
          {lc.link ? <a className="btn small ghost" href={lc.link} target="_blank" rel="noreferrer">{t('live.open')}</a> : null}
          <Link className="btn small ghost" to="/tutor/live">←</Link>
        </div>
        <p className="note">{t('live.session.tip')}</p>
      </div>
      {content.loading ? <p className="state">{t('loading')}</p> : null}
      {content.data ? (
        <>
          <h2>{tx({ en: content.data.title.en, ru: content.data.title.ru })}</h2>
          <ClassPlayer c={content.data} index={i} onIndex={move} live />
        </>
      ) : null}
    </>
  );
}
