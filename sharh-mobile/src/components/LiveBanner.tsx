// The strip under the top bar while a live lesson runs, on every page (owner 2026-12-27).
// Tutor: who the lesson is with, connected or not, the code to send, sound, end.
// Student: "the tutor started a lesson, join"; in the lesson: sound when the phone blocks it, the call.
import { useEffect, useRef, useState } from 'react';
import { clearEnded, endLive, endOther, joinLive, leaveLive, resumeLive, useAccount, useLive, useLiveWho, type LiveDoc } from '../backend';
import { openUrl } from '../classes';
import { useA } from '../acc-strings';
import { setLiveSound, tellSound, useLiveSound, useStudentMute } from '../livesync';
import { unlockSound, useSoundReady } from '../audio';
import { useGroupNames, useRunning } from '../running';
import { setCall } from '../calls';
import { CallSheet } from './CallSheet';
import { SendInbox } from './SendInbox';
import { Icon } from './ui';

/** The message with the code and the link: the link joins the lesson at once. */
export function useShareCode(doc: LiveDoc) {
  const a = useA();
  const link = `${location.origin}${location.pathname}#/join/${doc.code}`;
  const text = `${a('codeMsg')} ${doc.code}` + (doc.meetingUrl ? `\n${a('video')}: ${doc.meetingUrl}` : '');
  const all = `${text}\n${link}`;
  return {
    telegram: () => openUrl(`https://t.me/share/url?url=${encodeURIComponent(link)}&text=${encodeURIComponent(text)}`),
    whatsapp: () => openUrl(`https://wa.me/?text=${encodeURIComponent(all)}`),
    copy: () => navigator.clipboard?.writeText(all).catch(() => {}),
  };
}

/** The strip and the window about the video call. */
export function LiveBanner() {
  return (
    <>
      <Strip />
      <CallSheet />
    </>
  );
}

function Strip() {
  const live = useLive();
  const { user } = useAccount();
  const running = useRunning();
  const a = useA();
  if (live.hosting) return <Lead doc={live.hosting} />;
  if (live.following) return <Follow doc={live.following} />;
  const r = running[0];
  if (r && user && user.role !== 'student') return <Return code={r.code} doc={r.doc} title={r.title} />;
  // «Урок по коду» shows the same as a large card
  if (r && user && !location.hash.startsWith('#/live'))
    return (
      <div className="live-banner stu">
        <Who on title={r.title ? `${a('groupLive')} «${r.title}»` : a('tutorStarted')} text={r.doc.tutorName} />
        <button className="btn small go" onClick={() => (unlockSound(), joinLive(r.code))}>
          {a('enterLesson')}
        </button>
      </div>
    );
  if (live.ended)
    return (
      <div className="live-banner stu">
        <span className="lb-t">{a('ended')}</span>
        <button className="btn small" onClick={clearEnded} aria-label={a('close')}>
          <Icon name="close" />
        </button>
      </div>
    );
  return null;
}

function Who({ on, title, text }: { on: boolean; title: string; text?: string }) {
  return (
    <div className="lb-who">
      <i className={`lb-dot ${on ? 'on' : ''}`} />
      <div>
        <b>{title}</b>
        {text && <small>{text}</small>}
      </div>
    </div>
  );
}

/** The tutor's own lesson still runs, but this tab does not lead it (closed tab, another device). */
function Return({ code, doc, title }: { code: string; doc: LiveDoc; title: string }) {
  const a = useA();
  const [busy, setBusy] = useState(false);
  return (
    <div className="live-banner host">
      <Who on={false} title={title ? `${a('lessonIs')}: ${title}` : a('lessonIs')} text={a('stillRuns')} />
      <span className="lb-gap" />
      <button className="btn small send" disabled={busy} onClick={() => (setBusy(true), resumeLive(code).finally(() => setBusy(false)))}>
        {a('backToLesson')}
      </button>
      <button className="btn small end" disabled={busy} onClick={() => endOther(doc)}>
        {a('endLesson')}
      </button>
    </div>
  );
}

