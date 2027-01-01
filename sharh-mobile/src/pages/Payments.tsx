// «Оплаты» (admin and co-admin): who waits for a confirmation, payments of a month with the total,
// who has free access (kept apart: never in the total), and, for the admin, where students transfer the money.
import { useEffect, useState } from 'react';
import { accessInfo, backend, FOREVER, isBoss, useAccount, type Payment, type Profile } from '../backend';
import { fmtDate, useA } from '../acc-strings';
import { useI18n } from '../i18n';
import { saveAppInfo, useAppInfo } from '../access';
import { isFree, isWaiting, PayBox, PayRows, rub, useAccessText } from '../components/Pay';
import { Crumbs, Panel, PillToggle, Shell } from '../components/shell';

export function Payments() {
  const a = useA();
  const { t, lang } = useI18n();
  const { ready, user } = useAccount();
  const [users, setUsers] = useState<Profile[] | null>(null);
  const [list, setList] = useState<Payment[]>([]);
  const [known, setKnown] = useState(false); // the payments are read: only then we know who has never paid
  const [f, setF] = useState<'wait' | 'paid' | 'free'>('wait');
  const [month, setMonth] = useState('');
  const boss = isBoss(user);
  const load = () =>
    backend().then((b) => {
      b.listUsers(true).then(setUsers, () => setUsers([]));
      b.listPayments().then((l) => (setList(l), setKnown(true)), () => {});
    });
  useEffect(() => {
    if (boss) void load();
  }, [boss]);
  if (!ready) return <Shell>{null}</Shell>;
  if (!boss)
    return (
      <Shell>
        <p className="muted">{a('onlyStaff')}</p>
      </Shell>
    );
  const key = (x: number) => new Date(x).toISOString().slice(0, 7);
  const months = [...new Set([key(Date.now()), ...list.map((p) => key(p.at))])].sort().reverse();
  const cur = month || months[0];
  const shown = list.filter((p) => key(p.at) === cur);
  const sum = shown.reduce((n, p) => n + (p.cancelled ? 0 : p.amount), 0);
  const waiting = (users ?? []).filter((u) => u.role === 'student' && isWaiting(u));
  const free = (users ?? []).filter(isFree);
  const loc = lang === 'ar' ? 'ar' : lang === 'ru' ? 'ru-RU' : 'en-GB';
  return (
    <Shell>
      <Crumbs items={[[t('home'), '/'], [a('account'), '/account'], [a('payments')]]} />
      <h1 className="display page-title">{a('payments')}</h1>
      <PillToggle
        dense
        options={[
          ['wait', <>{a('payWaiting')} {waiting.length > 0 && <span className="count-badge">{waiting.length}</span>}</>],
          ['paid', a('payPaid')],
          ['free', <>{a('freeTab')} {free.length > 0 && <span className="count-badge">{free.length}</span>}</>],
        ]}
        value={f}
        onChange={(v) => setF(v as 'wait' | 'paid' | 'free')}
      />
      {users === null ? (
        <div className="loading" />
      ) : f === 'wait' ? (
        waiting.length ? (
          <div className="user-list">
            {waiting.map((u) => (
              <Panel key={u.uid} className="user-card">
                <div className="profile-t">
                  <strong>{u.name}</strong>
                  <span className="muted small">
                    <bdi>{u.email}</bdi>
                    {(u.payAt || u.paid) && ` · ${fmtDate(u.payAt ?? u.paid!.at, lang)}`}
                    {u.paid?.note && ` · ${u.paid.note}`}
                  </span>
                </div>
                <PayBox u={u} onChanged={load} />
              </Panel>
            ))}
          </div>
        ) : (
          <p className="muted">{a('payNoWaiting')}</p>
        )
      ) : f === 'free' ? (
        <FreeList users={users} payments={known ? list : null} onChanged={load} />
      ) : (
        <Panel className="stack">
          <div className="pay-month">
            <select value={cur} onChange={(e) => setMonth(e.target.value)} aria-label={a('payments')}>
              {months.map((m) => (
                <option key={m} value={m}>
                  {new Date(m + '-15').toLocaleDateString(loc, { month: 'long', year: 'numeric' })}
                </option>
              ))}
            </select>
            <span>
              {a('payTotal')}: <b dir="ltr">{rub(sum)}</b>
            </span>
          </div>
          {shown.length ? <PayRows list={shown} onChanged={load} names /> : <p className="muted">{a('payNone')}</p>}
        </Panel>
      )}
      {user!.role === 'admin' && <Details />}
    </Shell>
  );
}

