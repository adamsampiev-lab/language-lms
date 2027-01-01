// «Комиссия» (only the admin): what every tutor owes for the month, by the lessons held in Sharh, with
// the price of an hour and the percentage of each tutor; and «Мой счёт»: the same for one tutor.
import { useEffect, useState } from 'react';
import { backend, useAccount, type Bill, type LessonAnswer, type LessonTime, type Profile, type Terms } from '../backend';
import { fmtDate, useA } from '../acc-strings';
import { useI18n } from '../i18n';
import { useClasses } from '../classes';
import { account, monthOf, notes, paidFor, START_PCT, termsAt, withTerms, type Account, type Note } from '../commission';
import { rub } from '../components/Pay';
import { Icon } from '../components/ui';
import { Crumbs, Panel, Shell } from '../components/shell';

export function useDuration() {
  const a = useA();
  return (m: number) => [m >= 60 && `${Math.floor(m / 60)} ${a('cmH')}`, (m % 60 || !m) && `${m % 60} ${a('cmM')}`].filter(Boolean).join(' ');
}
function MonthPick({ months, value, onChange }: { months: string[]; value: string; onChange: (m: string) => void }) {
  const a = useA();
  const { lang } = useI18n();
  const loc = lang === 'ar' ? 'ar' : lang === 'ru' ? 'ru-RU' : 'en-GB';
  return (
    <div className="pay-month cm-month">
      <select value={value} onChange={(e) => onChange(e.target.value)} aria-label={a('cmMonth')}>
        {months.map((m) => (
          <option key={m} value={m}>
            {new Date(m + '-15').toLocaleDateString(loc, { month: 'long', year: 'numeric' })}
          </option>
        ))}
      </select>
    </div>
  );
}
const monthsOf = (list: LessonTime[]) => [...new Set([monthOf(Date.now()), ...list.map((l) => monthOf(l.from))])].sort().reverse();

function Rows({ acc, priced }: { acc: Account; priced: boolean }) {
  const a = useA();
  const dur = useDuration();
  return (
    <ul className="cm-rows">
      {acc.rows.map((r) => (
        <li key={r.uid}>
          <span>
            <b dir="auto">{r.name}</b>
            <small className="muted">
              {a('cmLessons')}: {r.n}
            </small>
          </span>
          <span>{dur(r.min)}</span>
          <span dir="ltr">{priced ? rub(Math.round(r.sum)) : '–'}</span>
        </li>
      ))}
    </ul>
  );
}
function Rules() {
  const a = useA();
  return (
    <details className="panel cm-how">
      <summary>{a('cmHow')}</summary>
      <ul>
        {['cmHow1', 'cmHow2', 'cmHow3', 'cmHow4', 'cmHow5'].map((k) => (
          <li key={k}>{a(k)}</li>
        ))}
      </ul>
    </details>
  );
}

