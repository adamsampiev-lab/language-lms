// One field for both codes (owner 2026-12-27): a lesson code joins the lesson, a tutor's invitation
// code opens the invitation. The student does not have to know which one it is.
import { useState } from 'react';
import { backend, joinLive, normCode, useAccount } from '../backend';
import { useA } from '../acc-strings';
import { unlockSound } from '../audio';
import { go } from '../router';

/** 'lesson' = joined, an invitation = found, null = neither. */
export async function tryCode(code: string) {
  if (await joinLive(code)) return 'lesson' as const;
  return (await backend()).getInvite(code);
}

export function CodeField() {
  const a = useA();
  const { user } = useAccount();
  const [code, setCode] = useState('');
  const [err, setErr] = useState('');
  const [busy, setBusy] = useState(false);
  return (
    <>
      <form
        className="code-form"
        onSubmit={async (e) => {
          e.preventDefault();
          setErr('');
          if (!user) {
            sessionStorage.setItem('afterAuth', '/live');
            return go('/account');
          }
          unlockSound();
          setBusy(true);
          const r = await tryCode(code).catch(() => null);
          setBusy(false);
          if (!r) setErr(a('anyCodeBad'));
          else if (r !== 'lesson') go(`/invite/${r.code}`);
        }}
      >
        <input className="code-input" dir="ltr" autoCapitalize="characters" autoComplete="off" aria-label={a('anyCode')} placeholder="ABC123" value={code} onChange={(e) => setCode(normCode(e.target.value))} />
        <button className="btn" disabled={busy || code.length !== 6}>
          {a('joinLesson')}
        </button>
      </form>
      {err && (
        <p className="form-err" role="alert">
          {err}
        </p>
      )}
    </>
  );
}
