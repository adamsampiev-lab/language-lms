// «Урок по коду» and «Начать занятие сейчас» are one page (owner 2027-01-01). The tutor presses a student,
// a group or «Новый ученик» and the lesson starts inside the app; the video call comes after it, by its own
// button (CallSheet). The student sees one button «Войти в урок» or the field for a code.
import { useEffect, useState } from 'react';
import { accountReady, backend, joinLive, startLive, tutorCard, useAccount, useLive, type Group, type LiveDoc, type Profile, type StartOpts } from '../backend';
import { unlockSound } from '../audio';
import { setCall, useCall } from '../calls';
import { dayKey, openUrl, upcoming, useClasses } from '../classes';
import { useA } from '../acc-strings';
import { go } from '../router';
import { useRunning } from '../running';
import { CodeField } from './CodeField';
import { LinkPick, ShareCode } from './CallSheet';
import { OccCard } from './Week';
import { Icon } from './ui';
import { Panel } from './shell';

const common = () => /^#?\/?(\?.*)?$|^#\/(course|book|unit|lesson|words|grammar|forms)/.test(location.hash);
/** Starts a lesson. Only a calendar lesson takes the saved call link; without a page of its own it opens on the first page. */
export async function begin(groupId: string, opts: StartOpts) {
  setCall({ step: '' });
  const me = await accountReady();
  const room = me && opts.classId ? ((await tutorCard(me.uid).catch(() => null))?.room ?? '') : '';
  await startLive(room, groupId, opts);
  if (!opts.route && !common()) go('/');
}

/** The student: a lesson is on, one button. */
export function JoinCard() {
  const a = useA();
  const r = useRunning()[0];
  const live = useLive();
  const { user } = useAccount();
  const [busy, setBusy] = useState(false);
  if (!r || live.following || user?.role !== 'student') return null;
  return (
    <Panel className="lesson-on">
      <h2>{a('lessonOn')}</h2>
      <p className="muted">
        {r.title ? `${r.title}. ` : ''}
        {a('tutorWaits').replace('{x}', r.doc.tutorName)}
      </p>
      <button
        className="btn block big-start"
        disabled={busy}
        onClick={() => {
          unlockSound();
          setBusy(true);
          void joinLive(r.code).finally(() => setBusy(false));
        }}
      >
        {a('enterLesson')}
      </button>
    </Panel>
  );
}

export function StudentLive() {
  const a = useA();
  const live = useLive();
  const { user } = useAccount();
  const on = useRunning().length > 0;
  if (live.following)
    return (
      <Panel className="lesson-on">
        <h2>{a('youIn')}</h2>
        <button className="btn block big-start" onClick={() => go('/')}>
          {a('toLessons')}
        </button>
      </Panel>
    );
  return (
    <>
      <JoinCard />
      <Panel className="join-card">
        <b>{a(on ? 'orCode' : 'haveCode')}</b>
        <CodeField />
        {!user && <p className="muted small">{a('signInFirst')}</p>}
      </Panel>
    </>
  );
}

export function TutorLive() {
  const live = useLive();
  return live.hosting ? <Now doc={live.hosting} /> : <StartList />;
}

function Now({ doc }: { doc: LiveDoc }) {
  const a = useA();
  return (
    <Panel className="lesson-on">
      <h2>{a('lessonOn')}</h2>
      {doc.title ? <p className="muted">{doc.title}</p> : <ShareCode doc={doc} />}
      <button className="btn block big-start" onClick={() => (doc.meetingUrl ? openUrl(doc.meetingUrl) : setCall({ step: 'plat' }))}>
        <Icon name="video" /> {a('openCall')}
      </button>
      <button className="btn text" onClick={() => go('/')}>
        {a('toLessons')}
      </button>
    </Panel>
  );
}