function Lead({ doc }: { doc: LiveDoc }) {
  const a = useA();
  const sound = useLiveSound();
  const silent = useStudentMute();
  const who = useLiveWho();
  const members = useGroupNames(doc.groupId ?? '');
  const [menu, setMenu] = useState<'' | 'more' | 'send' | 'inbox' | 'who'>('');
  const [copied, setCopied] = useState(false);
  const share = useShareCode(doc);
  const box = useRef<HTMLDivElement>(null);
  useEffect(() => {
    if (!menu) return;
    const out = (e: Event) => !box.current?.contains(e.target as Node) && setMenu('');
    const esc = (e: KeyboardEvent) => e.key === 'Escape' && setMenu('');
    document.addEventListener('pointerdown', out);
    document.addEventListener('keydown', esc);
    return () => (document.removeEventListener('pointerdown', out), document.removeEventListener('keydown', esc));
  }, [menu]);

  // the group's students first, then anyone who came by the code
  const all = [...members.map((m) => ({ ...m, on: !!who.find((w) => w.uid === m.uid)?.on })), ...who.filter((w) => !members.some((m) => m.uid === w.uid))];
  const on = all.filter((x) => x.on);
  const many = !!doc.groupId || all.length > 1;
  const name = (doc.title && doc.groupId ? `${a('group').toLowerCase()} «${doc.title}»` : doc.title) || (many ? '' : all[0]?.name) || '';
  const state = many ? `${a('onLesson')} ${on.length} ${a('stepOf')} ${all.length}` : a(on.length ? (silent ? 'stuMute' : 'onLesson') : all.length ? 'wentAway' : 'waitStudent');
  const pick = (f: () => void) => () => (f(), setMenu(''));
  return (
    <div className="live-banner host" ref={box}>
      <div className="lb-who">
        <i className={`lb-dot ${on.length ? 'on' : ''}`} />
        <div>
          <b>{name || a('goingOn')}</b>
          {many ? (
            <button className={`lb-cnt ${on.length ? 'on' : ''}`} aria-expanded={menu === 'who'} onClick={() => setMenu(menu === 'who' ? '' : 'who')}>
              {state}
              <svg viewBox="0 0 24 24" aria-hidden="true">
                <path d="M6 9l6 6 6-6z" fill="currentColor" />
              </svg>
            </button>
          ) : (
            <small className={on.length ? 'on' : ''} role="status">
              {state}
            </small>
          )}
        </div>
      </div>
      <button className="btn small go lb-call" aria-label={a('joinCall')} title={a('joinCall')} onClick={() => (doc.meetingUrl ? openUrl(doc.meetingUrl) : setCall({ step: 'plat' }))}>
        <Icon name="video" /> <span className="lb-l">{a('joinCall')}</span>
      </button>
      <button className="btn small lb-more" aria-label={a('more')} title={a('more')} aria-expanded={menu === 'more'} onClick={() => setMenu(menu === 'more' ? '' : 'more')}>
        <svg viewBox="0 0 24 24" aria-hidden="true">
          <path d="M5 10a2 2 0 1 0 0 4 2 2 0 0 0 0-4zm7 0a2 2 0 1 0 0 4 2 2 0 0 0 0-4zm7 0a2 2 0 1 0 0 4 2 2 0 0 0 0-4z" fill="currentColor" />
        </svg>
      </button>
      <button className="btn small end" aria-label={a('endLesson')} onClick={() => endLive()}>
        {a('endShort')}
      </button>
      {menu === 'more' && (
        <div className="lb-menu lb-rows">
          {/* sound plays on the student's device; the tutor hears it too only when this is on */}
          <button onClick={() => setLiveSound(!sound)} aria-pressed={sound} title={a('liveSoundHint')}>
            <span>
              <b>{a('liveSound')}</b>
              <small>{a(sound ? 'on' : 'off')}</small>
            </span>
            <Icon name={sound ? 'sound' : 'mute'} />
          </button>
          <button onClick={() => setMenu('send')}>
            <span>
              <b>{a('yourCode')}</b>
              <small>{a('codeHint')}</small>
            </span>
            <b className="lb-code" dir="ltr">
              {doc.code}
            </b>
          </button>
          <button onClick={pick(() => setCall({ step: 'plat' }))}>
            <span>
              <b>{a('changeCall')}</b>
              <small>{a('changeCallHint')}</small>
            </span>
          </button>
        </div>
      )}
      {menu === 'send' && (
        <div className="lb-menu">
          <p className="lb-msg">
            {a('codeMsg')} <b dir="ltr">{doc.code}</b>
            <br />
            {a('codeMsgLink')}
          </p>
          <button className="btn small" onClick={() => setMenu('inbox')}>
            <Icon name="mail" /> {a('toInbox')}
          </button>
          <button className="btn small" onClick={pick(share.telegram)}>
            Telegram
          </button>
          <button className="btn small" onClick={pick(share.whatsapp)}>
            WhatsApp
          </button>
          <button className="btn small" onClick={() => (share.copy(), setCopied(true), setTimeout(() => setCopied(false), 1500))}>
            <Icon name="copy" /> {copied ? a('copied') : a('copyIt')}
          </button>
        </div>
      )}
      {menu === 'inbox' && (
        <div className="lb-menu">
          <SendInbox doc={doc} />
        </div>
      )}
      {menu === 'who' && (
        <div className="lb-menu who">
          <b>{a('whoHere')}</b>
          <ul>
            {all.map((x) => (
              <li key={x.uid}>
                <i className={x.on ? 'on' : ''} />
                <span>{x.name}</span>
                <small>{a(x.on ? 'online' : 'notHere')}</small>
              </li>
            ))}
          </ul>
          {on.length < all.length && (
            <button className="btn small" onClick={() => setMenu('send')}>
              <Icon name="send" /> {a('sendToAbsent')}
            </button>
          )}
        </div>
      )}
    </div>
  );
}

function Follow({ doc }: { doc: LiveDoc }) {
  const a = useA();
  const blocked = !useSoundReady();
  useEffect(() => tellSound(!blocked), [blocked, doc.code]);
  // the tutor changed the link during the lesson: the button says so until it is pressed
  const [known, setKnown] = useState(doc.meetingUrl);
  const fresh = !!known && doc.meetingUrl !== known;
  useEffect(() => {
    if (!known) setKnown(doc.meetingUrl);
  }, [known, doc.meetingUrl]);
  return (
    <div className="live-banner stu in">
      <Who on title={a('goingOn')} text={`${a('roleTutor')} ${doc.tutorName}`} />
      {blocked && (
        <button className="btn small go" onClick={() => unlockSound(true)}>
          <Icon name="sound" /> {a('soundOn')}
        </button>
      )}
      {doc.meetingUrl && (
        <button className={`btn small ${blocked ? '' : 'go'}`} aria-label={a(fresh ? 'newCall' : 'joinCall')} onClick={() => (setKnown(doc.meetingUrl), openUrl(doc.meetingUrl))}>
          <Icon name="video" /> {a(fresh ? 'newCall' : 'callShort')}
        </button>
      )}
      <button className="btn small" onClick={leaveLive}>
        {a('leave')}
      </button>
    </div>
  );
}
