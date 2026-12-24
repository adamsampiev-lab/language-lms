// Account: sign in / sign up (student, or tutor waiting for approval), then the profile:
// role, access status, links to Pricing, Users (tutors/admin) and Settings, sign out.
import { flushBeforeSignOut, markNewAccount } from '../sync';
import { CalendarCard } from './Calendar';
import { useEffect, useState } from 'react';
import { accessInfo, backend, cleanCard, errKey, hasContacts, normCode, tutorCard, useAccount, type Profile, type TutorCard } from '../backend';
import { fmtDate, useA } from '../acc-strings';
import { useI18n } from '../i18n';
import { go } from '../router';
import { USES_FIREBASE, FIREBASE } from '../firebase-config';
import { Icon } from '../components/ui';
import { Crumbs, Eyebrow, Panel, PillToggle, Shell } from '../components/shell';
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
const T_STEPS = ['sAccount', 'sContacts', 'sReview', 'sBegin'] as const;
const okEmail = (e: string) => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(e.trim());

/** Sign-up in steps (owner 2026-12-23): student = account → consent → tutor code → done;
 *  tutor = account → contacts → admin's review → first lesson. */
function SignUp({ email0, pw0 }: { email0: string; pw0: string }) {
  const a = useA();
  const [stage, setStage] = useState(0);
  const [tutor, setTutor] = useState(false);
  const [name, setName] = useState('');
  const [email, setEmail] = useState(email0);
  const [pw, setPw] = useState(pw0);
  const [showPw, setShowPw] = useState(false);
  const [agree, setAgree] = useState(false);
  const [card, setCard] = useState<TutorCard>({ name: '', telegram: '', whatsapp: '', email: '' });
  const [err, setErr] = useState('');
  const [busy, setBusy] = useState(false);
  const names = (tutor ? T_STEPS : R_STEPS).map((k) => a(k));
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
    if (!tutor && !direct) sessionStorage.setItem(ONBOARD, '2');
    try {
      const b = await backend();
      markNewAccount();
      await b.signUp(name.trim(), email.trim(), pw, tutor);
      if (tutor) await b.setTutorCard(cleanCard({ ...card, name: name.trim() })).catch(() => {});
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
      <Stepper names={names} cur={stage} hint={a(stage === 0 ? 'hAccount' : tutor ? 'hContacts' : 'hConsent')} />
      {stage === 0 ? (
        <form className="auth-form" onSubmit={next}>
          <div className="pick-cards two">
            <button type="button" className={`pick-card ${!tutor ? 'on' : ''}`} onClick={() => setTutor(false)}>
              <span className="pk-dot" /> {a('iamStudent')}
            </button>
            <button type="button" className={`pick-card ${tutor ? 'on' : ''}`} onClick={() => setTutor(true)}>
              <span className="pk-dot" /> {a('iamTutor')}
            </button>
          </div>
          {tutor && <small className="muted">{a('iTeach')}</small>}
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
          {tutor && <ContactFields card={card} onChange={setCard} />}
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
              {a(tutor ? 'sendRequest' : 'createAcc')}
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
    go(back || '/lesson/b1u01/1');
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
          {a('firstLesson')}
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
            const inv = await b.getInvite(code);
            if (!inv) return setErr(a('badInvite'));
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
          <span>{a('tutorCodeOpt')}</span>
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

/** A tutor's sign-up steps 3–4 on the profile: waiting for the admin, then the first lesson. */
function TutorSteps({ p }: { p: Profile }) {
  const a = useA();
  const [room, setRoom] = useState<string | null>(null);
  useEffect(() => {
    if (p.role === 'tutor') tutorCard(p.uid, true).then((c) => setRoom(c?.room ?? ''));
  }, [p.uid, p.role]);
  const names = T_STEPS.map((k) => a(k));
  if (p.role === 'student' && p.tutorRequest)
    return (
      <div className="stack tutor-steps">
        <Stepper names={names} cur={2} wait={2} hint={a('hReview')} />
        <p className="pend-box">{a('reqWaitText')}</p>
        <button className="btn ghost block" onClick={() => go('/')}>
          {a('openLessons')}
        </button>
      </div>
    );
  if (p.role === 'tutor' && room === '')
    return (
      <div className="stack tutor-steps">
        <h3 className="display">{a('youAreTutor')}</h3>
        <Stepper names={names} cur={3} hint={a('hBegin')} />
        <button className="btn block" onClick={() => go('/live')}>
          {a('saveMyRoom')}
        </button>
        <button className="btn ghost block" onClick={() => go('/users')}>
          {a('inviteStudents')}
        </button>
      </div>
    );
  return null;
}

function ContactFields({ card, onChange }: { card: TutorCard; onChange: (c: TutorCard) => void }) {
  const a = useA();
  const f = (k: keyof TutorCard) => (e: React.ChangeEvent<HTMLInputElement>) => onChange({ ...card, [k]: e.target.value });
  return (
    <div className="contact-fields">
      <strong>{a('myContacts')}</strong>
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
function MyContacts({ p }: { p: Profile }) {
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
      tutorCard(p.uid, true);
      setState('saved');
    } catch {
      setState('err');
    }
  };
  return (
    <Panel className="reveal">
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
    </Panel>
  );
}

/** A student's tutor (from the last lesson by code). */
function MyTutor({ uid }: { uid: string | null }) {
  const a = useA();
  const [card, setCard] = useState<TutorCard | null>(null);
  useEffect(() => {
    if (uid) tutorCard(uid).then(setCard);
  }, [uid]);
  return (
    <div className="access-row">
      <Eyebrow>{a('myTutor')}</Eyebrow>
      <span>{uid ? card?.name || '…' : <span className="muted small">{a('noTutorYet')}</span>}</span>
      {uid && card && hasContacts(card) && (
        <span className="muted small" dir="ltr">
          {[card.telegram && `@${card.telegram}`, card.whatsapp && `+${card.whatsapp}`, card.email].filter(Boolean).join(' · ')}
        </span>
      )}
    </div>
  );
}

export function RoleTag({ p }: { p: Profile }) {
  const a = useA();
  return <span className={`role-tag role-${p.role}`}>{a(p.role === 'admin' ? 'roleAdmin' : p.role === 'tutor' ? 'roleTutor' : 'roleStudent')}</span>;
}

function ProfileView({ p }: { p: Profile }) {
  const a = useA();
  const { lang } = useI18n();
  const acc = accessInfo(p);
  const staff = p.role !== 'student';
  const cmd =
    `curl -s -X PATCH -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "x-goog-user-project: ${FIREBASE.projectId}" ` +
    `-H "Content-Type: application/json" -d '{"fields":{"since":{"stringValue":"owner"}}}' ` +
    `"https://firestore.googleapis.com/v1/projects/${FIREBASE.projectId}/databases/(default)/documents/admins/${p.uid}"`;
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
          </div>
          <RoleTag p={p} />
        </div>
        <TutorSteps p={p} />
        {!p.tutorRequest && p.role === 'student' && (
          <div className="stack ask-tutor">
            <button className="btn ghost block" onClick={async () => { const b = await backend(); await b.requestTutor(); await b.refresh(); }}>
              <Icon name="person" /> {a('askTutor')}
            </button>
            <small className="muted">{a('askTutorHint')}</small>
          </div>
        )}
        <div className="access-row">
          <Eyebrow>{a('access')}</Eyebrow>
          <span className={acc.has ? 'ok-text' : 'bad-text'}>
            {staff ? a('fullAccess') : acc.has ? `${a(acc.trial ? 'trialUntil' : 'paidUntil')} ${fmtDate(acc.until, lang)}` : a('noAccess')}
          </span>
        </div>
        {!staff && <MyTutor uid={p.tutorUid} />}
        {!staff && <TutorCodeEntry />}
      </Panel>
      {(staff || p.tutorRequest) && <MyContacts p={p} />}
      <CalendarCard staff={staff} always />
      <div className="acc-links reveal">
        <Panel className="mini-card" onClick={() => go('/calendar')}>
          <Icon name="calendar" />
          <span className="mini-title">{a('calendar')}</span>
        </Panel>
        {!staff && (
          <Panel className="mini-card" onClick={() => go('/tasks')}>
            <Icon name="pen" />
            <span className="mini-title">{a('myTasks')}</span>
          </Panel>
        )}
        {!staff && (
          <Panel className="mini-card" onClick={() => go('/pricing')}>
            <Icon name="star" />
            <span className="mini-title">{a('pricing')}</span>
          </Panel>
        )}
        <Panel className="mini-card" onClick={() => go('/live')}>
          <Icon name="video" />
          <span className="mini-title">{a('codeLesson')}</span>
        </Panel>
        {staff && (
          <Panel className="mini-card" onClick={() => go('/studio')}>
            <Icon name="pen" />
            <span className="mini-title">{a('studio')}</span>
          </Panel>
        )}
        {staff && (
          <Panel className="mini-card" onClick={() => go('/users')}>
            <Icon name="person" />
            <span className="mini-title">{a(p.role === 'admin' ? 'users' : 'students')}</span>
          </Panel>
        )}
        <Panel className="mini-card" onClick={() => go('/settings')}>
          <Icon name="tune" />
          <span className="mini-title">{a('settings')}</span>
        </Panel>
      </div>
      <button className="btn ghost wide" onClick={async () => (await flushBeforeSignOut(), (await backend()).signOut())}>
        {a('signOut')}
      </button>
      {USES_FIREBASE && p.role !== 'admin' && (
        <details className="owner-box">
          <summary>{a('ownerTitle')}</summary>
          <p className="muted small">{a('ownerText')}</p>
          <pre className="cmd" dir="ltr">
            {cmd}
          </pre>
          <button className="btn small ghost" onClick={() => navigator.clipboard?.writeText(cmd)}>
            <Icon name="copy" /> Copy
          </button>
        </details>
      )}
    </>
  );
}

/** A student types the tutor's code (from the invitation) to study with that tutor. */
function TutorCodeEntry() {
  const a = useA();
  const [open, setOpen] = useState(false);
  const [code, setCode] = useState('');
  const [err, setErr] = useState('');
  if (!open)
    return (
      <button className="btn text small" onClick={() => setOpen(true)}>
        {a('haveTutor')}
      </button>
    );
  return (
    <form
      className="code-form"
      onSubmit={async (e) => {
        e.preventDefault();
        setErr('');
        const inv = await (await backend()).getInvite(code);
        if (!inv) return setErr(a('badInvite'));
        go(`/invite/${inv.code}`);
      }}
    >
      <input className="code-input" dir="ltr" autoCapitalize="characters" placeholder={a('tutorCode')} value={code} onChange={(e) => setCode(normCode(e.target.value))} />
      <button className="btn" disabled={code.length !== 6}>
        OK
      </button>
      {err && <p className="form-err">{err}</p>}
    </form>
  );
}
