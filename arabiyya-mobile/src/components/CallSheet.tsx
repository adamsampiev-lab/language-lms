// «Урок начался» → «Открыть видеозвонок»: one window for the tutor and the student. The tutor chooses the
// platform and the link. A calendar lesson keeps the link for the next time; a lesson without the calendar
// has none of its own, so the platforms stand in the window at once and the link is new (owner 2027-01-01).
import { useEffect, useRef, useState } from 'react';
import { createPortal } from 'react-dom';
import { backend, cleanCard, setLiveMeeting, tutorCard, useAccount, useLive, type LiveDoc } from '../backend';
import { useA } from '../acc-strings';
import { setCall, useCall, useCallOpen } from '../calls';
import { openUrl } from '../classes';
import { useSettings } from '../store';
import { useShareCode } from './LiveBanner';
import { jitsiRoom, Logo, PLATFORMS } from './platforms';
import { Icon } from './ui';

const isUrl = (s: string) => /^https?:\/\/\S+$/i.test(s.trim());

export function CallSheet() {
  const open = useCallOpen();
  const live = useLive();
  const { step } = useCall();
  const doc = live.hosting ?? live.following;
  if (!open || !doc) return null;
  const skip = () => setCall({ called: doc.code, step: '' });
  return createPortal(
    <Sheet onClose={skip}>{!live.hosting ? <Student doc={doc} skip={skip} /> : step ? <LinkSteps doc={doc} skip={skip} /> : <Tutor doc={doc} unsent={!!live.unsent} skip={skip} />}</Sheet>,
    document.body,
  );
}

function Sheet({ onClose, children }: { onClose: () => void; children: React.ReactNode }) {
  const box = useRef<HTMLDivElement>(null);
  const close = useRef(onClose);
  close.current = onClose;
  useEffect(() => {
    box.current?.focus();
    const esc = (e: KeyboardEvent) => e.key === 'Escape' && close.current();
    window.addEventListener('keydown', esc);
    return () => window.removeEventListener('keydown', esc);
  }, []);
  return (
    <div className="sheet-bg call-bg" onClick={onClose}>
      <div className="sheet call-sheet" ref={box} tabIndex={-1} role="dialog" aria-modal="true" aria-labelledby="call-t" onClick={(e) => e.stopPropagation()}>
        {children}
      </div>
    </div>
  );
}

function CallBtn({ onClick }: { onClick: () => void }) {
  const a = useA();
  return (
    <button className="btn block big-start" onClick={onClick}>
      <Icon name="video" /> {a('openCall')}
    </button>
  );
}
function Skip({ onClick }: { onClick: () => void }) {
  const a = useA();
  return (
    <button className="btn text call-skip" onClick={onClick}>
      {a('noCall')}
    </button>
  );
}

function Student({ doc, skip }: { doc: LiveDoc; skip: () => void }) {
  const a = useA();
  return (
    <>
      <h2 id="call-t">{a('youIn')}</h2>
      <p className="muted">{a('callLeft')}</p>
      <CallBtn onClick={() => (openUrl(doc.meetingUrl), skip())} />
      <Skip onClick={skip} />
    </>
  );
}

function Tutor({ doc, unsent, skip }: { doc: LiveDoc; unsent: boolean; skip: () => void }) {
  const a = useA();
  const byCode = unsent || (!doc.groupId && !doc.title);
  return (
    <>
      <h2 id="call-t">{a('lessonOn')}</h2>
      {byCode ? (
        <>
          <p className="muted">{a('sendThisCode')}</p>
          <ShareCode doc={doc} />
        </>
      ) : (
        <p className="muted">{a(doc.groupId ? 'sentGroup' : 'sentOne')}</p>
      )}
      {doc.meetingUrl || doc.classId ? (
        <CallBtn onClick={() => (doc.meetingUrl ? (openUrl(doc.meetingUrl), skip()) : setCall({ step: 'plat' }))} />
      ) : (
        <>
          <b className="call-ask">{a('pickPlat')}</b>
          <LinkSteps doc={doc} skip={skip} bare />
        </>
      )}
      <Skip onClick={skip} />
    </>
  );
}

