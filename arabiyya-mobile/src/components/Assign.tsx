// Homework for one student: the tutor picks students, a due date and a note; the student sees it
// in "My homework" and the ticks come back to the tutor's Students page by themselves.
import { useEffect, useState } from 'react';
import { backend, useAccount, type Assignment, type Group, type Profile } from '../backend';
import { fmtDate, useA } from '../acc-strings';
import { useI18n } from '../i18n';
import type { L } from '../types';
import { useLessonLabel } from '../content';
import { Icon } from './ui';

export function AssignBox({ unit, lesson, step, title, items }: { unit: string; lesson: number; step: number; title: string; items: L[] }) {
  const a = useA();
  const { user } = useAccount();
  const [open, setOpen] = useState(false);
  const [list, setList] = useState<Profile[] | null>(null);
  const [pick, setPick] = useState<string[]>([]);
  const [due, setDue] = useState(() => new Date(Date.now() + 7 * 86400000).toISOString().slice(0, 10));
  const [note, setNote] = useState('');
  const [msg, setMsg] = useState('');
  const [err, setErr] = useState('');
  const [busy, setBusy] = useState(false);
  const [groups, setGroups] = useState<Group[]>([]);
  useEffect(() => {
    if (open && !list) {
      backend()
        .then((b) => b.listUsers())
        .then((u) => setList(u.filter((x) => x.role === 'student')), () => setList([]));
      backend()
        .then((b) => b.listGroups())
        .then(setGroups, () => {});
    }
  }, [open, list]);
  if (!user || user.role === 'student') return null;
  if (!open)
    return (
      <button className="btn block" onClick={() => setOpen(true)}>
        <Icon name="person" /> {a('assign')}
      </button>
    );
  const mine = (list ?? []).filter((x) => x.tutorUid === user.uid);
  const rest = (list ?? []).filter((x) => x.tutorUid !== user.uid);
  const toggle = (uid: string) => setPick(pick.includes(uid) ? pick.filter((x) => x !== uid) : [...pick, uid]);
  const send = async () => {
    setErr('');
    setMsg('');
    if (!pick.length) return setErr(a('pickStudent'));
    setBusy(true);
    try {
      const b = await backend();
      const end = due ? new Date(due + 'T23:59:00').getTime() : null;
      for (const uid of pick) {
        const st = list!.find((x) => x.uid === uid)!;
        await b.createAssignment({ tutorUid: user.uid, tutorName: user.name, studentUid: uid, studentName: st.name, unit, lesson, step, title, items, due: end, note: note.trim().slice(0, 500) });
      }
      setMsg(`${a('assigned')} ${pick.length}`);
      setPick([]);
      setNote('');
    } catch {
      setErr(a('errUnknown'));
    } finally {
      setBusy(false);
    }
  };
  const Row = ({ p }: { p: Profile }) => (
    <label className="chk assign-st">
      <input type="checkbox" checked={pick.includes(p.uid)} onChange={() => toggle(p.uid)} />
      <span>
        {p.name} <small className="muted">{p.email}</small>
      </span>
    </label>
  );
  return (
    <div className="assign-box stack">
      <strong>{a('assign')}</strong>
      <span className="muted small">{a('assignWho')}</span>
      {list === null ? (
        <div className="loading" />
      ) : list.length === 0 ? (
        <p className="muted small">{a('noStudents')}</p>
      ) : (
        <div className="assign-list">
          {groups.length > 0 && <small className="eyebrow">{a('groups')}</small>}
          {groups.map((g) => {
            const ids = (list ?? []).filter((x) => x.groups.includes(g.id)).map((x) => x.uid);
            const all = ids.length > 0 && ids.every((id) => pick.includes(id));
            return (
              <label key={g.id} className="chk assign-st">
                <input type="checkbox" checked={all} disabled={!ids.length} onChange={() => setPick(all ? pick.filter((x) => !ids.includes(x)) : [...new Set([...pick, ...ids])])} />
                <span>
                  <Icon name="users" /> {g.name} <small className="muted">({ids.length})</small>
                </span>
              </label>
            );
          })}
          {mine.length > 0 && <small className="eyebrow">{a('myStudents')}</small>}
          {mine.map((p) => (
            <Row key={p.uid} p={p} />
          ))}
          {rest.length > 0 && mine.length > 0 && <small className="eyebrow">{a('otherStudents')}</small>}
          {rest.map((p) => (
            <Row key={p.uid} p={p} />
          ))}
        </div>
      )}
      <label className="fld">
        <span>{a('due')}</span>
        <input type="date" value={due} onChange={(e) => setDue(e.target.value)} />
      </label>
      <label className="fld">
        <span>{a('tutorNote')}</span>
        <textarea rows={2} dir="auto" value={note} onChange={(e) => setNote(e.target.value)} />
      </label>
      {err && <p className="form-err">{err}</p>}
      {msg && <p className="form-ok">{msg}</p>}
      <div className="btn-row">
        <button className="btn" disabled={busy} onClick={send}>
          {a('assignBtn')}
        </button>
        <button className="btn text" onClick={() => setOpen(false)}>
          ✕
        </button>
      </div>
    </div>
  );
}

/** Done / overdue / to do, from the ticks. */
export function taskState(t: Assignment, ticks: number[]) {
  const done = t.items.length > 0 && t.items.every((_, i) => ticks.includes(i));
  const late = !done && !!t.due && t.due < Date.now();
  return { done, late, n: t.items.filter((_, i) => ticks.includes(i)).length };
}

export function TaskCard({ t, ticks, onOpen, onRemove, showStudent }: { t: Assignment; ticks: number[]; onOpen?: () => void; onRemove?: () => void; showStudent?: boolean }) {
  const a = useA();
  const { lang, tx } = useI18n();
  const s = taskState(t, ticks);
  const label = useLessonLabel(t.unit, t.lesson, t.title);
  return (
    <div className={`task-card ${s.done ? 'done' : s.late ? 'late' : ''}`}>
      <div className="task-top">
        <strong>{label}</strong>
        <span className={`st-tag ${s.done ? 'on' : ''} ${s.late ? 'late' : ''}`}>{a(s.done ? 'stDone' : s.late ? 'stLate' : 'stOpen')}</span>
      </div>
      <span className="muted small">
        {showStudent ? t.studentName : `${a('from')}: ${t.tutorName}`} · {t.due ? `${a('due')}: ${fmtDate(t.due, lang)}` : a('noDue')} · {s.n}/{t.items.length}{s.done && ' ✓'}
      </span>
      {t.note && <p className="task-note">{t.note}</p>}
      <ul className="task-items">
        {t.items.map((it, i) => (
          <li key={i} className={ticks.includes(i) ? 'on' : ''}>
            <Icon name={ticks.includes(i) ? 'checkcircle' : 'circle'} /> {tx(it)}
          </li>
        ))}
      </ul>
      <div className="btn-row">
        {onOpen && (
          <button className="btn small" onClick={onOpen}>
            {a('openTask')} <Icon name="arrow" />
          </button>
        )}
        {onRemove && (
          <button className="btn small text danger" onClick={onRemove}>
            {a('remove')}
          </button>
        )}
      </div>
    </div>
  );
}
