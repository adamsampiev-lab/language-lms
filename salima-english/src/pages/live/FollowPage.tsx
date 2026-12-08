// Student side of a live class: follows the teacher's screen (or browses freely if they choose).
import { useEffect, useState } from 'react';
import { useParams } from 'react-router-dom';
import { loadClass } from '../../content';
import { ClassPlayer } from '../../components/ClassPlayer';
import { openLive } from '../../live';
import { useI18n } from '../../i18n';
import type { ClassContent } from '../../types';

export default function FollowPage() {
  const { code = '' } = useParams();
  const { t, tx } = useI18n();
  const [state, setState] = useState<{ path: string; i: number } | null>(null);
  const [content, setContent] = useState<ClassContent | null>(null);
  const [follow, setFollow] = useState(true);
  const [own, setOwn] = useState(0);

  useEffect(() => {
    const ch = openLive((m) => {
      if (m.code === code && m.type === 'state') setState({ path: m.path, i: m.i });
    });
    ch.send({ code, type: 'hello' });
    return () => ch.close();
  }, [code]);

  useEffect(() => {
    if (!state) return;
    const [section, level, unit, cls] = state.path.split('/').filter(Boolean);
    loadClass(section, level, Number(unit), Number(cls)).then(setContent);
  }, [state?.path]); // eslint-disable-line react-hooks/exhaustive-deps

  return (
    <div className="page">
      <div className="demo-banner follow">
        <strong>{t('live.code')}: {code}</strong> · {follow ? t('live.following') : ''}
        {state ? (
          <button className="btn small ghost" onClick={() => { setOwn(state.i); setFollow(!follow); }}>
            {follow ? t('live.browse') : t('live.follow')}
          </button>
        ) : null}
      </div>
      {!state || !content ? <p className="state">{t('live.waiting')}</p> : (
        <>
          <h1>{tx(content.title)}</h1>
          <ClassPlayer c={content} index={follow ? state.i : own} onIndex={follow ? undefined : setOwn} locked={follow} />
        </>
      )}
    </div>
  );
}
