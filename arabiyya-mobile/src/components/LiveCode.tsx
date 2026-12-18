// Lesson by code. Tutor: "Start the lesson" -> 6-letter code to send; every page the tutor opens
// (lesson step, words, grammar...) opens on the students' screens. Student: type the code and follow.
// LiveBanner sits under the top bar while a lesson runs, on every page.
import { useState } from 'react';
import { clearEnded, endLive, joinLive, leaveLive, setLiveMeeting, startLive, useAccount, useLive, normCode } from '../backend';
import { useA } from '../acc-strings';
import { go } from '../router';
import { Icon } from './ui';
import { Panel } from './shell';
import { PLATFORMS, detect, jitsiRoom, Logo } from './platforms';
import { TUTOR } from '../config';
import { useSettings } from '../store';

const openUrl = (u: string) => window.open(u, '_blank', 'noopener');

export function CodeLesson({ tutor }: { tutor: boolean }) {
  const a = useA();
  const { user } = useAccount();
  const live = useLive();
  const [code, setCode] = useState('');
  const [meet, setMeet] = useState('');
  const [err, setErr] = useState('');
  const [busy, setBusy] = useState(false);
  const [copied, setCopied] = useState(false);
  const { lang } = useSettings();

  const needSignIn = () => {
    sessionStorage.setItem('afterAuth', '/live');
    go('/account');
  };

  if (live.hosting) {
    const c = live.hosting.code;
    const join = `${location.origin}${location.pathname}#/join/${c}`;
    const video = live.hosting.meetingUrl;
    const msg = `${a('codeMsg')} ${c}\n${join}` + (video ? `\n${a('video')}: ${video}` : '');
    return (
      <Panel className="join-card code-card reveal">
        <span className="join-label">{a('yourCode')}</span>
        <div className="big-code" dir="ltr">
          {c}
        </div>
        <div className="share-row">
          <button className="btn" onClick={() => openUrl(`https://t.me/share/url?url=${encodeURIComponent(join)}&text=${encodeURIComponent(`${a('codeMsg')} ${c}` + (video ? `\n${a('video')}: ${video}` : ''))}`)}>
            <Icon name="send" /> Telegram
          </button>
          <button className="btn ghost" onClick={() => openUrl(`https://wa.me/?text=${encodeURIComponent(msg)}`)}>
            <Icon name="send" /> WhatsApp
          </button>
          <button
            className="btn ghost"
            onClick={() => {
              navigator.clipboard?.writeText(msg);
              setCopied(true);
              setTimeout(() => setCopied(false), 1500);
            }}
          >
            <Icon name="copy" /> {copied ? '✓' : a('sendCode')}
          </button>
        </div>
        <label className="fld">
          <span>{a('meetingLink')}</span>
          <input
            dir="ltr"
            inputMode="url"
            value={meet || live.hosting.meetingUrl}
            onChange={(e) => setMeet(e.target.value)}
            onBlur={() => meet && setLiveMeeting(meet.trim())}
            placeholder="https://"
          />
        </label>
        <button className="btn ghost danger block" onClick={() => endLive()}>
          {a('endLesson')}
        </button>
      </Panel>
    );
  }

  if (live.following)
    return (
      <Panel className="join-card code-card reveal">
        <span className="join-label">
          {a('following')} {live.following.tutorName} · <span dir="ltr">{live.following.code}</span>
        </span>
        {live.following.meetingUrl && (
          <button className="btn block" onClick={() => openUrl(live.following!.meetingUrl)}>
            <Icon name="video" /> {a('video')}
          </button>
        )}
        <button className="btn ghost block" onClick={leaveLive}>
          {a('leave')}
        </button>
      </Panel>
    );

  return (
    <Panel className="join-card code-card reveal">
      <span className="join-label">
        <Icon name="users" /> {a('codeLesson')}
      </span>
      <p className="muted small">{a(tutor ? 'codeTutorText' : 'codeStudentText')}</p>
      {live.ended && (
        <p className="form-ok" onClick={clearEnded}>
          {a('ended')}
        </p>
      )}
      {tutor ? (
        <>
          <span className="fld-l">{a('pickPlatform')}</span>
          <div className="quick-row">
            {PLATFORMS.filter((p) => p.create || p.id === 'jitsi').map((p) => {
              const on = !!meet && detect(meet)?.id === p.id;
              return (
                <button
                  key={p.id}
                  className={`quick ${on ? 'on' : ''}`}
                  onClick={() => {
                    const room = TUTOR.rooms[p.id];
                    if (room) return setMeet(room); // a standing room: nothing to create
                    if (p.id === 'jitsi') return setMeet(jitsiRoom());
                    setMeet('');
                    openUrl(p.create!);
                  }}
                >
                  <Logo p={p} size={32} />
                  <span>{p.name[lang].replace('Yandex ', '').replace('ياندكس ', '')}</span>
                </button>
              );
            })}
          </div>
          <label className="fld">
            <span>{a('pasteMeeting')}</span>
            <input dir="ltr" inputMode="url" value={meet} onChange={(e) => setMeet(e.target.value)} placeholder="https://" />
          </label>
          <button
            className="btn block glow"
            disabled={busy}
            onClick={async () => {
              if (!user) return needSignIn();
              if (user.role === 'student') return setErr(a('tutorsOnly'));
              setBusy(true);
              setErr('');
              try {
                await startLive(meet.trim());
              } catch {
                setErr(a('errUnknown'));
              } finally {
                setBusy(false);
              }
            }}
          >
            <Icon name="video" /> {a('startByCode')}
          </button>
          <p className="muted small">{a('noVideoHint')}</p>
        </>
      ) : (
        <form
          className="code-form"
          onSubmit={async (e) => {
            e.preventDefault();
            if (!user) return needSignIn();
            setBusy(true);
            setErr('');
            const ok = await joinLive(code);
            setBusy(false);
            if (!ok) setErr(a('badCode'));
          }}
        >
          <input
            className="code-input"
            dir="ltr"
            autoCapitalize="characters"
            autoComplete="off"
            placeholder={a('enterCode')}
            value={code}
            onChange={(e) => setCode(normCode(e.target.value))}
          />
          <button className="btn" disabled={busy || code.length !== 6}>
            {a('joinLesson')}
          </button>
        </form>
      )}
      {!user && <p className="muted small">{a('signInFirst')}</p>}
      {err && <p className="form-err">{err}</p>}
    </Panel>
  );
}

