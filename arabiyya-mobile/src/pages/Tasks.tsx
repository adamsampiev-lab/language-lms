// "My homework": what the tutor gave this student, with due dates. Ticks are the student's own
// homework ticks (they sync through the account), so the tutor sees them on the Students page.
import { useEffect, useState } from 'react';
import { backend, useAccount, type Assignment } from '../backend';
import { useA } from '../acc-strings';
import { useI18n } from '../i18n';
import { useProgress } from '../store';
import { go } from '../router';
import { TaskCard, taskState } from '../components/Assign';
import { Crumbs, Panel, Shell } from '../components/shell';

export function useMyTasks() {
  const { user } = useAccount();
  const [list, setList] = useState<Assignment[] | null>(null);
  useEffect(() => {
    if (!user) return setList(null);
    backend()
      .then((b) => b.listAssignments(user.uid))
      .then(setList, () => setList([]));
  }, [user?.uid]); // eslint-disable-line react-hooks/exhaustive-deps
  return list;
}

export function Tasks() {
  const a = useA();
  const { t } = useI18n();
  const { ready, user } = useAccount();
  const prog = useProgress();
  const list = useMyTasks();
  const ticks = (x: Assignment) => prog.hw[`${x.unit}/${x.lesson}`] ?? [];
  const sorted = [...(list ?? [])].sort((x, y) => {
    const dx = taskState(x, ticks(x)).done;
    const dy = taskState(y, ticks(y)).done;
    return Number(dx) - Number(dy) || (x.due ?? Infinity) - (y.due ?? Infinity);
  });
  return (
    <Shell>
      <Crumbs items={[[t('home'), '/'], [a('myTasks')]]} />
      <h1 className="display page-title">{a('myTasks')}</h1>
      {!ready ? (
        <div className="loading" />
      ) : !user ? (
        <Panel>
          <button className="btn" onClick={() => (sessionStorage.setItem('afterAuth', '/tasks'), go('/account'))}>
            {a('signIn')}
          </button>
        </Panel>
      ) : list === null ? (
        <div className="loading" />
      ) : sorted.length === 0 ? (
        <p className="muted">{a('noTasks')}</p>
      ) : (
        <div className="cards-col">
          {sorted.map((x) => (
            <TaskCard key={x.id} t={x} ticks={ticks(x)} onOpen={() => go(`/lesson/${x.unit}/${x.lesson}?s=${x.step}`)} />
          ))}
        </div>
      )}
    </Shell>
  );
}
