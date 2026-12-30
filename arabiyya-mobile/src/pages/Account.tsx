// Account: sign in / sign up (everyone signs up as a student; only the admin appoints tutors), then
// the profile: role, access and plan, tiles to the person's pages, sign out.
import { flushBeforeSignOut, markNewAccount } from '../sync';
import { USES_FIREBASE } from '../firebase-config';
import { isWaiting, rub, useAccessText } from '../components/Pay';
import { useEffect, useState, type ReactNode } from 'react';
import { accessInfo, backend, cleanCard, errKey, hasContacts, isBoss, normCode, tutorCard, useAccount, type Profile, type TutorCard } from '../backend';
import { fmtTime, useA } from '../acc-strings';
import { DAY, dayKey, upcoming, useClasses } from '../classes';
import { useFacts } from '../profile-facts';
import { useI18n } from '../i18n';
import { go } from '../router';
import { useProgress } from '../store';
import { Icon } from '../components/ui';
import { Crumbs, Panel, PillToggle, Shell, useWorkCount } from '../components/shell';
import { ContactSheet } from '../components/Contact';
import { CodeField, tryCode } from '../components/CodeField';
import { Stepper } from '../components/Stepper';

export function Account() {
  const a = useA();
  const { t } = useI18n();
  const { ready, user } = useAccount();
  return (
    <Shell>
      <Crumbs items={[[t('home'), '/'], [a('account')]]} />
      <h1 className="display page-title">{a('account')}</h1>
      {!USES_FIREBASE && <p className="muted small demo-note">{a('demoNote')}</p>}
      {!ready ? <div className="loading" /> : user ? sessionStorage.getItem(ONBOARD) && user.role === 'student' ? <Onboard p={user} /> : <ProfileView p={user} /> : <AuthForm />}
    </Shell>
  );
}

function AuthForm() {
  const a = useA();
  // a device that never signed in opens on «Регистрация» (new people took «Вход» for sign-up)
  const [mode, setMode] = useState<'in' | 'up'>(() => {
    const m = sessionStorage.getItem('authMode');
    return m === 'up' || m === 'in' ? m : localStorage.getItem('yusr.hadAccount') ? 'in' : 'up';
  });
  const [showPw, setShowPw] = useState(false);
  const [noAcc, setNoAcc] = useState(false); // sign-in failed: offer to register with the same email
  const [email, setEmail] = useState('');
  const [pw, setPw] = useState('');
  const [err, setErr] = useState('');
  const [msg, setMsg] = useState('');
  const [busy, setBusy] = useState(false);

  const submit = async (e: React.FormEvent) => {
    e.preventDefault();
    setErr('');
    setMsg('');
    setNoAcc(false);
    setBusy(true);
    try {
      const b = await backend();
      await b.signIn(email.trim(), pw);
      localStorage.setItem('yusr.hadAccount', '1');
      const back = sessionStorage.getItem('afterAuth');
      sessionStorage.removeItem('afterAuth');
      if (back) go(back, true);
    } catch (x) {
      const k = errKey(x);
      // Firebase does not say whether the email exists: say both and offer sign-up
      if (k === 'errLogin') {
        setErr(a('errLoginOrNew'));
        setNoAcc(true);
      } else setErr(a(k));
    } finally {
      setBusy(false);
    }
  };
  const reset = async () => {
    setErr('');
    if (!email.trim()) return setErr(a('errEmail'));
    try {
      await (await backend()).resetPassword(email.trim());
      setMsg(a('resetSent'));
    } catch (x) {
      setErr(a(errKey(x)));
    }
  };

  const toggle = (
    <PillToggle
      options={[
        ['in', a('signIn')],
        ['up', a('signUp')],
      ]}
      value={mode}
      onChange={(v) => (setMode(v as 'in' | 'up'), setErr(''), setNoAcc(false))}
    />
  );
  if (mode === 'up')
    return (
      <Panel className="auth-card reveal">
        {toggle}
        <SignUp email0={email} pw0={pw} />
      </Panel>
    );
  return (
    <Panel className="auth-card reveal">
      {toggle}
      <p className="muted">{a('accIntro')}</p>
      <form className="auth-form" onSubmit={submit}>
        <label className="fld">
          <span>{a('email')}</span>
          <input type="email" value={email} onChange={(e) => setEmail(e.target.value)} autoComplete="email" inputMode="email" dir="ltr" />
        </label>
        <label className="fld">
          <span>{a('password')}</span>
          <span className="pw-wrap">
            <input
              type={showPw ? 'text' : 'password'}
              value={pw}
              onChange={(e) => setPw(e.target.value)}
              autoComplete="current-password"
              autoCapitalize="off"
              spellCheck={false}
              dir="ltr"
            />
            <button
              type="button"
              className={`pw-eye ${showPw ? 'on' : ''}`}
              onClick={() => setShowPw(!showPw)}
              aria-pressed={showPw}
              aria-label={a(showPw ? 'hidePw' : 'showPw')}
              title={a(showPw ? 'hidePw' : 'showPw')}
            >
              <Icon name={showPw ? 'eyeoff' : 'eye'} />
            </button>
          </span>
        </label>
        {err && <p className="form-err">{err}</p>}
        {noAcc && (
          <button type="button" className="btn ghost block" onClick={() => (setMode('up'), setErr(''), setNoAcc(false))}>
            {a('toSignUp')}
          </button>
        )}
        {msg && <p className="form-ok">{msg}</p>}
        <button className="btn block" disabled={busy}>
          {a('signIn')}
        </button>
        <button type="button" className="btn text" onClick={reset}>
          {a('forgot')}
        </button>
      </form>
    </Panel>
  );
}