interface Data {
  tutors: { uid: string; name: string }[];
  users: Profile[];
  list: LessonTime[];
  answers: LessonAnswer[];
  terms: Record<string, Terms[]>;
  bills: Bill[];
}
export function Commission() {
  const a = useA();
  const { t } = useI18n();
  const dur = useDuration();
  const { ready, user } = useAccount();
  const classes = useClasses();
  const [d, setD] = useState<Data | null>(null);
  const [err, setErr] = useState(false);
  const [month, setMonth] = useState(() => monthOf(Date.now()));
  const [open, setOpen] = useState('');
  const admin = user?.role === 'admin';
  const load = async () => {
    try {
      const b = await backend();
      const [users, list, answers, terms, bills] = await Promise.all([b.listUsers(true), b.lessonTimes(), b.lessonAnswers(), b.listTerms(), b.listBills()]);
      const admins = users.filter((u) => u.role === 'admin').map((u) => u.uid);
      const tutors = users.filter((u) => u.role === 'tutor').map((u) => ({ uid: u.uid, name: u.name || u.email }));
      // someone who taught and is no longer a tutor still owes for those lessons
      for (const l of list)
        if (!admins.includes(l.tutorUid) && !tutors.some((x) => x.uid === l.tutorUid)) tutors.push({ uid: l.tutorUid, name: users.find((u) => u.uid === l.tutorUid)?.name || l.tutorName });
      setD({ tutors, users, list: list.filter((l) => !admins.includes(l.tutorUid)), answers, terms, bills });
      setErr(false);
    } catch {
      setErr(true);
    }
  };
  useEffect(() => {
    if (admin) void load();
  }, [admin]); // eslint-disable-line react-hooks/exhaustive-deps
  if (!ready) return <Shell>{null}</Shell>;
  if (!admin)
    return (
      <Shell>
        <p className="muted">{a('cmOnlyAdmin')}</p>
      </Shell>
    );
  const of = (uid: string, m = month) => account((d?.list ?? []).filter((l) => l.tutorUid === uid), d?.terms[uid] ?? [], m);
  const cards = (d?.tutors ?? []).map((x) => ({ ...x, acc: of(x.uid), paid: paidFor(d!.bills, x.uid, month) })).sort((x, y) => y.acc.min - x.acc.min);
  const due = cards.reduce((n, c) => n + Math.max(0, c.acc.sum - c.paid), 0);
  const got = cards.reduce((n, c) => n + c.paid, 0);
  const months = monthsOf(d?.list ?? []);
  const old = d ? months.filter((m) => m < month).reduce((n, m) => n + d.tutors.reduce((k, x) => k + Math.max(0, of(x.uid, m).sum - paidFor(d.bills, x.uid, m)), 0), 0) : 0;
  const admins = (d?.users ?? []).filter((u) => u.role === 'admin').map((u) => u.uid);
  const look = d ? notes(d.list, d.answers, classes ?? [], month, admins, new Map(d.users.map((u) => [u.uid, u.name]))) : [];
  return (
    <Shell>
      <Crumbs items={[[t('home'), '/'], [a('account'), '/account'], [a('commission')]]} />
      <h1 className="display page-title">{a('commission')}</h1>
      <p className="muted">{a('cmIntro')}</p>
      {err ? (
        <p className="form-err">{a('errUnknown')}</p>
      ) : !d ? (
        <div className="loading" />
      ) : (
        <>
          <Panel className="cm-top">
            <MonthPick months={months} value={month} onChange={setMonth} />
            <div>
              <span className="muted">{a('cmDue')}</span>
              <b className="price" dir="ltr">{rub(due)}</b>
              {old > 0 && (
                <small className="bad-text">
                  {a('cmOld')}: <span dir="ltr">{rub(old)}</span>
                </small>
              )}
            </div>
            <div>
              <span className="muted">{a('cmHours')}</span>
              <b>{dur(cards.reduce((n, c) => n + c.acc.min, 0))}</b>
            </div>
            <div>
              <span className="muted">{a('cmGot')}</span>
              <b dir="ltr">{rub(got)}</b>
            </div>
          </Panel>
          {cards.length ? (
            <div className="user-list">
              {cards.map((c) => (
                <TutorCard key={c.uid + month} uid={c.uid} name={c.name} acc={c.acc} paid={c.paid} month={month} log={d.terms[c.uid] ?? []} open={open === c.uid} onOpen={() => setOpen(open === c.uid ? '' : c.uid)} onChanged={load} />
              ))}
            </div>
          ) : (
            <p className="muted">{a('cmNoTutors')}</p>
          )}
          {look.length > 0 && (
            <Panel className="stack">
              <h2 className="h2 cm-h">{a('cmLook')}</h2>
              <ul className="cm-notes">
                {look.map((n) => (
                  <NoteLine key={n.tutorUid + n.studentUid} n={n} tutor={d.tutors.find((x) => x.uid === n.tutorUid)?.name ?? ''} />
                ))}
              </ul>
            </Panel>
          )}
          <Rules />
        </>
      )}
    </Shell>
  );
}
function NoteLine({ n, tutor }: { n: Note; tutor: string }) {
  const a = useA();
  const { lang } = useI18n();
  const all = n.other + n.none + n.open;
  return (
    <li>
      <b>
        <bdi>{tutor}</bdi> · <bdi>{n.name}</bdi>
      </b>
      {n.no.map((t) => (
        <span key={t}>{a('cmNo').replace('{d}', fmtDate(t, lang))}</span>
      ))}
      {(n.other > 0 || n.open > 0) && (
        <span>
          {a('cmMissed')}: {all} ({[n.other && `${a('cmOther')}: ${n.other}`, n.none && `${a('cmNone')}: ${n.none}`, n.open && `${a('cmOpen')}: ${n.open}`].filter(Boolean).join(', ')})
        </span>
      )}
      {n.quiet > 0 && <span>{a('cmQuiet').replace('{n}', String(n.quiet))}</span>}
    </li>
  );
}

