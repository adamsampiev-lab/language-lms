// «Записаться на пробный урок» (owner 2026-12-30: many people have no Telegram in the browser): leave
// a contact right here, or take the nickname or the QR code and write from any device.
import { useEffect, useState } from 'react';
import { createPortal } from 'react-dom';
import { TUTOR } from '../config';
import { backend, useAccount, type TrialRequest } from '../backend';
import { fmtDate, useA } from '../acc-strings';
import { useI18n } from '../i18n';
import { go } from '../router';
import { Icon } from './ui';

export function CopyBtn({ text }: { text: string }) {
  const a = useA();
  const [ok, setOk] = useState(false);
  return (
    <button
      type="button"
      className="btn small ghost"
      onClick={() =>
        void navigator.clipboard?.writeText(text).then(() => {
          setOk(true);
          setTimeout(() => setOk(false), 1500);
        })
      }
    >
      <Icon name="copy" /> {a(ok ? 'copied' : 'copyIt')}
    </button>
  );
}

export function Qr({ url }: { url: string }) {
  const a = useA();
  const [d, setD] = useState<{ n: number; path: string } | null>(null);
  useEffect(() => {
    let on = true;
    void import('qrcode-generator').then(({ default: make }) => {
      const q = make(0, 'M');
      q.addData(url);
      q.make();
      const n = q.getModuleCount();
      let path = '';
      for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) if (q.isDark(y, x)) path += `M${x + 3} ${y + 3}h1v1h-1z`;
      if (on) setD({ n: n + 6, path });
    }).catch(() => {});
    return () => void (on = false);
  }, [url]);
  if (!d) return <span className="qr" />;
  return (
    <svg className="qr" viewBox={`0 0 ${d.n} ${d.n}`} role="img" aria-label={a('ctQrAlt')} shapeRendering="crispEdges">
      <path fill="#fff" d={`M0 0h${d.n}v${d.n}H0z`} />
      <path fill="#000" d={d.path} />
    </svg>
  );
}

function RequestForm() {
  const a = useA();
  const { lang } = useI18n();
  const [mine, setMine] = useState<TrialRequest | null | undefined>(undefined);
  const [edit, setEdit] = useState(false);
  const [contact, setContact] = useState('');
  const [when, setWhen] = useState('');
  const [state, setState] = useState<'' | 'busy' | 'short' | 'err'>('');
  useEffect(() => {
    backend()
      .then((b) => b.myTrial())
      .then(
        (r) => {
          setMine(r);
          if (r) (setContact(r.contact), setWhen(r.when));
        },
        () => setMine(null),
      );
  }, []);
  if (mine === undefined) return <div className="loading" />;
  if (mine && !mine.done && !edit)
    return (
      <div className="stack">
        <p className="form-ok">
          {a('ctSent')} <b dir="auto">{mine.contact}</b>
        </p>
        <small className="muted">{fmtDate(mine.at, lang)}</small>
        <button type="button" className="btn ghost small" onClick={() => setEdit(true)}>
          {a('ctEdit')}
        </button>
      </div>
    );
  return (
    <form
      className="stack"
      onSubmit={async (e) => {
        e.preventDefault();
        const c = contact.trim();
        if (c.length < 3) return setState('short');
        setState('busy');
        try {
          const b = await backend();
          await b.sendTrial(c, when.trim());
          setMine(await b.myTrial());
          setEdit(false);
          setState('');
        } catch {
          setState('err');
        }
      }}
    >
      <label className="fld">
        <span>{a('ctHow')}</span>
        <input value={contact} maxLength={100} onChange={(e) => (setContact(e.target.value), setState(''))} placeholder="@username, +7 900 000 00 00" dir="auto" autoComplete="off" />
      </label>
      <label className="fld">
        <span>{a('ctWhen')}</span>
        <input value={when} maxLength={200} onChange={(e) => setWhen(e.target.value)} placeholder={a('ctWhenEx')} dir="auto" autoComplete="off" />
      </label>
      {state === 'short' && <p className="form-err">{a('ctShort')}</p>}
      {state === 'err' && <p className="form-err">{a('ctErr')}</p>}
      <button className="btn block" disabled={state === 'busy'}>
        {a('ctSend')}
      </button>
      <small className="muted">{a('ctPrivate')}</small>
    </form>
  );
}

export function ContactSheet({ onClose }: { onClose: () => void }) {
  const a = useA();
  const { user } = useAccount();
  const nick = TUTOR.telegram;
  useEffect(() => {
    const esc = (e: KeyboardEvent) => e.key === 'Escape' && onClose();
    window.addEventListener('keydown', esc);
    return () => window.removeEventListener('keydown', esc);
  }, [onClose]);
  return createPortal(
    <div className="sheet-bg" onClick={onClose}>
      <div className="sheet contact-sheet" onClick={(e) => e.stopPropagation()} role="dialog" aria-modal="true" aria-labelledby="ct-t">
        <span className="sheet-handle" />
        <div className="ct-head">
          <h2 id="ct-t" className="display">
            {a('mTrial')}
          </h2>
          <button type="button" className="icon-btn" onClick={onClose} aria-label={a('close')} title={a('close')}>
            <Icon name="close" />
          </button>
        </div>
        {user ? (
          <RequestForm />
        ) : (
          <div className="stack">
            <p className="muted">{a('ctGuest')}</p>
            <button
              type="button"
              className="btn block"
              onClick={() => {
                sessionStorage.setItem('authMode', 'up');
                onClose();
                go('/account');
              }}
            >
              {a('signUp')}
            </button>
          </div>
        )}
        {nick && (
          <div className="ct-or">
            <b>{a('ctSelf')}</b>
            <div className="pay-line">
              <span className="pay-line-t">
                <small className="muted">Telegram</small>
                <b className="pay-value" dir="ltr">
                  @{nick}
                </b>
              </span>
              <CopyBtn text={`@${nick}`} />
            </div>
            <div className="ct-qr">
              <Qr url={`https://t.me/${nick}`} />
              <div className="stack">
                <span>{a('ctQr')}</span>
                <a className="btn ghost small" href={`https://t.me/${nick}?text=${encodeURIComponent(a('mTrialMsg'))}`} target="_blank" rel="noopener">
                  <Icon name="send" /> {a('ctOpen')}
                </a>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>,
    document.body,
  );
}
