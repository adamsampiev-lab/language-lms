// Plans and payment: free trial, self-study per month, lessons with a tutor. The chosen plan is
// recorded; money goes by a plain transfer to the details the admin filled in, and the tutor or the
// admin confirms it on the student's card.
import { useEffect, useRef, useState } from 'react';
import { PRICING, TUTOR } from '../config';
import { accessInfo, backend, DEFAULT_CARD, hasContacts, tutorCard, useAccount, type TutorCard } from '../backend';
import { fmtDate, useA } from '../acc-strings';
import { useI18n } from '../i18n';
import { go, useRoute } from '../router';
import { useAppInfo } from '../access';
import { Icon } from '../components/ui';
import { isWaiting } from '../components/Pay';
import { Crumbs, Eyebrow, Panel, Shell } from '../components/shell';

export function Pricing() {
  const a = useA();
  const { t } = useI18n();
  const { user } = useAccount();
  const [pay, setPay] = useState(useRoute().query.has('pay') && !!user);
  const student = user?.role === 'student';
  const signUp = (back: string) => {
    sessionStorage.setItem('authMode', 'up');
    sessionStorage.setItem('afterAuth', back);
    go('/account');
  };
  const payNow = () => {
    if (!user) return signUp('/pricing?pay');
    if (student) void backend().then((b) => b.choosePlan('self', true)).catch(() => {});
    setPay(true);
  };
  const price = (v: string, per: string) =>
    v ? (
      <>
        <span className="price">{v}</span> <span className="muted">{a(per)}</span>
      </>
    ) : (
      <span className="muted">{a('onRequest')}</span>
    );
  const chosen = (p: 'self' | 'tutor') => student && user.plan === p && <span className="st-tag on">{a('planYours')}</span>;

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
            <button className="btn block" onClick={() => signUp('/pricing')}>
              {a('signUp')}
            </button>
          )}
        </Panel>
        <Panel className="plan plan-main">
          <span className="plan-ico">
            <Icon name="openbook" />
          </span>
          <Eyebrow>
            {a('planSelf')} {chosen('self')}
          </Eyebrow>
          <div className="plan-price">{price(PRICING.selfStudyMonth, 'perMonth')}</div>
          <p className="muted">{a('planSelfText')}</p>
          <button className="btn block" onClick={payNow}>
            {a('payNow')} {PRICING.selfStudyMonth}
          </button>
        </Panel>
        <Panel className="plan">
          <span className="plan-ico">
            <Icon name="video" />
          </span>
          <Eyebrow>
            {a('planLive')} {chosen('tutor')}
          </Eyebrow>
          <div className="plan-price">{price(PRICING.liveHour, 'perHour')}</div>
          <p className="muted">{a('planLiveText')}</p>
          {TUTOR.telegram && (
            <a
              className="btn block"
              href={`https://t.me/${TUTOR.telegram}?text=${encodeURIComponent(t('bookText'))}`}
              target="_blank"
              rel="noopener"
              onClick={() => student && void backend().then((b) => b.choosePlan('tutor', false)).catch(() => {})}
            >
              <Icon name="send" /> {t('bookLesson')}
            </a>
          )}
        </Panel>
      </div>
      {user && (pay || (student && isWaiting(user))) && <PayCard scroll={pay} />}
    </Shell>
  );
}

/** The sum and the details to transfer it to, each with a copy button. */
function PayCard({ scroll }: { scroll: boolean }) {
  const a = useA();
  const { lang } = useI18n();
  const { user } = useAccount();
  const { payDetails } = useAppInfo();
  const [card, setCard] = useState<TutorCard>(DEFAULT_CARD);
  const [copied, setCopied] = useState('');
  const box = useRef<HTMLDivElement>(null);
  const tutorUid = user?.tutorUid;
  useEffect(() => {
    if (tutorUid) void tutorCard(tutorUid).then((c) => c && hasContacts(c) && setCard(c));
  }, [tutorUid]);
  useEffect(() => {
    if (scroll) box.current?.scrollIntoView({ block: 'center', behavior: 'smooth' });
  }, [scroll]);
  const copy = (text: string) => {
    void navigator.clipboard?.writeText(text).then(() => {
      setCopied(text);
      setTimeout(() => setCopied(''), 1500);
    });
  };
  const line = (label: string, text: string, value = text) => (
    <div className="pay-line">
      <span className="pay-line-t">
        <small className="muted">{label}</small>
        <b className="pay-value" dir="auto">
          {text}
        </b>
      </span>
      <button className="btn small ghost" onClick={() => copy(value)}>
        <Icon name="copy" /> {a(copied === value ? 'copied' : 'copyIt')}
      </button>
    </div>
  );
  const msg = encodeURIComponent(a('selfAskText'));
  const contact = card.telegram ? `https://t.me/${card.telegram}?text=${msg}` : card.whatsapp ? `https://wa.me/${card.whatsapp}?text=${msg}` : card.email ? `mailto:${card.email}?body=${msg}` : '';
  const acc = accessInfo(user);
  return (
    <div ref={box}>
      <Panel className="pay-card reveal">
        <h2 className="display h2">{a('howToPay')}</h2>
        {line(a('payAmount'), PRICING.selfStudyMonth, String(PRICING.selfStudyAmount))}
        {payDetails ? line(a('payDetails'), payDetails) : <p className="pay-soon">{a('paySoon')}</p>}
        {payDetails && <p>{a('payText')}</p>}
        {contact && (
          <a className="btn ghost block" href={contact} target="_blank" rel="noopener">
            <Icon name="send" /> {a('selfAsk')}
          </a>
        )}
        {user?.role === 'student' && (
          <p>
            {isWaiting(user) && <span className="st-tag wait">{a('payWait')}</span>}{' '}
            {acc.has && <span className="st-tag on">{`${a(acc.trial ? 'trialUntil' : 'paidUntil')} ${fmtDate(acc.until, lang)}`}</span>}
          </p>
        )}
      </Panel>
    </div>
  );
}