const ONBOARD = 'yusr.onboard'; // a new student's remaining sign-up steps (3: tutor code, 4: done)
const R_STEPS = ['sAccount', 'sConsent', 'sTutor', 'sDone'] as const;
const okEmail = (e: string) => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(e.trim());

/** Sign-up in steps (owner 2026-12-23): account → consent → tutor code → done. */
function SignUp({ email0, pw0 }: { email0: string; pw0: string }) {
  const a = useA();
  const [stage, setStage] = useState(0);
  const [name, setName] = useState('');
  const [email, setEmail] = useState(email0);
  const [pw, setPw] = useState(pw0);
  const [showPw, setShowPw] = useState(false);
  const [agree, setAgree] = useState(false);
  const [err, setErr] = useState('');
  const [busy, setBusy] = useState(false);
  const names = R_STEPS.map((k) => a(k));
  const next = (e: React.FormEvent) => {
    e.preventDefault();
    setErr('');
    if (!name.trim()) return setErr(a('errName'));
    if (!okEmail(email)) return setErr(a('errEmail'));
    if (pw.length < 6) return setErr(a('errPwShort'));
    setStage(1);
  };
  const create = async (e: React.FormEvent) => {
    e.preventDefault();
    setErr('');
    if (!agree) return setErr(a('errConsent'));
    setBusy(true);
    const back = sessionStorage.getItem('afterAuth') ?? '';
    // links that already tie the student to a tutor go straight back there
    const direct = /^\/(invite|join)\//.test(back);
    if (!direct) sessionStorage.setItem(ONBOARD, '2');
    try {
      const b = await backend();
      markNewAccount();
      await b.signUp(name.trim(), email.trim(), pw);
      localStorage.setItem('yusr.hadAccount', '1');
      if (direct) {
        sessionStorage.removeItem('afterAuth');
        go(back, true);
      }
    } catch (x) {
      sessionStorage.removeItem(ONBOARD);
      sessionStorage.removeItem('yusr.newAccount');
      const k = errKey(x);
      setErr(a(k));
      if (k === 'errExists' || k === 'errEmail' || k === 'errWeak') setStage(0);
    } finally {
      setBusy(false);
    }
  };
  return (
    <div className="stack signup">
      <Stepper names={names} cur={stage} hint={a(stage === 0 ? 'hAccount' : 'hConsent')} />
      {stage === 0 ? (
        <form className="auth-form" onSubmit={next}>
          <label className="fld">
            <span>{a('name')}</span>
            <input value={name} onChange={(e) => setName(e.target.value)} autoComplete="name" maxLength={80} />
          </label>
          <label className="fld">
            <span>{a('email')}</span>
            <input type="email" value={email} onChange={(e) => setEmail(e.target.value)} autoComplete="email" inputMode="email" dir="ltr" />
          </label>
          <label className="fld">
            <span>{a('password')}</span>
            <span className="pw-wrap">
              <input type={showPw ? 'text' : 'password'} value={pw} onChange={(e) => setPw(e.target.value)} autoComplete="new-password" autoCapitalize="off" spellCheck={false} dir="ltr" />
              <button type="button" className={`pw-eye ${showPw ? 'on' : ''}`} onClick={() => setShowPw(!showPw)} aria-pressed={showPw} aria-label={a(showPw ? 'hidePw' : 'showPw')} title={a(showPw ? 'hidePw' : 'showPw')}>
                <Icon name={showPw ? 'eyeoff' : 'eye'} />
              </button>
            </span>
            <small className="muted">{a('pwHint')}</small>
          </label>
          {err && <p className="form-err">{err}</p>}
          <button className="btn block">{a('next')}</button>
        </form>
      ) : (
        <form className="auth-form" onSubmit={create}>
          <label className="chk">
            <input type="checkbox" checked={agree} onChange={(e) => setAgree(e.target.checked)} />
            <span>
              {a('consent')} (
              <a href="#/terms" target="_blank">
                {a('terms')}
              </a>
              )
            </span>
          </label>
          {err && <p className="form-err">{err}</p>}
          <div className="step-btns">
            <button type="button" className="btn ghost" onClick={() => (setStage(0), setErr(''))}>
              {a('backStep')}
            </button>
            <button className="btn" disabled={busy}>
              {a('createAcc')}
            </button>
          </div>
        </form>
      )}
    </div>
  );
}

