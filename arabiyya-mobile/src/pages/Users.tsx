// Users (admin) / Students (tutor): payment notices, access on/off, tutor requests and approval.
import { useEffect, useState } from 'react';
import { accessInfo, backend, DAY, useAccount, type Profile } from '../backend';
import { fmtDate, useA } from '../acc-strings';
import { useI18n } from '../i18n';
import { RoleTag } from './Account';
import { Crumbs, Panel, PillToggle, Shell } from '../components/shell';

type F = 'all' | 'paid' | 'req' | 'tutors';

export function Users() {
  const a = useA();
  const { t, lang } = useI18n();
  const { user } = useAccount();
  const [list, setList] = useState<Profile[] | null>(null);
  const [f, setF] = useState<F>('all');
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
  const filters: [F, string][] = [
    ['all', a('fAll')],
    ['paid', a('fPaid')],
    ...(admin ? ([['req', a('fRequests')], ['tutors', a('fTutors')]] as [F, string][]) : []),
  ];

  return (
    <Shell>
      <Crumbs items={[[t('home'), '/'], [a('account'), '/account'], [a(admin ? 'users' : 'students')]]} />
      <h1 className="display page-title">{a(admin ? 'users' : 'students')}</h1>
      <PillToggle dense options={filters} value={f} onChange={(v) => setF(v as F)} />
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
                <div className="btn-row">
                  {u.role === 'student' && (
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
    </Shell>
  );
}
