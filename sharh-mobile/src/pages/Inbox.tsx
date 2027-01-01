// The tutor's inbox: homework students sent from the app. Open one, read the ticks and what the
// student wrote, leave a comment and a mark: the student sees it in the inbox.
import { useEffect, useState } from 'react';
import { backend, useAccount, type Submission, type TrialRequest } from '../backend';
import { fmtDate, useA } from '../acc-strings';
import { useI18n } from '../i18n';
import { go, useRoute } from '../router';
import { refreshInbox } from '../work';
import { StudentInbox } from './StudentInbox';
import { useHwItems, useLessonLabel } from '../content';
import { CopyBtn } from '../components/Contact';
import { Icon } from '../components/ui';
import { Crumbs, Panel, PillToggle, Shell } from '../components/shell';

export function SubTitle({ s }: { s: Submission }) {
  return <>{useLessonLabel(s.unit, s.lesson, s.title)}</>;
}

/** Where a line of a sent work is in the app: the same task on the homework page of the lesson. */
const hwLink = (s: Submission, i?: number) => `/lesson/${s.unit}/${s.lesson}?s=hw${i === undefined || i < 0 ? '' : `&t=${i}`}`;

/** The lines of a sent work. link = a tap opens that task in the lesson (the student's own works). */
export function SubItems({ s, link }: { s: Submission; link?: boolean }) {
  const { t, tx } = useI18n();
  const a = useA();
  const hw = useHwItems(s.unit, s.lesson);
  const text = (it: Submission['items'][number]) =>
    it.vt !== undefined ? a('vWatch').replace('{t}', it.vt) : it.i !== undefined && hw?.[it.i] ? tx(hw[it.i]) : it.text;
  const note = (it: Submission['items'][number]) =>
    it.heard
      ? it.heard.map((h, k) => `${t('dlgN')} ${k + 1}: ${h}/3`).join(', ')
      : it.ws
        ? `${t('wSpeed')} ${it.ws.speed ?? 0}%, ${t('wType')} ${it.ws.type ?? 0}%`
        : it.pct !== undefined
          ? `${it.pct}%`
          : it.note;
  // an older work has no task numbers: found by its text in any of the languages
  const at = (it: Submission['items'][number]) => it.i ?? hw?.findIndex((x) => [x.ar, x.en, x.ru].includes(it.text));
  return (
    <ul className="sub-items">
      {s.items.map((it, i) => {
        const line = (
          <>
            <span className="sub-tick" aria-hidden>{it.done ? '✓' : '○'}</span>
            <span className="sub-body">
              {text(it)}
              {note(it) && <small className="muted"> · {note(it)}</small>}
              {it.written && <span className="sub-written" dir="auto">{it.written}</span>}
            </span>
          </>
        );
        return (
          <li key={i} className={it.done ? 'ok' : ''}>
            {link ? (
              <button className="sub-link" onClick={() => go(hwLink(s, it.vt === undefined ? at(it) : undefined))}>
                {line}
                <Icon name="arrow" />
              </button>
            ) : (
              line
            )}
          </li>
        );
      })}
    </ul>
  );
}

/** Requests for a trial lesson (the admin): whom to write to. */
function Trials() {
  const a = useA();
  const { lang } = useI18n();
  const [list, setList] = useState<TrialRequest[]>([]);
  const load = () => backend().then((b) => b.listTrials()).then(setList, () => {});
  useEffect(() => void load(), []);
  const mark = async (x: TrialRequest, done: boolean) => {
    await (await backend()).setTrialDone(x.uid, done);
    await load();
    refreshInbox();
  };
  const row = (x: TrialRequest) => (
    <Panel key={x.uid} className="stack trial-card">
      <div>
        <b dir="auto">{x.name}</b> <small className="muted">{fmtDate(x.at, lang)}</small>
        {x.when && <p dir="auto">{x.when}</p>}
      </div>
      <div className="pay-line">
        <b className="pay-value" dir="auto">
          {x.contact}
        </b>
        <CopyBtn text={x.contact} />
      </div>
      <button className={`btn small ${x.done ? 'ghost' : ''}`} onClick={() => void mark(x, !x.done)}>
        {a(x.done ? 'trBack' : 'trDone')}
      </button>
    </Panel>
  );
  const fresh = list.filter((x) => !x.done);
  const old = list.filter((x) => x.done);
  if (!list.length) return null;
  return (
    <section className="trials">
      <h2 className="pf-cap">
        {a('trT')} {fresh.length > 0 && <span className="count-badge">{fresh.length}</span>}
      </h2>
      <div className="cards-col">{fresh.map(row)}</div>
      {old.length > 0 && (
        <details>
          <summary className="muted">
            {a('trDone')}: {old.length}
          </summary>
          <div className="cards-col">{old.map(row)}</div>
        </details>
      )}
    </section>
  );
}