export function ShareCode({ doc }: { doc: LiveDoc }) {
  const a = useA();
  const share = useShareCode(doc);
  const [ok, setOk] = useState(false);
  return (
    <div className="call-code">
      <b className="inv-code" dir="ltr">
        {doc.code}
      </b>
      <div className="btn-row">
        <button className="btn small ghost" onClick={share.telegram}>
          Telegram
        </button>
        <button className="btn small ghost" onClick={share.whatsapp}>
          WhatsApp
        </button>
        <button className="btn small ghost" onClick={() => (share.copy(), setOk(true), setTimeout(() => setOk(false), 1500))}>
          {a(ok ? 'copied' : 'copyIt')}
        </button>
      </div>
    </div>
  );
}

/** The platform, then its link, which goes to the running lesson at once. */
function LinkSteps({ doc, skip, bare }: { doc: LiveDoc; skip: () => void; bare?: boolean }) {
  return (
    <LinkPick
      bare={bare}
      keep={!!doc.classId}
      onDone={(url, open) => {
        setLiveMeeting(url);
        if (open) openUrl(url);
        skip();
      }}
    />
  );
}
/** keep = the link becomes the tutor's saved one (lessons from the calendar); bare = no heading of its own. */
export function LinkPick({ onDone, keep, bare }: { onDone: (url: string, open: boolean) => void; keep?: boolean; bare?: boolean }) {
  const a = useA();
  const { lang } = useSettings();
  const { user } = useAccount();
  const { step, plat } = useCall();
  const [link, setLink] = useState('');
  const save = async (raw: string, open: boolean) => {
    const url = raw.trim();
    onDone(url, open);
    if (!user || !keep) return;
    const old = await tutorCard(user.uid, true);
    const c = cleanCard({ ...(old ?? { name: user.name, telegram: '', whatsapp: '', email: '' }), name: old?.name || user.name, room: url });
    await (await backend()).setTutorCard(c).catch(() => {});
    tutorCard(user.uid, true);
  };
  const p = PLATFORMS.find((x) => x.id === plat);
  if (step === 'paste')
    return (
      <form className="stack" onSubmit={(e) => (e.preventDefault(), isUrl(link) && void save(link, false))}>
        <h2 id="call-t">{a('pasteCall')}</h2>
        <p className="muted">{a(plat === 'telegram' ? 'wiz2tg' : 'pasteCallHint').replace('{x}', p?.name[lang] ?? '')}</p>
        <div className="paste-row">
          <input dir="ltr" inputMode="url" aria-label={a('pasteCall')} value={link} onChange={(e) => setLink(e.target.value)} placeholder="https://" />
          {'clipboard' in navigator && 'readText' in navigator.clipboard && (
            <button type="button" className="btn small ghost" onClick={async () => setLink((await navigator.clipboard.readText().catch(() => '')).trim() || link)}>
              {a('paste')}
            </button>
          )}
        </div>
        <button className="btn block" disabled={!isUrl(link)}>
          {a('ready')}
        </button>
        <button type="button" className="btn text" onClick={() => setCall({ step: 'plat' })}>
          {a('backStep')}
        </button>
      </form>
    );
  return (
    <>
      {!bare && (
        <>
          <h2 id="call-t">{a('whereCall')}</h2>
          {keep && <p className="muted">{a('whereCallHint')}</p>}
        </>
      )}
      <div className="pf-list call-plats">
        {PLATFORMS.filter((x) => x.create || x.id === 'jitsi' || x.id === 'telegram').map((x) => (
          <div key={x.id} className="pf-item">
            <button
              className="pf-row"
              onClick={() => {
                if (x.id === 'jitsi') return void save(jitsiRoom(), true); // the link is made here, the call opens in the same tap
                if (x.create) openUrl(x.create);
                setCall({ step: 'paste', plat: x.id });
              }}
            >
              <Logo p={x} size={32} />
              <span className="pf-t">
                <b>{x.name[lang]}</b>
              </span>
              <span className="pf-go" aria-hidden="true" />
            </button>
          </div>
        ))}
      </div>
    </>
  );
}
