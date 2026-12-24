// Plans and payment, as in Çay & Türkçe: free trial, self-study per month, lesson with a tutor
// per hour; manual transfer + "I've paid" notice that tutors see on the Users page.
import { useState } from 'react';
import { PRICING, TUTOR } from '../config';
import { accessInfo, backend, errKey, useAccount } from '../backend';
import { fmtDate, useA } from '../acc-strings';
import { useI18n } from '../i18n';
import { go } from '../router';
import { Icon } from '../components/ui';
import { Crumbs, Eyebrow, Panel, Shell } from '../components/shell';

export function Pricing() {
  const a = useA();
  const { t, lang } = useI18n();
  const { user } = useAccount();
  const acc = accessInfo(user);
  const [note, setNote] = useState('');
  const [msg, setMsg] = useState('');
  const [busy, setBusy] = useState(false);
  const price = (v: string, per: string) =>
    v ? (
      <>
        <span className="price">{v}</span> <span className="muted">{a(per)}</span>
      </>
    ) : (
      <span className="muted">{a('onRequest')}</span>
    );
  const sendPaid = async () => {
    setBusy(true);
    try {
      await (await backend()).sendPaid(note.trim());
      setNote('');
      setMsg(a('paidSent'));
    } catch (x) {
      setMsg(a(errKey(x)));
    } finally {
      setBusy(false);
    }
  };
  const signUp = () => {
    sessionStorage.setItem('authMode', 'up');
    sessionStorage.setItem('afterAuth', '/pricing');
    go('/account');
  };
  const bookMsg = encodeURIComponent(t('bookText'));

  return (
    <Shell>
      <Crumbs items={[[t('home'), '/'], [a('pricing')]]} />
      <h1 className="display page-title">{a('pricing')}</h1>
      <p className="lead">{a('pricingIntro')}</p>

      <div className="plans reveal">
        <Panel className="plan">
          <span className="plan-ico">
            <Icon name="star" />
          </span>
          <Eyebrow>{a('planTrial')}</Eyebrow>
          <div className="plan-price">
            <span className="price">
              {PRICING.trialDays} {a('days')}
            </span>{' '}
            <span className="muted">{a('free')}</span>
          </div>
          <p className="muted">{a('planTrialText')}</p>
          {!user && (
            <button className="btn block" onClick={signUp}>
              {a('signUp')}
            </button>
          )}
        </Panel>
        <Panel className="plan plan-main">
          <span className="plan-ico">
            <Icon name="openbook" />
          </span>
          <Eyebrow>{a('planSelf')}</Eyebrow>
          <div className="plan-price">{price(PRICING.selfStudyMonth, 'perMonth')}</div>
          <p className="muted">{a('planSelfText')}</p>
          <div className="contact-row">
            {TUTOR.telegram && (
              <a className="btn small" href={`https://t.me/${TUTOR.telegram}?text=${encodeURIComponent(a('selfAskText'))}`} target="_blank" rel="noopener">
                <Icon name="send" /> {a('selfAsk')}
              </a>
            )}
          </div>
        </Panel>
        <Panel className="plan">
          <span className="plan-ico">
            <Icon name="video" />
          </span>
          <Eyebrow>{a('planLive')}</Eyebrow>
          <div className="plan-price">{price(PRICING.liveHour, 'perHour')}</div>
          <p className="muted">{a('planLiveText')}</p>
          <div className="contact-row">
            {TUTOR.telegram && (
              <a className="btn small" href={`https://t.me/${TUTOR.telegram}?text=${bookMsg}`} target="_blank" rel="noopener">
                <Icon name="send" /> {t('bookLesson')}
              </a>
            )}
          </div>
        </Panel>
      </div>

      <Panel className="pay-card reveal">
        <h2 className="display h2">{a('howToPay')}</h2>
        <p>{a('payText')}</p>
        <p className="pay-details">{PRICING.payment.details || a('payDetailsLater')}</p>
        {user && user.role === 'student' && (
          <>
            <div className="access-row">
              <Eyebrow>{a('access')}</Eyebrow>
              <span className={acc.has ? 'ok-text' : 'bad-text'}>
                {acc.has ? `${a(acc.trial ? 'trialUntil' : 'paidUntil')} ${fmtDate(acc.until, lang)}` : a('noAccess')}
              </span>
            </div>
            {user.paid && (
              <p className="form-ok">
                {a('paidWaiting')} {fmtDate(user.paid.at, lang)}
              </p>
            )}
            <label className="fld">
              <span>{a('paidNote')}</span>
              <input value={note} onChange={(e) => setNote(e.target.value)} maxLength={300} />
            </label>
            <button className="btn block" disabled={busy} onClick={sendPaid}>
              <Icon name="check" /> {a('iPaid')}
            </button>
            {msg && <p className="form-ok">{msg}</p>}
          </>
        )}
        {!user && (
          <button className="btn ghost block" onClick={signUp}>
            {a('signInToPay')}
          </button>
        )}
      </Panel>
    </Shell>
  );
}
