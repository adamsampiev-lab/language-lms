// The short lines under the rows of the profile: how many students, what waits.
// Each number is asked separately; one that could not be read is simply not shown.
import { useEffect, useState } from 'react';
import { backend, isBoss, type Profile } from './backend';
import { isWaiting } from './components/Pay';

export interface Facts {
  students?: number;
  groups?: number;
  waiting?: number;
}
let kept: { uid: string; at: number; f: Facts } = { uid: '', at: 0, f: {} };

export function useFacts(p: Profile): Facts {
  const [f, setF] = useState<Facts>(kept.uid === p.uid ? kept.f : {});
  const { uid, role } = p;
  const boss = isBoss(p);
  useEffect(() => {
    if (role === 'student' || (kept.uid === uid && Date.now() - kept.at < 60000)) return;
    let on = true;
    kept = { uid, at: Date.now(), f: kept.uid === uid ? kept.f : {} };
    const put = (x: Facts) => {
      if (kept.uid === uid) kept.f = { ...kept.f, ...x };
      if (on) setF((v) => ({ ...v, ...x }));
    };
    void backend().then((b) => {
      const none = () => {};
      const users = b.listUsers(boss);
      users.then((l) => {
        put({ students: l.filter((u) => u.tutorUid === uid).length });
        if (boss) put({ waiting: l.filter((u) => u.role === 'student' && isWaiting(u)).length });
      }, none);
      b.listGroups().then((l) => put({ groups: l.filter((g) => g.tutorUid === uid).length }), none);
    });
    return () => void (on = false);
  }, [uid, role, boss]);
  return f;
}
