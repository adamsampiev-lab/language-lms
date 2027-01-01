// The plan and the payments of one student (owner 2026-12-25: as simple as possible). The student
// presses «Оплатить» and transfers the money; the tutor (own students), the admin or the co-admin
// presses «Оплата получена» and the access opens. Payments are never deleted, only cancelled.
import { useEffect, useState } from 'react';
import { accessInfo, backend, FOREVER, isBoss, useAccount, type Payment, type Profile } from '../backend';
import { fmtDate, useA } from '../acc-strings';
import { useI18n } from '../i18n';
import { PRICING } from '../config';
import { Eyebrow } from './shell';

export const rub = (n: number) => `${n.toLocaleString('ru-RU')} ₽`;
export const isPaid = (p: Profile) => (p.accessUntil ?? 0) > Date.now() && p.free !== p.accessUntil;
export const isFree = (p: Profile) => p.role === 'student' && !!accessInfo(p).free;

/** «Оплачено до …», «Пробный период до …», «Бесплатный доступ (до …)» */
export function useAccessText() {
  const a = useA();
  const { lang } = useI18n();
  return (acc: ReturnType<typeof accessInfo>) =>
    acc.free
      ? `${a('freeAcc')}${acc.until >= FOREVER ? '' : ` ${a('freeTill')} ${fmtDate(acc.until, lang)}`}`
      : `${a(acc.trial ? 'trialUntil' : 'paidUntil')} ${fmtDate(acc.until, lang)}`;
}
/** Pressed "Pay" (or sent the old "I've paid" notice) and nobody has confirmed it yet. */
export const isWaiting = (p: Profile) => !!(p.payAt || p.paid);

const addMonths = (from: number, n: number) => {
  const d = new Date(from);
  const day = d.getDate();
  d.setMonth(d.getMonth() + n);
  if (d.getDate() !== day) d.setDate(0); // 31 January + 1 month = the last day of February
  return d.getTime();
};

/** «Тариф: Самообучение, с 25 декабря · ждёт оплаты» */
export function PlanLine({ p }: { p: Profile }) {
  const a = useA();
  const { lang } = useI18n();
  if (!p.plan && !isWaiting(p)) return null;
  return (
    <div className="access-row">
      <Eyebrow>{a('plan')}</Eyebrow>
      <span>
        {p.plan && a(p.plan === 'self' ? 'planSelf' : 'planLive')}
        {p.planAt && <span className="muted small"> · {fmtDate(p.planAt, lang)}</span>}
        {isWaiting(p) && <span className="st-tag wait">{a('payWait')}</span>}
        {isPaid(p) && <span className="st-tag on">{`${a('paidUntil')} ${fmtDate(p.accessUntil!, lang)}`}</span>}
      </span>
    </div>
  );
}