export function Inbox() {
  const a = useA();
  const { t, lang } = useI18n();
  const { ready, user } = useAccount();
  const [list, setList] = useState<Submission[] | null>(null);
  const { query } = useRoute();
  const [f, setF] = useState<'new' | 'checked'>(query.get('f') === 'checked' ? 'checked' : 'new');
  const [openId, setOpenId] = useState(query.get('open') ?? '');
  const [comment, setComment] = useState('');
  const [grade, setGrade] = useState('');
  const staff = !!user && user.role !== 'student';
  const reload = () =>
    backend()
      .then((b) => b.listSubmissions(true))
      .then(setList, () => setList([]));
  useEffect(() => {
    if (staff) reload();
  }, [staff]);
  if (!ready) return <Shell><div className="loading" /></Shell>;
  if (user && !staff) return <StudentInbox />;
  if (!user)
    return (
      <Shell>
        <Panel>
          <button className="btn" onClick={() => (sessionStorage.setItem('afterAuth', '/inbox'), go('/account'))}>
            {a('signIn')}
          </button>
        </Panel>
      </Shell>
    );
  const nNew = (list ?? []).filter((x) => x.status === 'new').length;
  const shown = (list ?? []).filter((x) => x.status === f);
  return (
    <Shell>
      <Crumbs items={[[t('home'), '/'], [a('account'), '/account'], [a('inbox')]]} />
      <h1 className="display page-title">{a('inbox')}</h1>
      {user.role === 'admin' && <Trials />}
      <PillToggle
        dense
        options={[
          ['new', <>{a('inboxNew')} {nNew > 0 && <span className="count-badge">{nNew}</span>}</>],
          ['checked', a('inboxChecked')],
        ]}
        value={f}
        onChange={(v) => setF(v as 'new' | 'checked')}
      />
      {list === null ? (
        <div className="loading" />
      ) : shown.length === 0 ? (
        <p className="muted">{a('inboxEmpty')}</p>
      ) : (
        <div className="cards-col">
          {shown.map((s) => {
            const on = openId === s.id;
            const done = s.items.filter((x) => x.done).length;
            return (
              <Panel key={s.id} className={`stack sub-card ${s.status}`}>
                <button
                  className="group-head"
                  onClick={() => {
                    setOpenId(on ? '' : s.id);
                    setComment(s.comment);
                    setGrade(s.grade);
                  }}
                  aria-expanded={on}
                >
                  <span className="avatar small">{(s.studentName || '?').slice(0, 1).toUpperCase()}</span>
                  <span className="sub-t">
                    <b>{s.studentName}</b>
                    <small className="muted">
                      <SubTitle s={s} /> · {fmtDate(s.at, lang)} · {done}/{s.items.length}
                    </small>
                  </span>
                  {s.status === 'checked' && <span className="ok-text">✓</span>}
                  <Icon name="arrow" />
                </button>
                {on && (
                  <>
                    <SubItems s={s} />
                    <button className="btn small ghost" onClick={() => go(`/lesson/${s.unit}/${s.lesson}`)}>
                      <Icon name="book" /> {a('openLesson')}
                    </button>
                    <label className="fld">
                      <span>{a('comment')}</span>
                      <textarea rows={3} value={comment} onChange={(e) => setComment(e.target.value)} dir="auto" />
                    </label>
                    <label className="fld">
                      <span>{a('grade')}</span>
                      <input value={grade} onChange={(e) => setGrade(e.target.value)} placeholder="5 / отлично" />
                    </label>
                    <button
                      className="btn block"
                      onClick={async () => {
                        await (await backend()).checkSubmission(s.id, comment.trim(), grade.trim());
                        setOpenId('');
                        reload();
                        refreshInbox();
                      }}
                    >
                      <Icon name="check" /> {s.status === 'checked' ? a('saveCheck') : a('markChecked')}
                    </button>
                  </>
                )}
              </Panel>
            );
          })}
        </div>
      )}
    </Shell>
  );
}