function StartList() {
  const a = useA();
  const { user } = useAccount();
  const me = user!.uid;
  const plans = useClasses();
  const running = useRunning();
  const [students, setStudents] = useState<Profile[] | null>(null);
  const [groups, setGroups] = useState<Group[]>([]);
  const [q, setQ] = useState('');
  const [tab, setTab] = useState<'one' | 'groups'>('one');
  const [busy, setBusy] = useState('');
  const [err, setErr] = useState(false);
  useEffect(() => {
    backend().then((b) => {
      b.listUsers().then((l) => setStudents(l.filter((u) => u.role === 'student' && u.tutorUid === me).sort((x, y) => x.name.localeCompare(y.name))), () => setStudents([]));
      b.listGroups().then((l) => setGroups(l.filter((g) => g.tutorUid === me)), () => {});
    });
  }, [me]);
  const now = Date.now();
  const next = upcoming((plans ?? []).filter((c) => c.tutorUid === me), now, now + 86400000).find((o) => dayKey(o.at) === dayKey(now) && o.at + o.c.minutes * 60000 > now);
  const start = async (key: string, groupId: string, opts: StartOpts) => {
    if (busy) return;
    setBusy(key);
    setErr(false);
    try {
      await begin(groupId, opts);
    } catch {
      setErr(true);
    }
    setBusy('');
  };
  const find = q.trim().toLowerCase();
  const fits = (s: string) => !find || s.toLowerCase().includes(find);
  const going = running[0];
  const row = (key: string, icon: string, title: string, sub: string, groupId: string, opts: StartOpts) => (
    <div key={key} className="pf-item">
      <button className="pf-row" disabled={!!busy || !!going} onClick={() => void start(key, groupId, opts)}>
        <Icon name={icon} />
        <span className="pf-t">
          <b dir="auto">{title}</b>
          <small>{sub}</small>
        </span>
        <b className="start-go">{a('startGo')}</b>
      </button>
    </div>
  );
  return (
    <>
      {going && <p className="cut-note">{a('endFirst')}</p>}
      {next && (
        <div className="start-next">
          <OccCard o={next} staff onEdit={() => go(`/calendar?edit=${next.c.id}`)} />
        </div>
      )}
      <h2 className="pf-cap">{a(next ? 'orWho' : 'withWho')}</h2>
      <div className="fm-tabs n2 who-tabs" role="tablist">
        {(['one', 'groups'] as const).map((k) => (
          <button key={k} role="tab" aria-selected={tab === k} className={tab === k ? 'on' : ''} onClick={() => (setTab(k), setQ(''))}>
            {a(k === 'one' ? 'tabStudents' : 'tabGroups')}
          </button>
        ))}
      </div>
      {(tab === 'one' ? (students?.length ?? 0) : groups.length) > 8 && <input className="search" type="search" aria-label={a('withWho')} placeholder="🔍" value={q} onChange={(e) => setQ(e.target.value)} />}
      {students === null ? (
        <div className="loading" />
      ) : (
        <div className="pf-list start-list">
          {tab === 'one' && students.filter((s) => fits(`${s.name} ${s.email}`)).map((s) => row(s.uid, 'person', s.name || s.email, a('roleStudent'), '', { title: s.name || s.email, student: s.uid }))}
          {tab === 'groups' && groups
            .filter((g) => fits(g.name))
            .map((g) => row(g.id, 'users', g.name, `${a('kindGroup')}, ${a('pfStudents').toLowerCase()}: ${students.filter((s) => s.groups.includes(g.id)).length}`, g.id, { title: g.name, running: g.live }))}
          {tab === 'one' && row('new', 'plus', a('newStudent'), a('byCode'), '', {})}
          {tab === 'groups' && (
            <div className="pf-item">
              <button className="pf-row" onClick={() => go('/students')}>
                <Icon name="plus" />
                <span className="pf-t">
                  <b>{a('newGroup')}</b>
                  {!groups.length && <small>{a('noGroups')}</small>}
                </span>
                <span className="pf-go" aria-hidden="true" />
              </button>
            </div>
          )}
        </div>
      )}
      {err && <p className="form-err">{a('errUnknown')}</p>}
      <MyLink uid={me} />
    </>
  );
}

/** The saved call link of calendar lessons: shown in one line, changed here or during a lesson. */
function MyLink({ uid }: { uid: string }) {
  const a = useA();
  const { step } = useCall();
  const [room, setRoom] = useState<string | undefined>(undefined);
  useEffect(() => void tutorCard(uid, true).then((c) => setRoom(c?.room ?? ''), () => setRoom('')), [uid]);
  if (!room && !step) return null;
  if (step)
    return (
      <Panel className="call-inline">
        <LinkPick keep onDone={(url, open) => (setRoom(url), open && openUrl(url), setCall({ step: '' }))} />
        <button className="btn text" onClick={() => setCall({ step: '' })}>
          {a('cancel')}
        </button>
      </Panel>
    );
  return (
    <div className="my-link">
      <span className="pf-t">
        <small>{a('callLinkCal')}</small>
        <span dir="ltr">{room!.replace(/^https?:\/\//, '')}</span>
      </span>
      <button className="btn small ghost" onClick={() => setCall({ step: 'plat' })}>
        {a('change')}
      </button>
    </div>
  );
}
