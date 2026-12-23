// Account: sign in / sign up (student, or tutor waiting for approval), then the profile:
// role, access status, links to Pricing, Users (tutors/admin) and Settings, sign out.
import { useEffect, useState } from 'react';
import { accessInfo, backend, cleanCard, errKey, hasContacts, normCode, tutorCard, useAccount, type Profile, type TutorCard } from '../backend';
import { fmtDate, useA } from '../acc-strings';
import { useI18n } from '../i18n';
import { go } from '../router';
import { USES_FIREBASE, FIREBASE } from '../firebase-config';
import { Icon } from '../components/ui';
import { Crumbs, Eyebrow, Panel, PillToggle, Shell } from '../components/shell';

export function Account() {
  const a = useA();
  const { t } = useI18n();
  const { ready, user } = useAccount();
  return (
    <Shell>
      <Crumbs items={[[t('home'), '/'], [a('account')]]} />
      <h1 className="display page-title">{a('account')}</h1>
      {!USES_FIREBASE && <p className="muted small demo-note">{a('demoNote')}</p>}
      {!ready ? <div className="loading" /> : user ? <ProfileView p={user} /> : <AuthForm />}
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
  const [name, setName] = useState('');
  const [email, setEmail] = useState('');
  const [pw, setPw] = useState('');
  const [tutor, setTutor] = useState(false);
  const [card, setCard] = useState<TutorCard>({ name: '', telegram: '', whatsapp: '', email: '' });
  const [agree, setAgree] = useState(false);
  const [err, setErr] = useState('');
  const [msg, setMsg] = useState('');
  const [busy, setBusy] = useState(false);

  const submit = async (e: React.FormEvent) => {
    e.preventDefault();
    setErr('');
    setMsg('');
    setNoAcc(false);
    if (mode === 'up' && !name.trim()) return setErr(a('errName'));
    if (mode === 'up' && !agree) return setErr(a('errConsent'));
    setBusy(true);
    try {
      const b = await backend();
      if (mode === 'up') {
        await b.signUp(name.trim(), email.trim(), pw, tutor);
        if (tutor) await b.setTutorCard(cleanCard({ ...card, name: name.trim() })).catch(() => {});
      }
      else await b.signIn(email.trim(), pw);
      localStorage.setItem('yusr.hadAccount', '1');
      const back = sessionStorage.getItem('afterAuth');
      sessionStorage.removeItem('afterAuth');
      if (back) go(back, true);
    } catch (x) {
      const k = errKey(x);
      // Firebase does not say whether the email exists: say both and offer sign-up
      if (mode === 'in' && k === 'errLogin') {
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

  return (
    <Panel className="auth-card reveal">
      <PillToggle
        options={[
          ['in', a('signIn')],
          ['up', a('signUp')],
        ]}
        value={mode}
        onChange={(v) => (setMode(v as 'in' | 'up'), setErr(''), setNoAcc(false))}
      />
      <p className="muted">{a('accIntro')}</p>
      <form className="auth-form" onSubmit={submit}>
        {mode === 'up' && (
          <label className="fld">
            <span>{a('name')}</span>
            <input value={name} onChange={(e) => setName(e.target.value)} autoComplete="name" maxLength={80} />
          </label>
        )}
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
              autoComplete={mode === 'up' ? 'new-password' : 'current-password'}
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
          {mode === 'up' && <small className="muted">{a('pwHint')}</small>}
        </label>
        {mode === 'up' && (
          <>
            <label className="chk">
              <input type="checkbox" checked={tutor} onChange={(e) => setTutor(e.target.checked)} />
              <span>{a('iTeach')}</span>
            </label>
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
          </>
        )}
        {err && <p className="form-err">{err}</p>}
        {noAcc && (
          <button type="button" className="btn ghost block" onClick={() => (setMode('up'), setErr(''), setNoAcc(false))}>
            {a('toSignUp')}
          </button>
        )}
        {msg && <p className="form-ok">{msg}</p>}
        <button className="btn block" disabled={busy}>
          {mode === 'up' ? a('signUp') : a('signIn')}
        </button>
        {mode === 'in' && (
          <button type="button" className="btn text" onClick={reset}>
            {a('forgot')}
          </button>
        )}
      </form>
    </Panel>
  );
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
        {p.tutorRequest && p.role === 'student' && <p className="form-ok">{a('tutorPending')}</p>}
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
      <div className="acc-links reveal">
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
      <button className="btn ghost wide" onClick={() => backend().then((b) => b.signOut())}>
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
