// «Пользователи» (admin, co-admin): everyone, roles, payments, the access rule.
// «Ученики» (tutor, admin): own students, groups and invitations.
import { ADD_FROM, lessonNo } from '../custom';
import { useEffect, useState, type ReactNode } from 'react';
import { accessInfo, backend, FOREVER, isBoss, useAccount, type Assignment, type Profile, type Submission } from '../backend';
import type { Progress } from '../store';
import { TaskCard } from '../components/Assign';
import { SubTitle } from './Inbox';
import { counted, loadIndex, useLoad } from '../content';
import { fmtDate, useA } from '../acc-strings';
import { useI18n } from '../i18n';
import { hwDone } from '../homework';
import { RoleTag } from './Account';
import { Crumbs, Panel, PillToggle, Shell } from '../components/shell';
import { Icon } from '../components/ui';
import { GroupsPanel, InviteBox } from '../components/Groups';
import { PayBox, useAccessText } from '../components/Pay';
import { AccessRule, useWhere } from '../components/AccessRule';
import { StartPick } from '../components/LevelTest';
import { useS } from '../signup-strings';
import { cancelLessonsWith } from '../classes';

type F = 'all' | 'tutors' | 'groups';

/** own = «Ученики»: a tutor's (or the admin's) own students, groups and invitations. */
export function Users({ own }: { own?: boolean }) {
  const a = useA();
  const { t, lang } = useI18n();
  const { user } = useAccount();
  const [list, setList] = useState<Profile[] | null>(null);
  const [f, setF] = useState<F>('all');
  const [q, setQ] = useState('');
  const accText = useAccessText();
  const { level: levelName } = useS();
  const [open, setOpen] = useState<string[]>([]); // cards are folded until their name is pressed
  const admin = isBoss(user) && !own; // the list of everyone
  const appoints = user?.role === 'admin' && !own; // roles: only the admin
  const staff = user && user.role !== 'student';
  const reload = () => backend().then((b) => b.listUsers(admin).then(setList, () => setList([])));
  useEffect(() => {
    if (staff) reload();
  }, [staff]);

  if (!staff || (!own && !admin))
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
    .filter((u) => (admin ? true : u.role === 'student' && u.tutorUid === user?.uid))
    .filter((u) => (f === 'tutors' ? u.role !== 'student' : true))
    .filter((u) => !q || (u.name + ' ' + u.email).toLowerCase().includes(q.toLowerCase()))
    .sort((x, y) => Number(y.tutorRequest) - Number(x.tutorRequest) || y.createdAt - x.createdAt);
  const filters: [F, ReactNode][] = [
    ['all', a('fAll')],
    ...(admin ? [] : ([['groups', a('groups')]] as [F, ReactNode][])),
    ...(admin ? ([['tutors', a('fTutors')]] as [F, ReactNode][]) : []),
  ];

  return (
    <Shell>
      <Crumbs items={[[t('home'), '/'], [a('account'), '/account'], [a(admin ? 'users' : 'students')]]} />
      <h1 className="display page-title">{a(admin ? 'users' : 'students')}</h1>
      {!admin && <InviteBox />}
      {admin && list && <AccessRule students={list.filter((u) => u.role === 'student')} admin={appoints} />}
      <PillToggle dense options={filters} value={f} onChange={(v) => setF(v as F)} />
      {f === 'groups' ? (
        <GroupsPanel students={(list ?? []).filter((u) => u.role === 'student' && u.tutorUid === user?.uid)} onChanged={reload} />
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
            const on = open.includes(u.uid);
            return (
              <Panel key={u.uid} className={`user-card fold ${on ? 'on' : ''}`}>
                <button className="user-head" aria-expanded={on} onClick={() => setOpen(on ? open.filter((x) => x !== u.uid) : [...open, u.uid])}>
                  <span className="avatar">{(u.name || u.email).slice(0, 1).toUpperCase()}</span>
                  <span className="user-t">
                    <strong>{u.name || u.email}</strong>
                    {u.role === 'student' && (
                      <small className={acc.free ? 'acc-free' : acc.trial ? 'acc-trial' : acc.has ? 'ok-text' : 'bad-text'}>
                        {acc.has ? accText(acc) : a('noAccess')}
                        {acc.free && acc.until >= FOREVER && `, ${a('freeForever')}`}
                      </small>
                    )}
                  </span>
                  {u.role === 'student' && u.levelHow && <span className="badge lvl-badge">{levelName(u.level ?? -1)}</span>}
                  <RoleTag p={u} />
                  <Icon name="arrow" />
                </button>
                {on && (
                <>
                <span className="muted small user-mail" dir="ltr">{u.email}</span>
                <div className="user-meta muted small">
                  {a('joined')} {fmtDate(u.createdAt, lang)}
                </div>
                {appoints && u.tutorRequest && u.role === 'student' && <p className="pend-box">{a('tutorAsked')}</p>}
                {u.role === 'student' && <LevelBox u={u} onChanged={reload} />}
                {u.role === 'student' && u.tutorUid && (admin || u.tutorUid === user?.uid) && <HwSwitch u={u} onChanged={reload} />}
                {u.role === 'student' && <PayBox u={u} onChanged={reload} />}
                {u.role === 'student' && <OpenTo u={u} onChanged={reload} />}
                {u.role === 'student' && <StudentProgress uid={u.uid} />}
                <div className="btn-row">
                  {appoints && u.role === 'student' && (
                    <button className="btn small ghost" onClick={() => act((b) => b.setTutor(u.uid, true))}>
                      {a('approveTutor')}
                    </button>
                  )}
                  {appoints && u.tutorRequest && u.role === 'student' && (
                    <button className="btn small text" onClick={() => act((b) => b.setTutor(u.uid, false))}>
                      {a('decline')}
                    </button>
                  )}
                  {admin && u.role === 'student' && (
                    <select className="tutor-pick" value={u.tutorUid ?? ''} onChange={(e) => {
                        const to = e.target.value || null; // read now: by the time the backend answers React has put the old choice back
                        void act((b) => b.setStudentTutor(u.uid, to));
                      }} aria-label={a('itsTutor')}>
                      <option value="">{a('noTutorSet')}</option>
                      {(list ?? [])
                        .filter((x) => x.role !== 'student')
                        .map((x) => (
                          <option key={x.uid} value={x.uid}>
                            {a('itsTutor')}: {x.name}
                          </option>
                        ))}
                    </select>
                  )}
                  {u.role === 'student' && <CancelLessons uid={u.uid} me={user!} />}
                  {appoints && u.role === 'student' && <DeleteUser u={u} me={user!} onDone={reload} />}
                  {appoints && u.role === 'tutor' && (
                    <button className="btn small ghost" onClick={() => act((b) => b.setCoAdmin(u.uid, !u.co))}>
                      {a(u.co ? 'removeCo' : 'makeCo')}
                    </button>
                  )}
                  {appoints && u.role === 'tutor' && (
                    <button className="btn small ghost danger" onClick={() => act((b) => b.setTutor(u.uid, false))}>
                      {a('removeTutor')}
                    </button>
                  )}
                </div>
                </>
                )}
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

/** The level found by the test (or set here) and the lesson the student begins with. */
function LevelBox({ u, onChanged }: { u: Profile; onChanged: () => void }) {
  const a = useA();
  const { s, lang, level } = useS();
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState(false);
  const set = async (n: number, startAt: string) => {
    setBusy(true);
    setErr(false);
    try {
      await (await backend()).setLevel(u.uid, n, startAt);
      onChanged();
    } catch {
      setErr(true);
    }
    setBusy(false);
  };
  const how = ({ test: 'cTest', zero: 'cZero', tutor: 'cTutor', set: 'cSet' } as const)[u.levelHow || 'set'];
  return (
    <div className="stack lvl-box">
      <span>
        <b>{s('setLevel')}</b>{' '}
        <span className="muted small">
          {u.levelHow ? s(how) : s('cNone')}
          {u.levelAt ? `, ${fmtDate(u.levelAt, lang)}` : ''}
        </span>
      </span>
      <div className="su-acts">
        {[0, 1, 2, 3, 4].map((n) => (
          <button key={n} className={`btn small ${u.level === n ? '' : 'ghost'}`} aria-pressed={u.level === n} disabled={busy} onClick={() => void set(n, '')}>
            {level(n)}
          </button>
        ))}
      </div>
      {u.level !== null && <StartPick level={u.level} value={u.startAt} disabled={busy} hint="startHome" onPick={(x) => void set(u.level!, x)} />}
      {err && <p className="form-err">{a('errUnknown')}</p>}
    </div>
  );
}

/** One boundary per student: without payment every lesson up to it is open. */
function OpenTo({ u, onChanged }: { u: Profile; onChanged: () => void }) {
  const a = useA();
  const { t } = useI18n();
  const idx = useLoad(loadIndex, []);
  const where = useWhere();
  const [busy, setBusy] = useState(false);
  const units = (idx?.units ?? []).filter((x) => x.ready && !x.draft && /^b\d+[ux]\d+$/.test(x.id));
  const [unit = '', n = ''] = u.openTo.split('/');
  const cur = units.find((x) => x.id === unit);
  const set = async (w: string) => {
    setBusy(true);
    await (await backend()).setOpenTo(u.uid, w).catch(() => {});
    setBusy(false);
    onChanged();
  };
  return (
    <div className="open-to">
      <b id={`ot-${u.uid}`}>{a('openTo')}</b>
      <div className="hw-pick" role="group" aria-labelledby={`ot-${u.uid}`}>
        <select value={unit} disabled={busy} aria-label={t('unit')} onChange={(e) => void set(e.target.value && `${e.target.value}/1`)}>
          <option value="">{a('openToNone')}</option>
          {units.map((x) => (
            <option key={x.id} value={x.id}>
              {t('book')} {x.book} · {t('unit')} {x.n}
            </option>
          ))}
        </select>
        {cur && (
          <select value={n} disabled={busy} aria-label={t('lesson')} onChange={(e) => void set(`${unit}/${e.target.value}`)}>
            {counted(cur.lessons).filter((l) => l.n < ADD_FROM).map((l) => (
              <option key={l.n} value={l.n}>
                {t('lesson')} {lessonNo(l.n, cur.lessons)}
              </option>
            ))}
          </select>
        )}
      </div>
      <small className="muted">{u.openTo ? `${where(u.openTo)}. ` : ''}{a('openToHint')}</small>
    </div>
  );
}

/** «Удалить пользователя» (owner, 2027-01-02): only the admin, asks once more. */
function DeleteUser({ u, me, onDone }: { u: Profile; me: Profile; onDone: () => void }) {
  const a = useA();
  const [st, setSt] = useState<'' | 'ask' | 'busy' | 'err'>('');
  if (!st)
    return (
      <button className="btn small ghost danger" onClick={() => setSt('ask')}>
        {a('delUser')}
      </button>
    );
  return (
    <div className="cancel-ask stack" role="alertdialog" aria-label={a('delUser')}>
      <b dir="auto">{u.name || u.email}</b>
      <span>{a('delUserAsk')}</span>
      {st === 'err' && <p className="form-err">{a('delUserErr')}</p>}
      <div className="btn-row">
        <button
          className="btn small danger"
          disabled={st === 'busy'}
          onClick={async () => {
            setSt('busy');
            try {
              await cancelLessonsWith(u.uid, me);
              await (await backend()).deleteUser(u.uid);
              onDone();
            } catch {
              setSt('err');
            }
          }}
        >
          {a('delUserYes')}
        </button>
        <button className="btn small ghost" disabled={st === 'busy'} onClick={() => setSt('')}>
          {a('cancel')}
        </button>
      </div>
    </div>
  );
}

/** «Отменить все занятия»: asks once more, then clears this student's coming lessons. */
function CancelLessons({ uid, me }: { uid: string; me: Profile }) {
  const a = useA();
  const [st, setSt] = useState<'' | 'ask' | 'busy' | 'none' | 'err' | number>('');
  if (st === 'ask' || st === 'busy')
    return (
      <div className="cancel-ask stack" role="alertdialog" aria-label={a('cancelAll')}>
        <span>{a('cancelAllAsk')}</span>
        <div className="btn-row">
          <button
            className="btn small danger"
            disabled={st === 'busy'}
            onClick={async () => {
              setSt('busy');
              setSt(await cancelLessonsWith(uid, me).then((n) => n || ('none' as const), () => 'err' as const));
            }}
          >
            {a('cancelAllYes')}
          </button>
          <button className="btn small ghost" onClick={() => setSt('')}>
            {a('backStep')}
          </button>
        </div>
      </div>
    );
  return (
    <>
      <button className="btn small ghost danger" onClick={() => setSt('ask')}>
        {a('cancelAll')}
      </button>
      {st !== '' && <small className={st === 'err' ? 'bad-text' : 'ok-text'}>{typeof st === 'number' ? `${a('cancelAllDone')}: ${st}` : a(st === 'none' ? 'cancelAllNone' : 'errUnknown')}</small>}
    </>
  );
}

/** Homework as a condition for the next lesson: one switch per student, and lessons opened out of turn. */
function HwSwitch({ u, onChanged }: { u: Profile; onChanged: () => void }) {
  const a = useA();
  const { t, tx, lang } = useI18n();
  const idx = useLoad(loadIndex, []);
  const [busy, setBusy] = useState(false);
  const [pick, setPick] = useState(false);
  const [unit, setUnit] = useState('');
  const [n, setN] = useState('');
  const run = async (fn: (b: Awaited<ReturnType<typeof backend>>) => Promise<void>) => {
    setBusy(true);
    try {
      await fn(await backend());
      onChanged();
    } finally {
      setBusy(false);
    }
  };
  const units = (idx?.units ?? []).filter((x) => x.ready && !x.draft);
  const cur = units.find((x) => x.id === unit) ?? units[0];
  const label = (w: string) => {
    const [id, k] = w.split('/');
    const m = idx?.units.find((x) => x.id === id);
    return m ? `${t('book')} ${m.book} · ${t('unit')} ${m.n}${k ? ` · ${t('lesson')} ${lessonNo(Number(k), m.lessons)}` : ''}` : w;
  };
  return (
    <div className="hw-switch">
      <div className="hw-switch-row">
        <span className="hw-switch-t">
          <b id={`hwr-${u.uid}`}>{a('hwReq')}</b>
          <small className="muted">{a(u.hwRequired ? 'hwReqOn' : 'hwReqOff')}</small>
        </span>
        <button className={`toggle ${u.hwRequired ? 'on' : ''}`} role="switch" aria-checked={u.hwRequired} aria-labelledby={`hwr-${u.uid}`} disabled={busy} onClick={() => run((b) => b.setHwRequired(u.uid, !u.hwRequired))}>
          <span />
        </button>
      </div>
      {u.hwRequired && u.openLessons.length > 0 && (
        <div className="hw-opened">
          <small className="muted">{a('openedByHand')}:</small>
          {u.openLessons.map((w) => (
            <button key={w} className="btn small ghost" disabled={busy} title={a('closeAgain')} aria-label={`${a('closeAgain')}: ${label(w)}`} onClick={() => run((b) => b.openLesson(u.uid, w, false))}>
              {label(w)} ✕
            </button>
          ))}
        </div>
      )}
      {u.hwRequired &&
        (pick && cur ? (
          <div className="hw-pick">
            <select value={cur.id} onChange={(e) => (setUnit(e.target.value), setN(''))} aria-label={t('unit')}>
              {units.map((x) => (
                <option key={x.id} value={x.id}>
                  {t('book')} {x.book} · {t('unit')} {x.n}
                </option>
              ))}
            </select>
            <select value={n} onChange={(e) => setN(e.target.value)} aria-label={t('lesson')}>
              <option value="">{a('wholeUnit')}</option>
              {cur.lessons
                .filter((l) => l.steps > 0)
                .map((l) => (
                  <option key={l.n} value={l.n}>
                    {t('lesson')} {lessonNo(l.n, cur.lessons)}
                    {lang !== 'ar' && tx(l.title) ? ` · ${tx(l.title)}` : ''}
                  </option>
                ))}
            </select>
            <button className="btn small" disabled={busy} onClick={() => run((b) => b.openLesson(u.uid, n ? `${cur.id}/${n}` : cur.id, true)).then(() => setPick(false))}>
              {a('openIt')}
            </button>
            <button className="btn small text" onClick={() => setPick(false)} aria-label={t('close')}>
              ✕
            </button>
          </div>
        ) : (
          <button className="btn small ghost hw-open-btn" onClick={() => setPick(true)}>
            {a('openOneLesson')}
          </button>
        ))}
    </div>
  );
}

/** Lessons the student passed without finishing the homework. */
function HwMissed({ p }: { p: Partial<Progress> }) {
  const a = useA();
  const { t } = useI18n();
  const idx = useLoad(loadIndex, []);
  const left = useLoad(async () => {
    const all = await Promise.all(Object.keys(p.done ?? {}).map(async (w) => ((await hwDone(w.slice(0, w.lastIndexOf('/')), Number(w.slice(w.lastIndexOf('/') + 1)), p.hw).catch(() => true)) ? '' : w)));
    return all.filter(Boolean).sort((x, y) => x.localeCompare(y, 'en', { numeric: true }));
  }, [p]);
  if (!left?.length || !idx) return null;
  return (
    <span className="small">
      {a('hwMissed')}:{' '}
      {left.map((w, i) => {
        const [id, n] = w.split('/');
        const m = idx.units.find((x) => x.id === id);
        return (
          <span key={w}>
            {i > 0 && ', '}
            <a href={`#/lesson/${id}/${n}`}>{m ? `${t('unit')} ${m.n} · ${t('lesson')} ${lessonNo(Number(n), m.lessons)}` : w}</a>
          </span>
        );
      })}
    </span>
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
  // «Формы слова» › «Написать»: the best result of each word
  const forms = Object.entries(p?.words ?? {}).flatMap(([k, v]) => (k.startsWith('form:') && v.type !== undefined ? [v.type] : []));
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
                  return m ? `${t('book')} ${m.book} · ${t('unit')} ${m.n} · ${t('lesson')} ${lessonNo(last.lesson, m.lessons)}` : `${t('lesson')} ${last.lesson}`;
                })()}</a>
              {last.at ? ` · ${fmtDate(last.at, lang)}` : ''}
            </>
          )}
        </span>
      )}
      {p && <HwMissed p={p} />}
      {forms.length > 0 && (
        <span className="small">
          {a('formsWritten')}: <b>{forms.length}</b>, {a('formsAvg')} {Math.round(forms.reduce((n, x) => n + x, 0) / forms.length)}%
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
