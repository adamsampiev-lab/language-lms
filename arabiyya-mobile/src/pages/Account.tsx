// Account: sign in / sign up (student, or tutor waiting for approval), then the profile:
// role, access status, links to Pricing, Users (tutors/admin) and Settings, sign out.
import { useState } from 'react';
import { accessInfo, backend, errKey, useAccount, type Profile } from '../backend';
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
  const [mode, setMode] = useState<'in' | 'up'>(() => (sessionStorage.getItem('authMode') === 'up' ? 'up' : 'in'));
  const [name, setName] = useState('');
  const [email, setEmail] = useState('');
  const [pw, setPw] = useState('');
  const [tutor, setTutor] = useState(false);
  const [agree, setAgree] = useState(false);
  const [err, setErr] = useState('');
  const [msg, setMsg] = useState('');
  const [busy, setBusy] = useState(false);

  const submit = async (e: React.FormEvent) => {
    e.preventDefault();
    setErr('');
    setMsg('');
    if (mode === 'up' && !name.trim()) return setErr(a('errName'));
    if (mode === 'up' && !agree) return setErr(a('errConsent'));
    setBusy(true);
    try {
      const b = await backend();
      if (mode === 'up') await b.signUp(name.trim(), email.trim(), pw, tutor);
      else await b.signIn(email.trim(), pw);
      const back = sessionStorage.getItem('afterAuth');
      sessionStorage.removeItem('afterAuth');
      if (back) go(back, true);
    } catch (x) {
      setErr(a(errKey(x)));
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
        onChange={(v) => setMode(v as 'in' | 'up')}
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
          <input type="password" value={pw} onChange={(e) => setPw(e.target.value)} autoComplete={mode === 'up' ? 'new-password' : 'current-password'} dir="ltr" />
          {mode === 'up' && <small className="muted">{a('pwHint')}</small>}
        </label>
        {mode === 'up' && (
          <>
            <label className="chk">
              <input type="checkbox" checked={tutor} onChange={(e) => setTutor(e.target.checked)} />
              <span>{a('iTeach')}</span>
            </label>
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
        <div className="access-row">
          <Eyebrow>{a('access')}</Eyebrow>
          <span className={acc.has ? 'ok-text' : 'bad-text'}>
            {staff ? a('fullAccess') : acc.has ? `${a(acc.trial ? 'trialUntil' : 'paidUntil')} ${fmtDate(acc.until, lang)}` : a('noAccess')}
          </span>
        </div>
      </Panel>
      <div className="acc-links reveal">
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