/** A new student's last sign-up steps: tutor code (can be skipped), then "done". */
function Onboard({ p }: { p: Profile }) {
  const a = useA();
  const stage = sessionStorage.getItem(ONBOARD) === '3' ? 3 : 2;
  const [, redraw] = useState(0);
  const [code, setCode] = useState('');
  const [err, setErr] = useState('');
  const [busy, setBusy] = useState(false);
  const [tName, setTName] = useState('');
  useEffect(() => {
    if (p.tutorUid) tutorCard(p.tutorUid).then((c) => setTName(c?.name ?? ''));
  }, [p.tutorUid]);
  const to = (n: number) => (sessionStorage.setItem(ONBOARD, String(n)), redraw((x) => x + 1));
  const finish = () => {
    sessionStorage.removeItem(ONBOARD);
    const back = sessionStorage.getItem('afterAuth');
    sessionStorage.removeItem('afterAuth');
    go(back || '/'); // the levels and lessons (owner 2026-12-30)
  };
  const names = R_STEPS.map((k) => a(k));
  if (stage === 3)
    return (
      <Panel className="auth-card reveal">
        <h2 className="display">{a('welcome')}</h2>
        <Stepper names={names} cur={4} />
        <p className="form-ok">
          ✓ {a('accCreated')} {p.tutorUid && tName && `${a('yourTutor')} ${tName}`}
        </p>
        <button className="btn block glow big-start" onClick={finish}>
          {a('startLearn')}
        </button>
        <button className="btn text small" onClick={() => (sessionStorage.removeItem(ONBOARD), redraw((x) => x + 1), go('/account', true))}>
          {a('account')}
        </button>
      </Panel>
    );
  return (
    <Panel className="auth-card reveal">
      <Stepper names={names} cur={2} hint={a('hTutor')} />
      <form
        className="auth-form"
        onSubmit={async (e) => {
          e.preventDefault();
          setErr('');
          setBusy(true);
          try {
            const b = await backend();
            const inv = await tryCode(code);
            if (!inv) return setErr(a('anyCodeBad'));
            if (inv === 'lesson') return sessionStorage.removeItem(ONBOARD); // the lesson page is open already
            await b.acceptInvite(inv);
            await b.refresh();
            to(3);
          } catch {
            setErr(a('errUnknown'));
          } finally {
            setBusy(false);
          }
        }}
      >
        <label className="fld">
          <span>{a('anyCodeOpt')}</span>
          <input className="code-input" dir="ltr" autoCapitalize="characters" autoComplete="off" placeholder="AB12CD" value={code} onChange={(e) => setCode(normCode(e.target.value))} />
        </label>
        {err && <p className="form-err">{err}</p>}
        <div className="step-btns">
          <button type="button" className="btn ghost" onClick={() => to(3)}>
            {a('skip')}
          </button>
          <button className="btn" disabled={busy || code.length !== 6}>
            {a('next')}
          </button>
        </div>
      </form>
    </Panel>
  );
}