function TutorCard({ uid, name, acc, paid, month, log, open, onOpen, onChanged }: { uid: string; name: string; acc: Account; paid: number; month: string; log: Terms[]; open: boolean; onOpen: () => void; onChanged: () => Promise<void> }) {
  const a = useA();
  const dur = useDuration();
  const now = termsAt(log, Date.now());
  const [price, setPrice] = useState(String(now?.price ?? ''));
  const [pct, setPct] = useState(String(now?.pct ?? START_PCT));
  const [state, setState] = useState<'' | 'saved' | 'errUnknown'>('');
  const [busy, setBusy] = useState(false);
  const done = paid > 0 && paid >= acc.sum;
  const good = Number(price) > 0 && price !== '' && Number(pct) >= 0 && Number(pct) <= 100 && pct !== '';
  const changed = Number(price) !== now?.price || Number(pct) !== now?.pct;
  const run = async (f: () => Promise<void>, ok: '' | 'saved' = '') => {
    setBusy(true);
    try {
      await f();
      await onChanged();
      setState(ok);
    } catch {
      setState('errUnknown');
    }
    setBusy(false);
  };
  return (
    <Panel className={`user-card fold ${open ? 'on' : ''}`}>
      <button className="cm-head" aria-expanded={open} onClick={onOpen}>
        <span className="avatar">{name.slice(0, 1).toUpperCase()}</span>
        <span className="cm-t">
          <strong dir="auto">{name}</strong>
          <small className="muted">
            {dur(acc.min)}, {a('cmStudents')}: {acc.rows.length}
          </small>
        </span>
        <span className="cm-sum">
          <strong dir="ltr">{now ? rub(acc.sum) : '–'}</strong>
          {!now ? <small className="bad-text">{a('cmNoPrice')}</small> : done ? <small className="ok-text">{a('cmPaid')}</small> : acc.sum > 0 && <small className="acc-free">{a(paid ? 'cmPart' : 'cmWait')}</small>}
        </span>
        <Icon name="arrow" />
      </button>
      {open && (
        <>
          <form
            className="cm-set"
            onSubmit={(e) => {
              e.preventDefault();
              if (good) void run(async () => (await backend()).saveTerms(uid, withTerms(log, Number(price), Number(pct))), 'saved');
            }}
          >
            <label className="fld">
              <span>{a('cmPrice')}</span>
              <input type="number" inputMode="numeric" min={1} max={1000000} step="any" value={price} onChange={(e) => (setPrice(e.target.value), setState(''))} />
            </label>
            <label className="fld">
              <span>{a('cmPct')}</span>
              <input type="number" inputMode="decimal" min={0} max={100} step="any" value={pct} onChange={(e) => (setPct(e.target.value), setState(''))} />
            </label>
            <button className="btn small" disabled={busy || !good || !changed}>
              {a('save')}
            </button>
            <small className="muted">{a(log.length ? 'cmFromToday' : 'cmFirst')}</small>
          </form>
          {state && <p className={state === 'saved' ? 'form-ok' : 'form-err'}>{a(state)}</p>}
          {acc.rows.length ? <Rows acc={acc} priced={!!now} /> : <p className="muted">{a('cmEmpty')}</p>}
          {now && (acc.sum > paid || paid > 0) && (
            <div className="btn-row cm-pay">
              {acc.sum > paid && (
                <button className="btn small" disabled={busy} onClick={() => run(async () => (await backend()).setBill(uid, month, acc.sum))}>
                  {a('cmReceived')} <span dir="ltr">{rub(acc.sum - paid)}</span>
                </button>
              )}
              {paid > 0 && (
                <button className="btn small ghost" disabled={busy} onClick={() => run(async () => (await backend()).setBill(uid, month, 0))}>
                  {a('cmUndo')}
                </button>
              )}
            </div>
          )}
        </>
      )}
    </Panel>
  );
}

