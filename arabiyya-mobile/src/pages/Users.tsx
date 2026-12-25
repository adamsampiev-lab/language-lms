// Users (admin) / Students (tutor): payment notices, access on/off, tutor requests and approval.
import { useEffect, useState, type ReactNode } from 'react';
import { accessInfo, backend, DAY, useAccount, type Assignment, type Profile, type Submission } from '../backend';
import type { Progress } from '../store';
import { TaskCard } from '../components/Assign';
import { SubTitle } from './Inbox';
import { loadIndex, useLoad } from '../content';
import { fmtDate, useA } from '../acc-strings';
import { useI18n } from '../i18n';
import { RoleTag } from './Account';
import { Crumbs, Panel, PillToggle, Shell } from '../components/shell';
import { GroupsPanel, InviteBox } from '../components/Groups';

type F = 'all' | 'paid' | 'req' | 'tutors' | 'groups';

export function Users() {
  const a = useA();
  const { t, lang } = useI18n();
  const { user } = useAccount();
  const [list, setList] = useState<Profile[] | null>(null);
  const [f, setF] = useState<F>(() => (sessionStorage.getItem('yusr.ufilter') as F) || 'all');
  useEffect(() => sessionStorage.removeItem('yusr.ufilter'), []);
  const [q, setQ] = useState('');
  const admin = user?.role === 'admin';
  const staff = user && user.role !== 'student';
  const reload = () => backend().then((b) => b.listUsers().then(setList, () => setList([])));
  useEffect(() => {
    if (staff) reload();
  }, [staff]);

  if (!staff)
    return (
      <Shell>
        <h1 className="display page-title">{a('users')}</h1>
        <p className="muted">{a('onlyStaff')}</p>
      </Shell>
    );

  const act = async (fn: (b: Awaited<ReturnType<typeof backend>>) => Promise<void>) => {
    await fn(await backend());
    reload();
  };
  const shown = (list ?? [])
    .filter((u) => (admin ? true : u.role === 'student'))
    .filter((u) => (f === 'paid' ? !!u.paid : f === 'req' ? u.tutorRequest && u.role === 'student' : f === 'tutors' ? u.role !== 'student' : true))
    .filter((u) => !q || (u.name + ' ' + u.email).toLowerCase().includes(q.toLowerCase()))
    .sort((x, y) => Number(!!y.paid) - Number(!!x.paid) || Number(y.tutorRequest) - Number(x.tutorRequest) || y.createdAt - x.createdAt);
  const nReq = (list ?? []).filter((u) => u.tutorRequest && u.role === 'student').length;
  const nPaid = (list ?? []).filter((u) => !!u.paid).length;
  const badge = (n: number) => (n > 0 ? <span className="count-badge">{n}</span> : null);
  const filters: [F, ReactNode][] = [
    ['all', a('fAll')],
    ['paid', <>{a('fPaid')} {badge(nPaid)}</>],
    ['groups', a('groups')],
    ...(admin ? ([['req', <>{a('fRequests')} {badge(nReq)}</>], ['tutors', a('fTutors')]] as [F, ReactNode][]) : []),
  ];

  return (
    <Shell>
      <Crumbs items={[[t('home'), '/'], [a('account'), '/account'], [a(admin ? 'users' : 'students')]]} />
      <h1 className="display page-title">{a(admin ? 'users' : 'students')}</h1>
      <InviteBox />
      <PillToggle dense options={filters} value={f} onChange={(v) => setF(v as F)} />
      {f === 'groups' ? (
        <GroupsPanel students={(list ?? []).filter((u) => u.role === 'student' && (admin ? true : u.tutorUid === user?.uid))} onChanged={reload} />
      ) : (
      <>
      <input className="search" placeholder="🔍" value={q} onChange={(e) => setQ(e.target.value)} />
      {list === null ? (
        <div className="loading" />
      ) : shown.length === 0 ? (
        <p className="muted">{a('nobody')}</p>
      ) : (
        <div className="user-list">
          {shown.map((u) => {
            const acc = accessInfo(u);
            const base = Math.max(Date.now(), u.accessUntil ?? 0);
            return (
              <Panel key={u.uid} className="user-card">
                <div className="profile-head">
                  <span className="avatar">{(u.name || u.email).slice(0, 1).toUpperCase()}</span>
                  <div className="profile-t">
                    <strong>{u.name}</strong>
                    <span className="muted small" dir="ltr">
                      {u.email}
                    </span>
                  </div>
                  <RoleTag p={u} />
                </div>
                <div className="user-meta muted small">
                  {a('joined')} {fmtDate(u.createdAt, lang)}
                  {u.role === 'student' && (
                    <>
                      {' · '}
                      <span className={acc.has ? 'ok-text' : 'bad-text'}>
                        {acc.has ? `${a(acc.trial ? 'trialUntil' : 'paidUntil')} ${fmtDate(acc.until, lang)}` : a('noAccess')}
                      </span>
                    </>
                  )}
                </div>
                {u.paid && (
                  <p className="form-ok">
                    {a('iPaid')} · {fmtDate(u.paid.at, lang)}
                    {u.paid.note && ` · ${u.paid.note}`}
                  </p>
                )}
                {u.tutorRequest && u.role === 'student' && <p className="form-ok">{a('tutorPending')}</p>}
                {u.role === 'student' && <StudentProgress uid={u.uid} />}
                <div className="btn-row">
                  {u.role === 'student' && (admin || u.tutorUid === user?.uid) && (
                    <>
                      <button className="btn small" onClick={() => act((b) => b.setAccess(u.uid, base + 30 * DAY))}>
                        {a('plusMonth')}
                      </button>
                      {u.accessUntil && (
                        <button className="btn small ghost" onClick={() => act((b) => b.setAccess(u.uid, null))}>
                          {a('accessOff')}
                        </button>
                      )}
                    </>
                  )}
                  {admin && u.role === 'student' && (
                    <button className="btn small ghost" onClick={() => act((b) => b.setTutor(u.uid, true))}>
                      {a('approveTutor')}
                    </button>
                  )}
                  {admin && u.tutorRequest && u.role === 'student' && (
                    <button className="btn small text" onClick={() => act((b) => b.setTutor(u.uid, false))}>
                      {a('decline')}
                    </button>
                  )}
                  {admin && u.role === 'student' && (
                    <select className="tutor-pick" value={u.tutorUid ?? ''} onChange={(e) => act((b) => b.setStudentTutor(u.uid, e.target.value || null))} aria-label={a('myTutor')}>
                      <option value="">{a('noTutorSet')}</option>
                      {(list ?? [])
                        .filter((x) => x.role !== 'student')
                        .map((x) => (
                          <option key={x.uid} value={x.uid}>
                            {a('myTutor')}: {x.name}
                          </option>
                        ))}
                    </select>
                  )}
                  {admin && u.role === 'tutor' && (
                    <button className="btn small ghost danger" onClick={() => act((b) => b.setTutor(u.uid, false))}>
                      {a('removeTutor')}
                    </button>
                  )}
                </div>
              </Panel>
            );
          })}
        </div>
      )}
      </>
      )}
    </Shell>
  );
}

