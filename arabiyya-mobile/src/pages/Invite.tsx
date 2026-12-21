// #/invite/AB7K2Q: a tutor's invitation. The student signs up (or in) and is tied to this tutor
// (and put in the group, for a group invitation). Tutors and the admin see only an explanation.
import { useEffect, useState } from 'react';
import { backend, useAccount, type Invite as Inv } from '../backend';
import { useA } from '../acc-strings';
import { go } from '../router';
import { Icon } from '../components/ui';
import { Panel, Shell } from '../components/shell';

export function Invite({ code }: { code: string }) {
  const a = useA();
  const { ready, user } = useAccount();
  const [inv, setInv] = useState<Inv | null | undefined>(undefined);
  const [busy, setBusy] = useState(false);
  const [done, setDone] = useState(false);
  useEffect(() => {
    backend()
      .then((b) => b.getInvite(code.toUpperCase()))
      .then(setInv, () => setInv(null));
  }, [code]);
  if (!ready || inv === undefined) return <Shell><div className="loading" /></Shell>;
  if (!inv)
    return (
      <Shell>
        <Panel>
          <p className="form-err">{a('badInvite')}</p>
        </Panel>
      </Shell>
    );
  const already = user?.tutorUid === inv.tutorUid && (!inv.groupId || user.groups.includes(inv.groupId));
  const accept = async () => {
    setBusy(true);
    await (await backend()).acceptInvite(inv).catch(() => {});
    setBusy(false);
    setDone(true);
  };
  return (
    <Shell>
      <Panel className="invite-card reveal">
        <span className="feature-icon">
          <Icon name="person" />
        </span>
        <h1 className="display page-title">{a('inviteTitle')}</h1>
        <p className="lead">
          {a('inviteFrom')} <b>{inv.tutorName}</b>
          {inv.groupId && (
            <>
              {' '}
              · {a('group')} <b>«{inv.groupName}»</b>
            </>
          )}
        </p>
        {!user ? (
          <>
            <p className="muted">{a('inviteSignUp')}</p>
            <button className="btn block glow" onClick={() => (sessionStorage.setItem('afterAuth', `/invite/${code}`), go('/account'))}>
              {a('signUp')} / {a('signIn')}
            </button>
          </>
        ) : user.role !== 'student' ? (
          <p className="muted">{a('inviteForStudents')}</p>
        ) : done || already ? (
          <>
            <p className="form-ok">✓ {a('inviteDone')} {inv.tutorName}</p>
            <button className="btn block" onClick={() => go('/')}>
              {a('toCourse')}
            </button>
          </>
        ) : (
          <>
            {user.tutorUid && user.tutorUid !== inv.tutorUid && <p className="muted small">{a('inviteSwitch')}</p>}
            <button className="btn block glow" disabled={busy} onClick={accept}>
              {a('inviteAccept')}
            </button>
          </>
        )}
      </Panel>
    </Shell>
  );
}