/** On the student's card: confirm a payment, see and cancel the earlier ones. */
export function PayBox({ u, onChanged }: { u: Profile; onChanged: () => void }) {
  const a = useA();
  const { lang } = useI18n();
  const { user } = useAccount();
  const [form, setForm] = useState<'' | 'pay' | 'free'>('');
  const [term, setTerm] = useState(0); // free access: months, 0 = no end date
  const [amount, setAmount] = useState(String(PRICING.selfStudyAmount));
  const [months, setMonths] = useState(1);
  const [list, setList] = useState(false);
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState('');
  const acc = accessInfo(u);
  const until = addMonths(acc.has && acc.until < FOREVER ? acc.until : Date.now(), months);
  const run = async (fn: (b: Awaited<ReturnType<typeof backend>>) => Promise<void>) => {
    setBusy(true);
    setErr('');
    try {
      await fn(await backend());
      setForm('');
      onChanged();
    } catch {
      setErr(a('errUnknown'));
    } finally {
      setBusy(false);
    }
  };
  return (
    <div className="pay-box stack">
      <PlanLine p={u} />
      {form === 'free' ? (
        <form
          className="pay-form"
          onSubmit={(e) => {
            e.preventDefault();
            void run((b) => b.setFree(u.uid, term ? addMonths(Date.now(), term) : FOREVER));
          }}
        >
          <label className="fld">
            <span>{a('payFor')}</span>
            <select value={term} onChange={(e) => setTerm(Number(e.target.value))}>
              <option value={0}>{a('freeForever')}</option>
              {[1, 3, 6, 12].map((n) => (
                <option key={n} value={n}>
                  {n} {a('payMonths')}
                </option>
              ))}
            </select>
          </label>
          <button className="btn" disabled={busy}>
            {a('freeGive')}
          </button>
          <button type="button" className="btn text" onClick={() => setForm('')}>
            {a('cancel')}
          </button>
          <small className="muted">{a('freeHint')}</small>
        </form>
      ) : form ? (
        <form
          className="pay-form"
          onSubmit={(e) => {
            e.preventDefault();
            void run((b) => b.confirmPayment(u, Math.round(Number(amount)), until));
          }}
        >
          <label className="fld">
            <span>{a('payAmount')}</span>
            <input type="number" required min={1} max={1000000} inputMode="numeric" dir="ltr" value={amount} onChange={(e) => setAmount(e.target.value)} />
          </label>
          <label className="fld">
            <span>{a('payFor')}</span>
            <select value={months} onChange={(e) => setMonths(Number(e.target.value))}>
              {[1, 3, 6, 12].map((n) => (
                <option key={n} value={n}>
                  {n} {a('payMonths')}
                </option>
              ))}
            </select>
          </label>
          <button className="btn" disabled={busy}>
            {a('payConfirm')} {fmtDate(until, lang)}
          </button>
          <button type="button" className="btn text" onClick={() => setForm('')}>
            {a('cancel')}
          </button>
        </form>
      ) : (
        <div className="btn-row">
          <button className="btn small" onClick={() => setForm('pay')}>
            {a('payGot')}
          </button>
          {user?.role === 'admin' && !isFree(u) && (
            <button className="btn small ghost" onClick={() => setForm('free')}>
              {a('freeGive')}
            </button>
          )}
          {user?.role === 'admin' && isFree(u) && (
            <button
              className="btn small ghost"
              disabled={busy}
              onClick={() =>
                run(async (b) => {
                  // time that was paid for stays open
                  const paid = Math.max(0, ...(await b.listPayments(u.uid)).filter((p) => !p.cancelled).map((p) => p.until));
                  await b.setAccess(u.uid, paid > Date.now() ? paid : null);
                })
              }
            >
              {a('freeOff')}
            </button>
          )}
          {isPaid(u) && (
            <button className="btn small ghost" disabled={busy} onClick={() => run((b) => b.setAccess(u.uid, null))}>
              {a('accessOff')}
            </button>
          )}
          <button className="btn small ghost" aria-expanded={list} onClick={() => setList(!list)}>
            {a('payHistory')}
          </button>
        </div>
      )}
      {err && <p className="form-err">{err}</p>}
      {list && <History u={u} key={u.accessUntil} onChanged={onChanged} />}
    </div>
  );
}

function History({ u, onChanged }: { u: Profile; onChanged: () => void }) {
  const a = useA();
  const { lang } = useI18n();
  const [list, setList] = useState<Payment[] | null>(null);
  useEffect(() => {
    backend()
      .then((b) => b.listPayments(u.uid))
      .then(setList, () => setList([]));
  }, [u.uid]);
  if (!list) return <div className="loading small" />;
  return (
    <>
      {list.length ? <PayRows list={list} onChanged={onChanged} /> : <p className="muted small">{a('payNone')}</p>}
      {u.planLog.length > 0 && (
        <p className="muted small">
          {a('planHistory')}: {u.planLog.map((x) => `${a(x.p === 'self' ? 'planSelf' : 'planLive')} (${fmtDate(x.at, lang)})`).join(', ')}
        </p>
      )}
    </>
  );
}

/** A list of payments; the ones I may cancel have a button that asks once more. */
export function PayRows({ list, onChanged, names }: { list: Payment[]; onChanged: () => void; names?: boolean }) {
  const a = useA();
  const { lang } = useI18n();
  const { user } = useAccount();
  const [sure, setSure] = useState('');
  return (
    <ul className="pay-rows">
      {list.map((p) => (
        <li key={p.id} className={p.cancelled ? 'off' : ''}>
          <span className="pay-t">
            <b>
              {names && `${p.studentName}, `}
              <span dir="ltr">{rub(p.amount)}</span>
            </b>
            <small className="muted">
              {fmtDate(p.at, lang)} · {a('paidUntil').toLowerCase()} {fmtDate(p.until, lang)} · {a('payBy')} {p.byName}
              {p.cancelled && ` · ${a('payCancelled')}${p.cancelledName ? ` (${p.cancelledName})` : ''}`}
            </small>
          </span>
          {!p.cancelled && (isBoss(user) || p.tutorUid === user?.uid) && (
            <button
              className={`btn small ${sure === p.id ? 'danger' : 'ghost'}`}
              onBlur={() => setSure('')}
              onClick={async () => {
                if (sure !== p.id) return setSure(p.id);
                await (await backend()).cancelPayment(p).catch(() => {});
                onChanged();
              }}
            >
              {a(sure === p.id ? 'payCancelSure' : 'payCancel')}
            </button>
          )}
        </li>
      ))}
    </ul>
  );
}
