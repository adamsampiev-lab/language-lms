// «Во входящие»: the tutor sends the lesson code to own students inside the app (owner 2026-12-30).
// Whoever the lesson was started for is ticked already; next to a name: sent / read.
import { useEffect, useState } from 'react';
import { backend, useAccount, useLiveWho, type Group, type LiveDoc, type Message, type Profile } from '../backend';
import { classMembers } from '../running';
import { useA } from '../acc-strings';
import { Icon } from './ui';

export function SendInbox({ doc }: { doc: LiveDoc }) {
  const a = useA();
  const { user } = useAccount();
  const who = useLiveWho();
  const [students, setStudents] = useState<Profile[] | null>(null);
  const [groups, setGroups] = useState<Group[]>([]);
  const [sent, setSent] = useState<Message[]>([]);
  const [on, setOn] = useState<string[]>([]);
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState(false);
  const me = user?.uid ?? '';
  useEffect(() => {
    let stop = false;
    let off = () => {};
    backend().then(async (b) => {
      if (stop) return;
      off = b.watchMessages(setSent, doc.code);
      const [u, g] = await Promise.all([b.listUsers().catch(() => []), b.listGroups().catch(() => [])]);
      if (stop) return;
      const mine = u.filter((x) => x.role === 'student' && x.tutorUid === me);
      const plan = doc.classId ? classMembers(doc.classId) : [];
      const here = who.filter((w) => w.on).map((w) => w.uid);
      setStudents(mine);
      setGroups(g.filter((x) => x.tutorUid === me && mine.some((s) => s.groups.includes(x.id))));
      setOn(mine.filter((s) => (plan.includes(s.uid) || (!!doc.groupId && s.groups.includes(doc.groupId))) && !here.includes(s.uid)).map((s) => s.uid));
    });
    return () => ((stop = true), off());
  }, [doc.code, me]); // eslint-disable-line react-hooks/exhaustive-deps
  if (!students) return <div className="loading small" />;
  if (!students.length) return <p className="muted small">{a('toInboxNobody')}</p>;
  const flip = (ids: string[], yes: boolean) => setOn(yes ? [...new Set([...on, ...ids])] : on.filter((x) => !ids.includes(x)));
  const send = async () => {
    setBusy(true);
    setErr(false);
    const b = await backend();
    const r = await Promise.all(on.map((uid) => b.sendInvite(doc.code, uid).then(() => '', () => uid)));
    const left = r.filter(Boolean);
    setOn(left); // the ones that failed stay ticked
    setErr(left.length > 0);
    setBusy(false);
  };
  return (
    <div className="send-inbox stack">
      <b>{a('toInboxWho')}</b>
      {groups.length > 0 && (
        <div className="btn-row">
          {groups.map((g) => {
            const ids = students.filter((s) => s.groups.includes(g.id)).map((s) => s.uid);
            const all = ids.every((x) => on.includes(x));
            return (
              <button key={g.id} className={`btn small ghost ${all ? 'on' : ''}`} aria-pressed={all} onClick={() => flip(ids, !all)}>
                <Icon name={all ? 'check' : 'users'} /> {g.name}
              </button>
            );
          })}
        </div>
      )}
      <div className="assign-list">
        {students.map((s) => {
          const m = sent.find((x) => x.studentUid === s.uid);
          return (
            <label key={s.uid} className="chk">
              <input type="checkbox" checked={on.includes(s.uid)} onChange={(e) => flip([s.uid], e.target.checked)} />
              <span className="si-name">{s.name || s.email}</span>
              {m && <small className={m.readAt ? 'ok-text' : 'muted'}>{a(m.readAt ? 'toInboxRead' : 'toInboxSent')}</small>}
            </label>
          );
        })}
      </div>
      <button className="btn block si-go" disabled={busy || !on.length} onClick={send}>
        <Icon name="send" /> {a('toInboxGo')} {on.length > 0 && `(${on.length})`}
      </button>
      {err && <p className="form-err">{a('errUnknown')}</p>}
      <small className="muted">{a('toInboxHint')}</small>
    </div>
  );
}