/** A tutor the admin has just appointed: save the video room, invite students. */
function NewTutor({ p }: { p: Profile }) {
  const a = useA();
  const [room, setRoom] = useState<string | null>(null);
  useEffect(() => {
    tutorCard(p.uid, true).then((c) => setRoom(c?.room ?? ''));
  }, [p.uid]);
  if (p.role !== 'tutor' || room !== '') return null;
  return (
    <div className="stack tutor-steps">
      <h3 className="display">{a('youAreTutor')}</h3>
      <button className="btn block" onClick={() => go('/live')}>
        {a('saveMyRoom')}
      </button>
      <button className="btn ghost block" onClick={() => go('/students')}>
        {a('inviteStudents')}
      </button>
    </div>
  );
}

function ContactFields({ card, onChange }: { card: TutorCard; onChange: (c: TutorCard) => void }) {
  const a = useA();
  const f = (k: keyof TutorCard) => (e: React.ChangeEvent<HTMLInputElement>) => onChange({ ...card, [k]: e.target.value });
  return (
    <div className="contact-fields">
      <small className="muted">{a('myContactsHint')}</small>
      <label className="fld">
        <span>{a('tgUser')}</span>
        <input value={card.telegram} onChange={f('telegram')} placeholder="@username" dir="ltr" autoComplete="off" />
      </label>
      <label className="fld">
        <span>{a('waPhone')}</span>
        <input value={card.whatsapp} onChange={f('whatsapp')} placeholder="+90 555 111 22 33" dir="ltr" inputMode="tel" autoComplete="tel" />
      </label>
      <label className="fld">
        <span>{a('contactEmail')}</span>
        <input type="email" value={card.email} onChange={f('email')} dir="ltr" inputMode="email" />
      </label>
    </div>
  );
}

/** A tutor's own contacts, as students see them when sending homework. */
function MyContacts({ p, onSaved }: { p: Profile; onSaved: (c: TutorCard) => void }) {
  const a = useA();
  const [card, setCard] = useState<TutorCard | null>(null);
  const [state, setState] = useState<'' | 'saved' | 'err'>('');
  useEffect(() => {
    tutorCard(p.uid, true).then((c) => setCard(c ?? { name: p.name, telegram: '', whatsapp: '', email: '' }));
  }, [p.uid, p.name]);
  if (!card) return null;
  const save = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      const c = cleanCard({ ...card, name: card.name || p.name });
      await (await backend()).setTutorCard(c);
      setCard(c);
      onSaved(c);
      tutorCard(p.uid, true);
      setState('saved');
    } catch {
      setState('err');
    }
  };
  return (
      <form className="auth-form" onSubmit={save}>
        <ContactFields
          card={card}
          onChange={(c) => {
            setCard(c);
            setState('');
          }}
        />
        {state === 'saved' && <p className="form-ok">{a('saved')}</p>}
        {state === 'err' && <p className="form-err">{a('errUnknown')}</p>}
        <button className="btn block">{a('save')}</button>
      </form>
  );
}

