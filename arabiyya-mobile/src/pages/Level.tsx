// #/level: the new student's level test; opens by itself on the way to the first lesson (level.ts).
import { useEffect, useState } from 'react';
import { backend, useAccount } from '../backend';
import { loadIndex, useLoad } from '../content';
import { levelDone } from '../level';
import { go } from '../router';
import { levelAfter } from '../signup';
import { useS } from '../signup-strings';
import { LevelOptions, TestCard } from '../components/LevelTest';
import { Panel, Shell } from '../components/shell';

export function Level() {
  const { s, level: name } = useS();
  const { ready, user } = useAccount();
  const index = useLoad(loadIndex, []);
  const [test, setTest] = useState<{ q: number; hits: number } | null>(null);
  const [done, setDone] = useState<number | null>(null);
  const [err, setErr] = useState(false);
  useEffect(() => {
    window.scrollTo(0, 0);
  }, [test === null, done]); // eslint-disable-line react-hooks/exhaustive-deps
  useEffect(() => {
    if (ready && user?.role !== 'student') go('/account', true);
  }, [ready, user?.role]);
  if (!ready || user?.role !== 'student')
    return (
      <Shell banner={false}>
        <div className="loading" />
      </Shell>
    );
  const save = async (level: number, how: 'test' | 'zero' | 'tutor') => {
    setDone(level);
    levelDone(user.uid);
    setErr(false);
    try {
      const b = await backend();
      await b.saveMyLevel(level, how);
      await b.refresh();
    } catch {
      setErr(true);
    }
  };
  // the tutor's own decision stays
  const set = user.levelHow === 'set' && done === null;
  const level = set ? user.level : done;
  if (level !== null) {
    const open = level > 1 && index?.units.some((u) => u.book === level && u.ready && !u.draft);
    const to = set && user.startAt ? `/lesson/${user.startAt}` : level === 0 ? '/lesson/b1u01/0' : level === 1 ? '/lesson/b1u01/1' : open ? `/book/${level}` : '/';
    return (
      <Shell banner={false}>
        <div className="su-narrow">
          <Panel className="stack">
            <span className="muted">{s('yourLevel')}</span>
            <h1 className="display page-title">{level < 0 ? s('known') : name(level)}</h1>
            <p>{s(level < 0 ? 'toldTutor' : level > 1 && !open ? 'levelSoon' : 'levelOk')}</p>
            {err && <p className="form-err">{s('levelErr')}</p>}
            <button className="btn block" onClick={() => go(to, true)}>
              {s('toLessons')}
            </button>
          </Panel>
        </div>
      </Shell>
    );
  }
  return (
    <Shell banner={false}>
      <div className="su-narrow">
        {test ? (
          <TestCard
            key={test.q}
            q={test.q}
            onSkip={() => setTest(null)}
            onAnswer={(right) => {
              const hits = test.hits + (right ? 1 : 0);
              const l = levelAfter(test.q, hits);
              if (l >= 0) void save(l, 'test');
              else setTest({ q: test.q + 1, hits: test.q % 2 ? 0 : hits });
            }}
          />
        ) : (
          <>
            <h1 className="display page-title">{s('levelQ')}</h1>
            <p className="su-lead">{s('levelWhy')}</p>
            <LevelOptions onZero={() => void save(0, 'zero')} onKnown={() => void save(-1, 'tutor')} onTest={() => setTest({ q: 0, hits: 0 })} />
          </>
        )}
      </div>
    </Shell>
  );
}
