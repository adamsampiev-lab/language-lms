// The student's inbox (owner 2026-12-30), the one place for everything from the tutor: homework to do
// (the nearest date first), then invitations, sent and checked works and finished homework, newest first. Opening the page marks everything as read; the tutor sees that at the invitation.
import { useEffect, useRef, useState } from 'react';
import { backend, joinLive, useLive, type Assignment, type Message, type Submission } from '../backend';
import { fmtDate, fmtTime, useA } from '../acc-strings';
import { useI18n } from '../i18n';
import { go } from '../router';
import { lessonOn } from '../running';
import type { Question } from '../commission';
import { refreshQuestions, refreshReplies, useMyTasks, useStudentInbox } from '../work';
import { useProgress } from '../store';
import { TaskCard, taskState } from '../components/Assign';
import { unlockSound } from '../audio';
import { SubItems, SubTitle } from './Inbox';
import { Icon } from '../components/ui';
import { Crumbs, Panel, Shell } from '../components/shell';

export function StudentInbox() {
  const a = useA();
  const { t } = useI18n();
  const { messages, replies, seen, ask } = useStudentInbox();
  const tasks = useMyTasks();
  const prog = useProgress();
  const ticks = (x: Assignment) => prog.hw[`${x.unit}/${x.lesson}`] ?? [];
  const card = (x: Assignment) => <TaskCard t={x} ticks={ticks(x)} onOpen={() => go(`/lesson/${x.unit}/${x.lesson}?s=${x.step}`)} />;
  const todo = (tasks ?? []).filter((x) => !taskState(x, ticks(x)).done).sort((x, y) => (x.due ?? Infinity) - (y.due ?? Infinity));
  const fresh = useRef(new Set<string>()); // what was new when the page was opened keeps its mark
  const known = useRef(false);
  const news = (replies ?? []).filter((x) => x.status === 'checked' && (x.checkedAt ?? 0) > seen);
  messages?.forEach((m) => !m.readAt && fresh.current.add(m.id));
  news.forEach((x) => fresh.current.add(x.id));
  useEffect(() => (refreshReplies(), refreshQuestions(), undefined), []);
  const unread = (messages ?? []).filter((m) => !m.readAt).map((m) => m.id);
  useEffect(() => {
    if (unread.length) backend().then((b) => unread.forEach((id) => b.readMessage(id).catch(() => {})));
  }, [unread.join()]); // eslint-disable-line react-hooks/exhaustive-deps
  useEffect(() => {
    if (!news.length || known.current) return;
    known.current = true;
    backend()
      .then((b) => b.setInboxSeen())
      .then(refreshReplies, () => {});
  }, [news.length]);
  const items = [
    ...(messages ?? []).map((m) => ({ at: m.at, id: m.id, own: false, el: <Invitation m={m} fresh={fresh.current.has(m.id)} /> })),
    ...(replies ?? []).map((s) => ({ at: s.checkedAt ?? s.at, id: s.id, own: false, el: <Reply s={s} fresh={fresh.current.has(s.id)} /> })),
    ...(tasks ?? []).filter((x) => !todo.includes(x)).map((x) => ({ at: x.createdAt, id: x.id, own: true, el: card(x) })),
  ]
    .sort((x, y) => y.at - x.at)
    .slice(0, 50);
  return (
    <Shell>
      <Crumbs items={[[t('home'), '/'], [a('account'), '/account'], [a('inbox')]]} />
      <h1 className="display page-title">{a('inbox')}</h1>
      {!messages || !replies || !tasks ? (
        <div className="loading" />
      ) : items.length + todo.length + ask.length === 0 ? (
        <p className="muted">{a('inNone')}</p>
      ) : (
        <>
          {ask.length > 0 && (
            <div className="cards-col">
              {ask.map((q) => (
                <Panel key={q.id} className="stack sub-card msg-card">
                  <Ask q={q} />
                </Panel>
              ))}
            </div>
          )}
          {todo.length > 0 && (
            <>
              <h2 className="h2">{a('inTodo')}</h2>
              <div className="cards-col">
                {todo.map((x) => (
                  <div key={x.id}>{card(x)}</div>
                ))}
              </div>
              {items.length > 0 && <h2 className="h2">{a('inRest')}</h2>}
            </>
          )}
          <div className="cards-col">
            {items.map((x) =>
              x.own ? (
                <div key={x.id}>{x.el}</div>
              ) : (
                <Panel key={x.id} className="stack sub-card msg-card">
                  {x.el}
                </Panel>
              ),
            )}
          </div>
        </>
      )}
    </Shell>
  );
}

