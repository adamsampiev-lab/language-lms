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
import { Stepper } from './Stepper';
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
        <Stepper names={[a('sPlat'), a('sLink'), a('sWhom'), a('sStart'), a('sLive')]} cur={4} hint={a('hLive')} />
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
        <Stepper names={[a('sCode'), a('sLesson'), a('sCall')]} cur={2} hint={a(live.following.meetingUrl ? 'hCall' : 'hCallWait')} />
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
        <>
        <Stepper names={[a('sCode'), a('sLesson'), a('sCall')]} cur={0} hint={a('hCode')} />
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
        </>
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
  const [step, setStep] = useState(-1); // 0 platform, 1 link, 2 for whom + start; -1 = not chosen yet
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
  useEffect(() => {
    if (user && user.role !== 'student') tutorCard(user.uid, true).then((c) => setCard(c ?? { name: user.name, telegram: '', whatsapp: '', email: '' }));
    else setCard(null);
  }, [user]);
  const room = card?.room ?? '';
  // a saved room: steps 1–2 are already done, the tutor starts on step 3
  const cur = step >= 0 ? step : room ? 2 : 0;
  const url = (cur === 2 && step < 0 ? room : link).trim();
  const okLink = /^https?:\/\/\S+$/i.test(link.trim());
  const start = async (u: string, save: boolean) => {
    if (!user) return onNeedSignIn();
    if (user.role === 'student') return onErr(a('tutorsOnly'));
    // open the call in the same tap (browsers block windows opened later)
    if (u) openUrl(u);
    setBusy(true);
    onErr('');
    try {
      if (save && card && u && u !== card.room) {
        const c = cleanCard({ ...card, name: card.name || user.name, room: u });
        await (await backend()).setTutorCard(c);
        tutorCard(user.uid, true);
        setCard(c);
      }
      await startLive(u, gid);
    } catch {
      onErr(a('errUnknown'));
    } finally {
      setBusy(false);
    }
  };
  if (card === undefined && user) return <div className="loading" />;
  const names = [a('sPlat'), a('sLink'), a('sWhom'), a('sStart'), a('sLive')];
  const hints = [a('hPlat'), a('hLink'), a('hWhom')];
  const p = detect(url);
  return (
    <div className="stack wizard">
      <Stepper names={names} cur={cur} hint={hints[cur]} />
      {cur === 0 && (
        <div className="quick-row">
          {PLATFORMS.filter((x) => x.create || x.id === 'jitsi' || x.id === 'telegram').map((x) => (
            <button
              key={x.id}
              className={`quick ${plat === x.id ? 'on' : ''}`}
              onClick={() => {
                setPlat(x.id);
                const r = TUTOR.rooms[x.id];
                if (r) setLink(r);
                else if (x.id === 'jitsi') setLink(jitsiRoom());
                else {
                  setLink('');
                  if (x.create) openUrl(x.create);
                }
                setStep(1);
              }}
            >
              <Logo p={x} size={32} />
              <span>{x.name[lang].replace('Yandex ', '').replace('ياندكس ', '')}</span>
            </button>
          ))}
        </div>
      )}
      {cur === 1 && (
        <>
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
          <div className="step-btns">
            <button className="btn ghost" onClick={() => setStep(0)}>
              {a('backStep')}
            </button>
            <button className="btn" disabled={!okLink} onClick={() => setStep(2)}>
              {a('next')}
            </button>
          </div>
        </>
      )}
      {cur === 2 && (
        <>
          {url && (
            <div className="room-ok">
              {p ? <Logo p={p} size={32} /> : <Icon name="video" />}
              <span className="room-t">
                <small className="muted">{step < 0 ? a('roomSaved') : a('meetingLink')}</small>
                <span dir="ltr" className="room-url">{url.replace(/^https?:\/\//, '')}</span>
              </span>
              <button className="btn small text" onClick={() => (setLink(url), setPlat(p?.id ?? ''), setStep(1))}>
                {a('change')}
              </button>
            </div>
          )}
          {groups.length > 0 && (
            <div className="pick-cards">
              {[{ id: '', name: a('oneStudent') }, ...groups.map((g) => ({ id: g.id, name: `${a('group')}: ${g.name}` }))].map((g) => (
                <button key={g.id || '-'} className={`pick-card ${gid === g.id ? 'on' : ''}`} onClick={() => setGid(g.id)}>
                  <span className="pk-dot" /> {g.name}
                </button>
              ))}
            </div>
          )}
          <button className="btn block glow big-start" disabled={busy} onClick={() => start(url, step >= 0 && keep)}>
            <Icon name="video" /> {a('startLessonNow')}
          </button>
          {step >= 0 && (
            <button className="btn text small" onClick={() => setStep(1)}>
              {a('backStep')}
            </button>
          )}
        </>
      )}
      <button className="btn text small" onClick={() => start('', false)}>
        {a('startNoVideo')}
      </button>
    </div>
  );
}