export function LiveBanner() {
  const a = useA();
  const live = useLive();
  if (live.hosting)
    return (
      <div className="live-banner host">
        <span className="live-dot-s" />
        <span className="lb-t">
          <b dir="ltr">{live.hosting.code}</b> · {a('leading')}
        </span>
        <button className="btn small ghost" onClick={() => go('/live')} aria-label={a('sendCode')} title={a('sendCode')}>
          <Icon name="send" />
        </button>
        <button className="btn small ghost danger" onClick={() => endLive()}>
          {a('endLesson')}
        </button>
      </div>
    );
  if (live.following)
    return (
      <div className="live-banner">
        <span className="live-dot-s" />
        <span className="lb-t">
          {a('following')} {live.following.tutorName}
        </span>
        {live.following.meetingUrl && (
          <button className="btn small" onClick={() => openUrl(live.following!.meetingUrl)}>
            <Icon name="video" /> {a('video')}
          </button>
        )}
        <button className="btn small ghost" onClick={leaveLive}>
          {a('leave')}
        </button>
      </div>
    );
  if (live.ended)
    return (
      <div className="live-banner" onClick={clearEnded}>
        <span className="lb-t">{a('ended')}</span>
        <button className="btn small ghost">✕</button>
      </div>
    );
  return null;
}
