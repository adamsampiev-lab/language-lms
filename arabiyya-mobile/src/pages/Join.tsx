// #/join/K7M2QX: the link a tutor sends. Signs the student in first if needed, then follows the lesson.
import { useEffect, useState } from 'react';
import { joinLive, useAccount } from '../backend';
import { useA } from '../acc-strings';
import { go } from '../router';
import { Panel, Shell } from '../components/shell';

export function Join({ code }: { code: string }) {
  const a = useA();
  const { ready, user } = useAccount();
  const [bad, setBad] = useState(false);
  useEffect(() => {
    if (!ready) return;
    if (!user) {
      sessionStorage.setItem('afterAuth', `/join/${code}`);
      go('/account', true);
      return;
    }
    joinLive(code).then((ok) => (ok ? undefined : setBad(true)));
  }, [ready, user, code]);
  return <Shell>{bad ? <Panel><p className="form-err">{a('badCode')}</p></Panel> : <div className="loading" />}</Shell>;
}