/** A tutor's own bill. */
export function MyBill() {
  const a = useA();
  const { t, lang } = useI18n();
  const dur = useDuration();
  const { ready, user } = useAccount();
  const [d, setD] = useState<{ list: LessonTime[]; log: Terms[]; bills: Bill[] } | null>(null);
  const [err, setErr] = useState(false);
  const [month, setMonth] = useState(() => monthOf(Date.now()));
  const tutor = user?.role === 'tutor' ? user.uid : '';
  useEffect(() => {
    if (!tutor) return;
    backend()
      .then(async (b) => {
        const [list, terms, bills] = await Promise.all([b.lessonTimes(), b.listTerms(), b.listBills()]);
        setD({ list, log: terms[tutor] ?? [], bills });
      })
      .catch(() => setErr(true));
  }, [tutor]);
  if (!ready) return <Shell>{null}</Shell>;
  if (!tutor)
    return (
      <Shell>
        <p className="muted">{a('onlyStaff')}</p>
      </Shell>
    );
  const acc = d && account(d.list, d.log, month);
  const paid = d ? paidFor(d.bills, tutor, month) : 0;
  const terms = d && termsAt(d.log, Date.now());
  const [y, m] = month.split('-').map(Number);
  return (
    <Shell>
      <Crumbs items={[[t('home'), '/'], [a('account'), '/account'], [a('myBill')]]} />
      <h1 className="display page-title">{a('myBill')}</h1>
      <p className="muted">{a('billIntro')}</p>
      {err ? (
        <p className="form-err">{a('errUnknown')}</p>
      ) : !d || !acc ? (
        <div className="loading" />
      ) : (
        <>
          <Panel className="stack">
            <MonthPick months={monthsOf(d.list)} value={month} onChange={setMonth} />
            {terms ? (
              <span>
                {a('billTerms')}: <bdi>{rub(terms.price)}</bdi>, {terms.pct}%
              </span>
            ) : (
              <span className="muted">{a('billNoPrice')}</span>
            )}
            {acc.rows.length ? <Rows acc={acc} priced={!!terms} /> : <p className="muted">{a('cmEmpty')}</p>}
            {terms && acc.rows.length > 0 && (
              <div className="cm-total">
                <span>
                  <b>{a('billDue')}</b>
                  <small className="muted">
                    {a('billOf')} <bdi>{rub(acc.full)}</bdi>
                  </small>
                </span>
                <span>{dur(acc.min)}</span>
                <b dir="ltr">{rub(Math.max(0, acc.sum - paid))}</b>
              </div>
            )}
            {paid > 0 && (
              <p className="form-ok">
                {a('billPaid')}: <bdi>{rub(paid)}</bdi>
              </p>
            )}
            {acc.sum > paid && (
              <small className="acc-free">
                {a('billTill')} {fmtDate(Date.UTC(y, m, 10, 9), lang)}
              </small>
            )}
          </Panel>
          <Rules />
        </>
      )}
    </Shell>
  );
}
