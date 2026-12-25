// «Оплаты» (admin and co-admin): who waits for a confirmation, payments of a month with the total,
// and, for the admin, where students transfer the money.
import { useEffect, useState } from 'react';
import { backend, isBoss, useAccount, type Payment, type Profile } from '../backend';
import { fmtDate, useA } from '../acc-strings';
import { useI18n } from '../i18n';
import { saveAppInfo, useAppInfo } from '../access';
import { isWaiting, PayBox, PayRows, rub } from '../components/Pay';
import { Crumbs, Panel, PillToggle, Shell } from '../components/shell';

export function Payments() {
  const a = useA();
  const { t, lang } = useI18n();
  const { ready, user } = useAccount();
  const [users, setUsers] = useState<Profile[] | null>(null);
  const [list, setList] = useState<Payment[]>([]);
  const [f, setF] = useState<'wait' | 'paid'>('wait');
  const [month, setMonth] = useState('');
  const boss = isBoss(user);
  const load = () =>
    backend().then((b) => {
      b.listUsers(true).then(setUsers, () => setUsers([]));
      b.listPayments().then(setList, () => {});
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
        ]}
        value={f}
        onChange={(v) => setF(v as 'wait' | 'paid')}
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
