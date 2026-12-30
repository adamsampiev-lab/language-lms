// The student's inbox (owner 2026-12-30): the tutor's invitations to lessons and checked homework,
// newest first. Opening the page marks everything as read; the tutor sees that at the invitation.
import { useEffect, useRef } from 'react';
import { backend, joinLive, useLive, type Message, type Submission } from '../backend';
import { fmtDate, fmtTime, useA } from '../acc-strings';
import { useI18n } from '../i18n';
import { go } from '../router';
import { lessonOn } from '../running';
import { refreshReplies, useStudentInbox } from '../work';
import { unlockSound } from '../audio';
import { SubTitle } from './Inbox';
import { Icon } from '../components/ui';
import { Crumbs, Panel, Shell } from '../components/shell';

export function StudentInbox() {
  const a = useA();
  const { t } = useI18n();
  const { messages, replies, seen } = useStudentInbox();
  const fresh = useRef(new Set<string>()); // what was new when the page was opened keeps its mark
  const known = useRef(false);
  const news = (replies ?? []).filter((x) => (x.checkedAt ?? 0) > seen);
  messages?.forEach((m) => !m.readAt && fresh.current.add(m.id));
  news.forEach((x) => fresh.current.add(x.id));
  useEffect(() => void refreshReplies(), []);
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
    ...(messages ?? []).map((m) => ({ at: m.at, id: m.id, el: <Invitation m={m} fresh={fresh.current.has(m.id)} /> })),
    ...(replies ?? []).map((s) => ({ at: s.checkedAt ?? s.at, id: s.id, el: <Reply s={s} fresh={fresh.current.has(s.id)} /> })),
  ]
    .sort((x, y) => y.at - x.at)
    .slice(0, 50);
  return (
    <Shell>
      <Crumbs items={[[t('home'), '/'], [a('account'), '/account'], [a('inbox')]]} />
      <h1 className="display page-title">{a('inbox')}</h1>
      {!messages || !replies ? (
        <div className="loading" />
      ) : items.length === 0 ? (
        <p className="muted">{a('inNone')}</p>
      ) : (
        <div className="cards-col">
          {items.map((x) => (
            <Panel key={x.id} className="stack sub-card msg-card">
              {x.el}
            </Panel>
          ))}
        </div>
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
            <Icon name="video" /> {a('connect')}
          </button>
        </div>
      ) : (
        on === false && <span className="muted small">{a('inOver')}</span>
      )}
    </>
  );
}

function Reply({ s, fresh }: { s: Submission; fresh: boolean }) {
  const a = useA();
  return (
    <>
      <Head icon="check" title={a('checkedBy')} at={s.checkedAt ?? s.at} fresh={fresh} sub={<SubTitle s={s} />} />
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
      <button className="btn small ghost" onClick={() => go('/tasks?f=replies')}>
        {a('openWork')}
      </button>
    </>
  );
}