function Head({ icon, title, sub, at, fresh }: { icon: string; title: string; sub: React.ReactNode; at: number; fresh: boolean }) {
  const a = useA();
  const { lang } = useI18n();
  return (
    <div className="msg-head">
      <Icon name={icon} />
      <span className="sub-t">
        <b>{title}</b>
        <small className="muted">{sub}</small>
        <small className="muted">
          {fmtDate(at, lang)}, {fmtTime(at, lang)}
        </small>
      </span>
      {fresh && <span className="st-tag on">{a('inFresh')}</span>}
    </div>
  );
}

/** Was the lesson as recorded; was a planned one held. The tutor does not see the answer. */
function Ask({ q }: { q: Question }) {
  const a = useA();
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState(false);
  const say = async (ans: 'yes' | 'no' | 'other' | 'none') => {
    setBusy(true);
    setErr(false);
    try {
      await (await backend()).answerLesson({ id: q.id, kind: q.kind, classId: q.classId, tutorUid: q.tutorUid, ans, on: q.on });
      refreshQuestions();
    } catch {
      setErr(true);
      setBusy(false);
    }
  };
  const buttons = q.kind === 'time' ? ([['yes', 'askYes'], ['no', 'askNo']] as const) : ([['other', 'askOther'], ['none', 'askNone']] as const);
  return (
    <>
      <Head icon="calendar" title={a(q.kind === 'time' ? 'askTime' : 'askPlan')} at={q.on} fresh={false} sub={<>{a('itsTutor')}: <bdi>{q.tutorName}</bdi></>} />
      <span>{q.kind === 'time' ? a('askTimeT').replace('{n}', String(q.min)) : a('askPlanT')}</span>
      <div className="btn-row cm-pay">
        {buttons.map(([k, label], i) => (
          <button key={k} className={`btn small ${q.kind === 'time' && !i ? '' : 'ghost'}`} disabled={busy} onClick={() => say(k)}>
            {a(label)}
          </button>
        ))}
      </div>
      <small className="muted">{a('askWho')}</small>
      {err && <p className="form-err">{a('errUnknown')}</p>}
    </>
  );
}

function Invitation({ m, fresh }: { m: Message; fresh: boolean }) {
  const a = useA();
  const live = useLive();
  const on = lessonOn(m);
  const inside = live.following?.code === m.code;
  return (
    <>
      <Head icon="video" title={a('inInvite')} at={m.at} fresh={fresh} sub={<>{a('inFrom')} <bdi>{m.tutorName}</bdi></>} />
      {inside ? (
        <p className="form-ok">✓ {a('inNow')}</p>
      ) : on ? (
        <div className="msg-join">
          <span className="msg-code" dir="ltr">
            {m.code}
          </span>
          <button className="btn" onClick={() => (unlockSound(), joinLive(m.code))}>
            <Icon name="video" /> {a('enterLesson')}
          </button>
        </div>
      ) : (
        on === false && <span className="muted small">{a('inOver')}</span>
      )}
    </>
  );
}

/** A work the student sent: waiting, or checked with the tutor's mark and comment. */
function Reply({ s, fresh }: { s: Submission; fresh: boolean }) {
  const a = useA();
  const [open, setOpen] = useState(false);
  const done = s.status === 'checked';
  return (
    <>
      <Head icon={done ? 'check' : 'send'} title={a(done ? 'checkedBy' : 'waitCheck')} at={s.checkedAt ?? s.at} fresh={fresh} sub={<SubTitle s={s} />} />
      {s.grade && (
        <span className="sub-grade">
          {a('grade')}: <b>{s.grade}</b>
        </span>
      )}
      {s.comment && (
        <span className="sub-comment" dir="auto">
          {s.comment}
        </span>
      )}
      <button className="btn small ghost" aria-expanded={open} onClick={() => setOpen(!open)}>
        {a(open ? 'close' : 'openWork')}
      </button>
      {open && <SubItems s={s} link />}
    </>
  );
}