/** «Мой репетитор», opened: contacts, or how to find one; and the field for a code. */
function MyTutor({ card }: { card: TutorCard | null }) {
  const a = useA();
  const [ask, setAsk] = useState(false);
  return (
    <div className="stack">
      {card && hasContacts(card) && (
        <span className="muted" dir="ltr">
          {[card.telegram && `@${card.telegram}`, card.whatsapp && `+${card.whatsapp}`, card.email].filter(Boolean).join(' · ')}
        </span>
      )}
      {!card && (
        <button className="btn block" onClick={() => setAsk(true)}>
          {a('mTrial')}
        </button>
      )}
      <div>
        <span className="muted small">{a('anyCode')}</span>
        <CodeField />
      </div>
      {ask && <ContactSheet onClose={() => setAsk(false)} />}
    </div>
  );
}

export function RoleTag({ p }: { p: Profile }) {
  const a = useA();
  return <span className={`role-tag role-${p.role}`}>{a(p.role === 'admin' ? 'roleAdmin' : p.co ? 'roleCo' : p.role === 'tutor' ? 'roleTutor' : 'roleStudent')}</span>;
}

interface RowDef {
  icon: string;
  title: string;
  sub?: string;
  n?: number;
  to?: string; // a page, or
  body?: ReactNode; // what unfolds under the row
}
/** One group of the profile: a caption and its rows from top to bottom (owner 2026-12-30). */
function Rows({ title, rows }: { title: string; rows: RowDef[] }) {
  const [open, setOpen] = useState('');
  return (
    <section className="pf-group">
      <h2 className="pf-cap">{title}</h2>
      <div className="pf-list">
        {rows.map((r) => {
          const on = open === r.title;
          return (
            <div key={r.title} className="pf-item">
              <button className="pf-row" onClick={() => (r.to ? go(r.to) : setOpen(on ? '' : r.title))} aria-expanded={r.body ? on : undefined}>
                <Icon name={r.icon} />
                <span className="pf-t">
                  <b>{r.title}</b>
                  {r.sub && <small dir="auto">{r.sub}</small>}
                </span>
                {!!r.n && <span className="count-badge">{r.n}</span>}
                <span className="pf-go" aria-hidden="true" />
              </button>
              {on && <div className="pf-body">{r.body}</div>}
            </div>
          );
        })}
      </div>
    </section>
  );
}

/** «Сегодня в 18:00, Амина»: the nearest lesson of the calendar. */
function useNextLesson(staff: boolean) {
  const a = useA();
  const { lang } = useI18n();
  const list = useClasses();
  if (!list) return undefined;
  const now = Date.now();
  const o = upcoming(list, now, now + 60 * DAY)[0];
  if (!o) return a('pfNoLessons');
  const k = dayKey(o.at);
  const time = fmtTime(o.at, lang);
  const loc = lang === 'ar' ? 'ar' : lang === 'ru' ? 'ru-RU' : 'en-GB';
  const day = k === dayKey(now) ? `${a('pfToday')} ${time}` : k === dayKey(now + DAY) ? `${a('pfTomorrow')} ${time}` : `${new Date(o.at).toLocaleDateString(loc, { day: 'numeric', month: 'long' })}, ${time}`;
  return staff && o.c.title ? `${day}, ${o.c.title}` : day;
}

