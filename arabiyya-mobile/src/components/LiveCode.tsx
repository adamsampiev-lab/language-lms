// Lesson by code. Tutor: "Start the lesson" -> 6-letter code to send; every page the tutor opens
// (lesson step, words, grammar...) opens on the students' screens. Student: type the code and follow.
// LiveBanner sits under the top bar while a lesson runs, on every page.
import { useEffect, useState } from 'react';
import { backend, cleanCard, type Group, clearEnded, endLive, joinLive, leaveLive, setLiveMeeting, startLive, tutorCard, useAccount, useLive, normCode, type TutorCard } from '../backend';
import { useA } from '../acc-strings';
import { go } from '../router';
import { Icon } from './ui';
import { Panel } from './shell';
import { PLATFORMS, detect, jitsiRoom, Logo } from './platforms';
import { TUTOR } from '../config';
import { useSettings } from '../store';
import { setLiveSound, useLiveSound } from '../livesync';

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
        {live.hosting.groupId && <p className="form-ok">✓ {a('groupNotified')}</p>}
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
        {live.following.meetingUrl ? (
          <button className="btn block glow big-start" onClick={() => openUrl(live.following!.meetingUrl)}>
            <Icon name="video" /> {a('joinCall')}
          </button>
        ) : (
          <p className="muted small">{a('noCallYet')}</p>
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
        <TutorStart onNeedSignIn={needSignIn} onErr={setErr} />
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
  const sound = useLiveSound();
  const { user } = useAccount();
  const [glive, setGlive] = useState<Group | null>(null);
  const gkey = user?.role === 'student' ? user.groups.join() : '';
  useEffect(() => {
    if (!gkey) return setGlive(null);
    let off: (() => void) | undefined;
    backend().then((b) => (off = b.watchGroups(gkey.split(','), (gs) => setGlive(gs.find((g) => g.live) ?? null))));
    return () => off?.();
  }, [gkey]);
  if (glive && !live.hosting && !live.following)
    return (
      <div className="live-banner">
        <span className="live-dot-s" />
        <span className="lb-t">
          {a('groupLive')} «{glive.name}»
        </span>
        <button className="btn small glow" onClick={() => joinLive(glive.live)}>
          <Icon name="video" /> {a('connect')}
        </button>
      </div>
    );
  if (live.hosting)
    return (
      <div className="live-banner host">
        <span className="live-dot-s" />
        <span className="lb-t">
          <b dir="ltr">{live.hosting.code}</b> · {a('leading')}
        </span>
        {/* sound plays on the student's device; the tutor hears it too only when this is on */}
        <button
          className={`btn small ghost ${sound ? 'on' : ''}`}
          onClick={() => setLiveSound(!sound)}
          aria-pressed={sound}
          title={a('liveSoundHint')}
        >
          <Icon name={sound ? 'sound' : 'mute'} /> {a('liveSound')}
        </button>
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
          <button className="btn small glow" onClick={() => openUrl(live.following!.meetingUrl)}>
            <Icon name="video" /> {a('joinCall')}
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

// ---- tutor: start a lesson. With a saved standing room: one button. First time: 3 short steps
// (platform -> paste the link, kept as "my room" -> start).
function TutorStart({ onNeedSignIn, onErr }: { onNeedSignIn: () => void; onErr: (e: string) => void }) {
  const a = useA();
  const { lang } = useSettings();
  const { user } = useAccount();
  const [card, setCard] = useState<TutorCard | null | undefined>(undefined);
  const [edit, setEdit] = useState(false);
  const [plat, setPlat] = useState('');
  const [link, setLink] = useState('');
  const [keep, setKeep] = useState(true);
  const [busy, setBusy] = useState(false);
  const [groups, setGroups] = useState<Group[]>([]);
  const [gid, setGid] = useState('');
  useEffect(() => {
    if (user && user.role !== 'student')
      backend()
        .then((b) => b.listGroups())
        .then(setGroups, () => {});
  }, [user]);
  const forWhom =
    groups.length > 0 ? (
      <label className="fld">
        <span>{a('forWhom')}</span>
        <select value={gid} onChange={(e) => setGid(e.target.value)}>
          <option value="">{a('byCode')}</option>
          {groups.map((g) => (
            <option key={g.id} value={g.id}>
              {a('group')}: {g.name}
            </option>
          ))}
        </select>
      </label>
    ) : null;
  useEffect(() => {
    if (user && user.role !== 'student') tutorCard(user.uid, true).then((c) => setCard(c ?? { name: user.name, telegram: '', whatsapp: '', email: '' }));
    else setCard(null);
  }, [user]);
  const room = card?.room ?? '';
  const start = async (url: string, save: boolean) => {
    if (!user) return onNeedSignIn();
    if (user.role === 'student') return onErr(a('tutorsOnly'));
    // open the call in the same tap (browsers block windows opened later)
    if (url) openUrl(url);
    setBusy(true);
    onErr('');
    try {
      if (save && card && url !== card.room) {
        const c = cleanCard({ ...card, name: card.name || user.name, room: url });
        await (await backend()).setTutorCard(c);
        tutorCard(user.uid, true);
        setCard(c);
      }
      await startLive(url, gid);
    } catch {
      onErr(a('errUnknown'));
    } finally {
      setBusy(false);
    }
  };
  if (card === undefined && user) return <div className="loading" />;

  if (room && !edit) {
    const p = detect(room);
    return (
      <div className="stack">
        <div className="room-row">
          {p ? <Logo p={p} size={36} /> : <Icon name="video" />}
          <span className="room-t">
            <small className="muted">{a('myRoom')}</small>
            <span dir="ltr" className="room-url">{room.replace(/^https?:\/\//, '')}</span>
          </span>
          <button className="btn small text" onClick={() => (setEdit(true), setLink(room), setPlat(p?.id ?? ''))}>
            {a('change')}
          </button>
        </div>
        {forWhom}
        <button className="btn block glow big-start" disabled={busy} onClick={() => start(room, false)}>
          <Icon name="video" /> {a('startLessonNow')}
        </button>
        <p className="muted small">{a('startNowHint')}</p>
        <button className="btn text small" onClick={() => start('', false)}>
          {a('startNoVideo')}
        </button>
      </div>
    );
  }

  const step = !plat ? 1 : !/^https?:\/\/\S+$/i.test(link.trim()) ? 2 : 3;
  return (
    <div className="stack wizard">
      <div className="wiz-steps" aria-label={`${a('step')} ${step} / 3`}>
        {[1, 2, 3].map((n) => (
          <span key={n} className={n < step ? 'done' : n === step ? 'on' : ''}>
            {n < step ? '✓' : n}
          </span>
        ))}
        <small className="muted">
          {a('step')} {step} / 3
        </small>
      </div>
      <div className={`wiz ${step === 1 ? 'on' : 'done'}`}>
        <b>1. {a('wiz1')}</b>
        <div className="quick-row">
          {PLATFORMS.filter((p) => p.create || p.id === 'jitsi' || p.id === 'telegram').map((p) => (
            <button
              key={p.id}
              className={`quick ${plat === p.id ? 'on' : ''}`}
              onClick={() => {
                setPlat(p.id);
                const r = TUTOR.rooms[p.id];
                if (r) return setLink(r);
                if (p.id === 'jitsi') return setLink(jitsiRoom());
                setLink('');
                if (p.create) openUrl(p.create);
              }}
            >
              <Logo p={p} size={32} />
              <span>{p.name[lang].replace('Yandex ', '').replace('ياندكس ', '')}</span>
            </button>
          ))}
        </div>
      </div>
      {plat && (
        <div className={`wiz ${step === 2 ? 'on' : 'done'}`}>
          <b>2. {a('wiz2')}</b>
          <small className="muted">{plat === 'telegram' ? a('wiz2tg') : a('wiz2hint')}</small>
          <div className="paste-row">
            <input dir="ltr" inputMode="url" value={link} onChange={(e) => setLink(e.target.value)} placeholder="https://" />
            {'clipboard' in navigator && 'readText' in navigator.clipboard && (
              <button className="btn small ghost" onClick={async () => setLink((await navigator.clipboard.readText().catch(() => '')).trim() || link)}>
                <Icon name="copy" /> {a('paste')}
              </button>
            )}
          </div>
          <label className="chk">
            <input type="checkbox" checked={keep} onChange={(e) => setKeep(e.target.checked)} />
            <span>{a('keepRoom')}</span>
          </label>
        </div>
      )}
      {step === 3 && (
        <div className="wiz on">
          <b>3. {a('wiz3')}</b>
          {forWhom}
          <button className="btn block glow big-start" disabled={busy} onClick={() => (setEdit(false), start(link.trim(), keep))}>
            <Icon name="video" /> {a('startLessonNow')}
          </button>
        </div>
      )}
      {edit && (
        <button className="btn text small" onClick={() => setEdit(false)}>
          {a('cancel')}
        </button>
      )}
      <button className="btn text small" onClick={() => start('', false)}>
        {a('startNoVideo')}
      </button>
    </div>
  );
}