/** Students with free access; the admin can give it at once to everyone who has never paid. */
function FreeList({ users, payments, onChanged }: { users: Profile[]; payments: Payment[] | null; onChanged: () => void }) {
  const a = useA();
  const accText = useAccessText();
  const { user } = useAccount();
  const [ask, setAsk] = useState(false);
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState(false);
  const free = users.filter(isFree);
  const payers = new Set((payments ?? []).filter((p) => !p.cancelled && p.amount > 0).map((p) => p.studentUid));
  const rest = users.filter((u) => u.role === 'student' && !isFree(u) && !payers.has(u.uid));
  const giveAll = async () => {
    setBusy(true);
    setErr(false);
    try {
      const b = await backend();
      for (const u of rest) await b.setFree(u.uid, FOREVER);
      setAsk(false);
    } catch {
      setErr(true);
    }
    setBusy(false);
    onChanged();
  };
  return (
    <Panel className="stack">
      <small className="muted">{a('freeHint')}</small>
      {free.length ? (
        <ul className="pay-rows">
          {free.map((u) => (
            <li key={u.uid}>
              <span className="pay-t">
                <b>{u.name || u.email}</b>
                <small className="muted">{accText(accessInfo(u))}</small>
              </span>
            </li>
          ))}
        </ul>
      ) : (
        <p className="muted">{a('freeNone')}</p>
      )}
      {user?.role === 'admin' && payments && rest.length > 0 &&
        (ask ? (
          <div className="cancel-ask stack" role="alertdialog" aria-label={a('freeAll')}>
            <span>
              {a('freeAllAsk')} <bdi>{rest.map((u) => u.name || u.email).join(', ')}</bdi>
            </span>
            <div className="btn-row">
              <button className="btn small" disabled={busy} onClick={giveAll}>
                {a('freeAllYes')}
              </button>
              <button className="btn small ghost" disabled={busy} onClick={() => setAsk(false)}>
                {a('cancel')}
              </button>
            </div>
          </div>
        ) : (
          <button className="btn small ghost" onClick={() => setAsk(true)}>
            {a('freeAll')} ({rest.length})
          </button>
        ))}
      {err && <p className="form-err">{a('errUnknown')}</p>}
    </Panel>
  );
}

/** Where to transfer the money: shown to students on the Pricing page. */
function Details() {
  const a = useA();
  const { payDetails } = useAppInfo();
  const [text, setText] = useState<string | null>(null);
  const [state, setState] = useState<'' | 'saved' | 'errUnknown'>('');
  return (
    <Panel className="stack">
      <form
        className="auth-form"
        onSubmit={async (e) => {
          e.preventDefault();
          setState(await saveAppInfo({ payDetails: (text ?? payDetails).trim().slice(0, 1000) }).then(() => 'saved' as const, () => 'errUnknown' as const));
        }}
      >
        <label className="fld">
          <span>{a('payDetails')}</span>
          <textarea rows={4} maxLength={1000} dir="auto" value={text ?? payDetails} placeholder={a('payDetailsHint')} onChange={(e) => (setText(e.target.value), setState(''))} />
          <small className="muted">{a('payDetailsWho')}</small>
        </label>
        {state && <p className={state === 'saved' ? 'form-ok' : 'form-err'}>{a(state)}</p>}
        <button className="btn">{a('save')}</button>
      </form>
    </Panel>
  );
}
