// "My homework": what the tutor gave this student, with due dates. Ticks are the student's own
// homework ticks (they sync through the account), so the tutor sees them on the Students page.
import { useEffect, useState } from 'react';
import { backend, useAccount, type Assignment, type Submission } from '../backend';
import { SubItems, SubTitle } from './Inbox';
import { fmtDate, useA } from '../acc-strings';
import { useI18n } from '../i18n';
import { useProgress } from '../store';
import { useMyTasks } from '../work';
import { go, useRoute } from '../router';
import { TaskCard, taskState } from '../components/Assign';
import { Icon } from '../components/ui';
import { Crumbs, Panel, Shell } from '../components/shell';

export function Tasks() {
  const a = useA();
  const { t } = useI18n();
  const { ready, user } = useAccount();
  const prog = useProgress();
  const list = useMyTasks();
  const { lang } = useI18n();
  const [sent, setSent] = useState<Submission[]>([]);
  useEffect(() => {
    if (user)
      backend()
        .then((b) => b.listSubmissions(false))
        .then(setSent, () => {});
  }, [user?.uid]); // eslint-disable-line react-hooks/exhaustive-deps
  const { query } = useRoute();
  const replies = query.get('f') === 'replies'; // «Ответы репетитора»: only the checked works
  const ticks = (x: Assignment) => prog.hw[`${x.unit}/${x.lesson}`] ?? [];
  const sorted = [...(list ?? [])].sort((x, y) => {
    const dx = taskState(x, ticks(x)).done;
    const dy = taskState(y, ticks(y)).done;
    return Number(dx) - Number(dy) || (x.due ?? Infinity) - (y.due ?? Infinity);
  });
  return (
    <Shell>
      <Crumbs items={[[t('home'), '/'], [a('account'), '/account'], [a(replies ? 'mChecked' : 'myTasks')]]} />
      <h1 className="display page-title">{a(replies ? 'mChecked' : 'myTasks')}</h1>
      {!ready ? (
        <div className="loading" />
      ) : !user ? (
        <Panel>
          <button className="btn" onClick={() => (sessionStorage.setItem('afterAuth', '/tasks'), go('/account'))}>
            {a('signIn')}
          </button>
        </Panel>
      ) : list === null && user.role === 'student' ? (
        <div className="loading" />
      ) : replies ? (
        !sent.some((s) => s.status === 'checked') && <p className="muted">{a('noReplies')}</p>
      ) : sorted.length === 0 && sent.length > 0 ? null : sorted.length === 0 ? (
        <p className="muted">{a('noTasks')}</p>
      ) : (
        <div className="cards-col">
          {sorted.map((x) => (
            <TaskCard key={x.id} t={x} ticks={ticks(x)} onOpen={() => go(`/lesson/${x.unit}/${x.lesson}?s=${x.step}`)} />
          ))}
        </div>
      )}
      {sent.length > 0 && (
        <>
          {!replies && <h2 className="h2">{a('sentWorks')}</h2>}
          <div className="cards-col">
            {sent.filter((s) => !replies || s.status === 'checked').map((s) => (
              <Panel key={s.id} className={`stack sub-card ${s.status}`}>
                <button className="sub-open" onClick={() => go(`/lesson/${s.unit}/${s.lesson}?s=hw`)}>
                  <span className="sub-t">
                    <b>
                      <SubTitle s={s} />
                    </b>
                    <small className={s.status === 'checked' ? 'ok-text' : 'muted'}>
                      {s.status === 'checked' ? `✓ ${a('checkedBy')}` : a('waitCheck')} · {fmtDate(s.at, lang)}
                    </small>
                    {s.grade && (
                      <span className="sub-grade">
                        {a('grade')}: <b>{s.grade}</b>
                      </span>
                    )}
                    {s.comment && (
                      <span className="sub-comment" dir="auto">
                        {s.comment}
                      </span>
                    )}
                  </span>
                  <Icon name="arrow" />
                </button>
                <SubItems s={s} link />
              </Panel>
            ))}
          </div>
        </>
      )}
    </Shell>
  );
}