function ProfileView({ p }: { p: Profile }) {
  const a = useA();
  const acc = accessInfo(p);
  const accText = useAccessText();
  const staff = p.role !== 'student';
  const prog = useProgress();
  const started = Object.keys(prog.done).length > 0;
  const f = useFacts(p);
  const count = useWorkCount();
  const next = useNextLesson(staff);
  const [card, setCard] = useState<TutorCard | null | undefined>(undefined);
  const cardOf = staff ? p.uid : p.tutorUid;
  useEffect(() => {
    if (!cardOf) return setCard(null);
    tutorCard(cardOf).then(setCard, () => setCard(null));
  }, [cardOf]);
  const inbox: RowDef = { icon: 'mail', title: a('inbox'), sub: count ? `${a('pfNew')}: ${count}` : a('pfNoNew'), n: count, to: '/inbox' };
  const calendar: RowDef = { icon: 'calendar', title: a('calendar'), sub: next, to: '/calendar' };
  const access = staff ? a('fullAccess') : acc.has ? accText(acc) : a('noAccess');
  const due = f.due === undefined ? undefined : `${a('pfDue')}: ${rub(f.due)}`;
  const people: RowDef = {
    icon: 'users',
    title: a('students'),
    sub: [f.students !== undefined && `${a('pfStudents')}: ${f.students}`, f.groups !== undefined && `${a('pfGroups')}: ${f.groups}`].filter(Boolean).join(', ') || undefined,
    to: '/students',
  };
  const studio: RowDef = { icon: 'pen', title: a('studio'), sub: a('pfStudio'), to: '/studio' };
  const live: RowDef = { icon: 'video', title: a('codeLesson'), sub: a('pfStart'), to: '/live' };
  const contacts: RowDef = {
    icon: 'send',
    title: a('pfContacts'),
    sub: card === undefined ? undefined : card && hasContacts(card) ? [card.telegram && `@${card.telegram}`, card.whatsapp && `+${card.whatsapp}`, card.email].filter(Boolean).join(', ') : a('pfNoContacts'),
    body: <MyContacts p={p} onSaved={setCard} />,
  };
  const payments: RowDef = { icon: 'star', title: a('payments'), sub: f.waiting === undefined ? undefined : f.waiting ? `${a('pfWaiting')}: ${f.waiting}` : a('pfNoWaiting'), n: f.waiting, to: '/payments' };
  const users: RowDef = { icon: 'person', title: a('users'), sub: f.users === undefined ? undefined : `${a('pfUsers')}: ${f.users}`, to: '/users' };
  const groups: [string, RowDef[]][] = !staff
    ? [
        [a('pfStudy'), [inbox, calendar]],
        [
          a('pfAccount'),
          [
            { icon: 'person', title: a('myTutor'), sub: p.tutorUid ? card?.name : a('pfNoTutor'), body: <MyTutor card={p.tutorUid ? (card ?? { name: '', telegram: '', whatsapp: '', email: '' }) : null} /> },
            { icon: 'star', title: a('pricing'), sub: [p.plan && a(p.plan === 'self' ? 'planSelf' : 'planLive'), isWaiting(p) && a('payWait')].filter(Boolean).join(', ') || access, to: '/pricing' },
          ],
        ],
      ]
    : isBoss(p)
      ? [
          [a('pfLessons'), [inbox, calendar, live, studio]],
          [a('pfPeople'), [people, users, contacts]],
          [a('pfMoney'), [payments, p.role === 'admin' ? { icon: 'percent', title: a('commission'), sub: due, to: '/commission' } : { icon: 'percent', title: a('myBill'), sub: due, to: '/bill' }]],
        ]
      : [
          [a('pfLessons'), [inbox, calendar, live]],
          [a('pfMine'), [people, studio]],
          [a('myBill'), [{ icon: 'percent', title: a('myBill'), sub: due, to: '/bill' }, contacts]],
        ];
  return (
    <>
      <Panel className="profile-card reveal">
        <div className="profile-head">
          <span className="avatar">{(p.name || p.email).slice(0, 1).toUpperCase()}</span>
          <div className="profile-t">
            <strong>{p.name}</strong>
            <span className="muted small" dir="ltr">
              {p.email}
            </span>
            <span className={`small ${staff || acc.has ? 'ok-text' : 'bad-text'}`}>{access}</span>
          </div>
          <RoleTag p={p} />
        </div>
        {staff && <NewTutor p={p} />}
      </Panel>
      {!staff && (
        <button className="btn block glow big-start start-learn" onClick={() => go('/')}>
          {a(started ? 'contLearn' : 'startLearn')}
        </button>
      )}
      <div className="pf-groups reveal">
        {groups.map(([title, rows]) => (
          <Rows key={title} title={title} rows={rows} />
        ))}
      </div>
      <button className="btn ghost wide" onClick={async () => (await flushBeforeSignOut(), (await backend()).signOut())}>
        {a('signOut')}
      </button>
    </>
  );
}
