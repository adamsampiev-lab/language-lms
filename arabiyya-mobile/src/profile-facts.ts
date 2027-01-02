// The short lines under the rows of the profile: how many students, what waits, what is due.
// Each number is asked separately; one that could not be read is simply not shown.
import { useEffect, useState } from 'react';
import { backend, isBoss, type Profile } from './backend';
import { account, monthOf, paidFor } from './commission';
import { isWaiting } from './components/Pay';

export interface Facts {
  students?: number;
  groups?: number;
  users?: number;
  waiting?: number;
  signups?: number; // requests of new students that wait for a group
  due?: number; // the admin: what all tutors owe this month; a tutor: own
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
        if (boss) put({ users: l.length, waiting: l.filter((u) => u.role === 'student' && isWaiting(u)).length });
      }, none);
      let off = () => {};
      off = b.watchSignups((l) => (put({ signups: l.filter((x) => !x.gid).length }), setTimeout(() => off())));
      b.listGroups().then((l) => put({ groups: l.filter((g) => g.tutorUid === uid).length }), none);
      Promise.all([b.lessonTimes(), b.listTerms(), b.listBills(), role === 'admin' ? users : []]).then(([times, terms, bills, all]) => {
        const month = monthOf(Date.now());
        const admins = all.filter((u) => u.role === 'admin').map((u) => u.uid);
        const tutors = role === 'admin' ? [...new Set(times.map((l) => l.tutorUid))].filter((t) => !admins.includes(t)) : [uid];
        put({ due: tutors.reduce((n, t) => n + Math.max(0, account(times.filter((l) => l.tutorUid === t), terms[t] ?? [], month).sum - paidFor(bills, t, month)), 0) });
      }, none);
    });
    return () => void (on = false);
  }, [uid, role, boss]);
  return f;
}