/** A student's progress and the homework given to them (ticks come from their own progress). */
function StudentProgress({ uid }: { uid: string }) {
  const a = useA();
  const { t, lang } = useI18n();
  const idx = useLoad(loadIndex, []);
  const [open, setOpen] = useState(false);
  const [p, setP] = useState<Partial<Progress> | null | undefined>(undefined);
  const [tasks, setTasks] = useState<Assignment[] | null>(null);
  const [subs, setSubs] = useState<Submission[]>([]);
  const load = async () => {
    const b = await backend();
    const [pp, tt, ss] = await Promise.all([b.progressOf(uid).catch(() => null), b.listAssignments(uid).catch(() => []), b.submissionsOf(uid).catch(() => [])]);
    setP(pp);
    setTasks(tt.sort((x, y) => y.createdAt - x.createdAt));
    setSubs(ss);
  };
  useEffect(() => {
    if (open) load();
  }, [open]); // eslint-disable-line react-hooks/exhaustive-deps
  if (!open)
    return (
      <button className="btn small ghost" onClick={() => setOpen(true)}>
        {a('progress')}
      </button>
    );
  if (p === undefined) return <div className="loading" />;
  const done = Object.keys(p?.done ?? {}).length;
  const last = p?.last;
  return (
    <div className="st-progress stack">
      <strong>{a('progress')}</strong>
      {!p ? (
        <span className="muted small">{a('noProgress')}</span>
      ) : (
        <span className="small">
          {a('lessonsDone')}: <b>{done}</b>
          {last && (
            <>
              {' · '}
              {a('lastLesson')}: <a href={`#/lesson/${last.unit}/${last.lesson}`}>{(() => {
                  const m = idx?.units.find((x) => x.id === last.unit);
                  return m ? `${t('book')} ${m.book} · ${t('unit')} ${m.n} · ${t('lesson')} ${last.lesson}` : `${t('lesson')} ${last.lesson}`;
                })()}</a>
              {last.at ? ` · ${fmtDate(last.at, lang)}` : ''}
            </>
          )}
        </span>
      )}
      {subs.length > 0 && (
        <div className="st-subs">
          <span className="eyebrow">{a('sentWorks')}</span>
          <ul className="st-sub-list">
            {subs.map((x) => (
              <li key={x.id} className="st-sub">
                <span className="st-sub-t">
                  <SubTitle s={x} />
                  <small className="muted">
                    {fmtDate(x.at, lang)} · {x.items.filter((i) => i.done).length}/{x.items.length}
                    {x.items.length > 0 && x.items.every((i) => i.done) && ' ✓'}
                  </small>
                </span>
                <span className={`st-tag ${x.status === 'checked' ? 'on' : ''}`}>{a(x.status === 'checked' ? 'inboxChecked' : 'inboxNew')}</span>
                <a className="btn small ghost" href={`#/inbox?open=${x.id}&f=${x.status}`}>
                  {a('openWork')}
                </a>
              </li>
            ))}
          </ul>
        </div>
      )}
      {(tasks ?? []).map((x) => (
        <TaskCard
          key={x.id}
          t={x}
          showStudent
          ticks={p?.hw?.[`${x.unit}/${x.lesson}`] ?? []}
          onRemove={async () => {
            await (await backend()).deleteAssignment(x.id);
            load();
          }}
        />
      ))}
    </div>
  );
}
