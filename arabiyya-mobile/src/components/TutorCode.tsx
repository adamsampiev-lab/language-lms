// «Код репетитора» (owner 2027-01-01): the permanent code students connect with, and «Новый код», which
// disconnects every student until the new code is entered. Nothing of theirs is deleted.
import { useEffect, useState } from 'react';
import { backend, useLive, type Profile } from '../backend';
import { useA } from '../acc-strings';
import { openUrl } from '../classes';
import { useRunning } from '../running';
import { CopyBtn } from './Contact';
import { inviteLink } from './Groups';

export function TutorCode() {
  const a = useA();
  const [code, setCode] = useState('');
  const [cut, setCut] = useState<Profile[]>([]);
  const [st, setSt] = useState<'' | 'ask' | 'busy' | 'ok' | 'err'>('');
  const going = !!useLive().hosting || useRunning().length > 0;
  const waiting = () => backend().then((b) => b.listCut()).then(setCut, () => {});
  useEffect(() => {
    backend().then((b) => b.myInvite()).then(setCode, () => {});
    waiting();
  }, []);
  if (!code) return <div className="loading small" />;
  const link = inviteLink(code);
  const change = async () => {
    setSt('busy');
    try {
      setCode(await (await backend()).newInvite());
      setSt('ok');
    } catch {
      setSt('err');
    }
    waiting();
  };
  return (
    <>
      <p className="muted small">{a('tcHint')}</p>
      <div className="tc-row">
        <div className="pay-line tc-code">
          <b className="inv-code" dir="ltr">
            {code}
          </b>
          <CopyBtn text={code} />
        </div>
        <div className="btn-row">
          <button className="btn small" onClick={() => openUrl(`https://t.me/share/url?url=${encodeURIComponent(link)}&text=${encodeURIComponent(a('inviteMsg'))}`)}>
            Telegram
          </button>
          <button className="btn small ghost" onClick={() => openUrl(`https://wa.me/?text=${encodeURIComponent(`${a('inviteMsg')}\n${link}`)}`)}>
            WhatsApp
          </button>
          <button className="btn small ghost" disabled={st === 'busy'} onClick={() => setSt('ask')}>
            {a('tcNew')}
          </button>
        </div>
      </div>
      {(st === 'ask' || st === 'busy') && (
        <div className="cancel-ask stack" role="alertdialog" aria-label={a('tcNew')}>
          <span>{a(going ? 'tcGoing' : 'tcAsk')}</span>
          <div className="btn-row">
            {!going && (
              <button className="btn small danger" disabled={st === 'busy'} onClick={change}>
                {a('tcYes')}
              </button>
            )}
            <button className="btn small ghost" disabled={st === 'busy'} onClick={() => setSt('')}>
              {a('backStep')}
            </button>
          </div>
        </div>
      )}
      {st === 'ok' && <p className="form-ok" role="status">✓ {a('tcOk')}</p>}
      {st === 'err' && <p className="form-err" role="alert">{a('errUnknown')}</p>}
      {cut.length > 0 && (
        <p className="small">
          {a('tcWait')}: {cut.map((u) => u.name || u.email).join(', ')}
        </p>
      )}
    </>
  );
}
