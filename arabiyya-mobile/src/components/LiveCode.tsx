// Lesson by code. Tutor: "Start the lesson" -> 6-letter code to send; every page the tutor opens
// (lesson step, words, grammar...) opens on the students' screens. Student: type the code and follow.
import { useEffect, useState } from 'react';
import { backend, cleanCard, type Group, type LiveDoc, clearEnded, endLive, leaveLive, setLiveMeeting, startLive, tutorCard, useAccount, useLive, type TutorCard } from '../backend';
import { useShareCode } from './LiveBanner';
import { SendInbox } from './SendInbox';
import { CodeField } from './CodeField';
import { useA } from '../acc-strings';
import { go } from '../router';
import { Icon } from './ui';
import { Panel } from './shell';
import { PLATFORMS, detect, jitsiRoom, linkMaker, Logo, newLink } from './platforms';
import { TUTOR } from '../config';
import { useSettings } from '../store';
import { Stepper } from './Stepper';

const openUrl = (u: string) => window.open(u, '_blank', 'noopener');

const isUrl = (s: string) => /^https?:\/\/\S+$/i.test(s.trim());

const NONE: LiveDoc = { code: '', tutorUid: '', tutorName: '', route: '', meetingUrl: '', active: false };

export function CodeLesson({ tutor }: { tutor: boolean }) {
  const a = useA();
  const { user } = useAccount();
  const live = useLive();
  const [err, setErr] = useState('');
  const [copied, setCopied] = useState(false);

  const needSignIn = () => {
    sessionStorage.setItem('afterAuth', '/live');
    go('/account');
  };

  const [inbox, setInbox] = useState(false);
  const share = useShareCode(live.hosting ?? NONE);
  if (live.hosting) {
    const c = live.hosting.code;
    return (
      <Panel className="join-card code-card reveal">
        <Stepper names={[a('sPlat'), a('sLink'), a('sWhom'), a('sStart'), a('sLive')]} cur={4} hint={a('hLive')} />
        <span className="join-label">{a('yourCode')}</span>
        {live.hosting.groupId && <p className="form-ok">✓ {a('groupNotified')}</p>}
        <div className="big-code" dir="ltr">
          {c}
        </div>
        <div className="share-row">
          <button className="btn" aria-expanded={inbox} onClick={() => setInbox(!inbox)}>
            <Icon name="mail" /> {a('toInbox')}
          </button>
          <button className="btn ghost" onClick={share.telegram}>
            <Icon name="send" /> Telegram
          </button>
          <button className="btn ghost" onClick={share.whatsapp}>
            <Icon name="send" /> WhatsApp
          </button>
          <button
            className="btn ghost"
            onClick={() => {
              share.copy();
              setCopied(true);
              setTimeout(() => setCopied(false), 1500);
            }}
          >
            <Icon name="copy" /> {copied ? a('copied') : a('copyIt')}
          </button>
        </div>
        {inbox && <SendInbox doc={live.hosting} />}
        <CallLink url={live.hosting.meetingUrl} />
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
        <CodeField />
        </>
      )}
      {!user && <p className="muted small">{a('signInFirst')}</p>}
      {err && <p className="form-err">{err}</p>}
    </Panel>
  );
}

/** The call link while the lesson runs. A new one reaches the students at once: free calls are limited
 *  in time, and the lesson goes on in a new meeting (owner 2026-12-30). */
function CallLink({ url }: { url: string }) {
  const a = useA();
  const { lang } = useSettings();
  const [text, setText] = useState(url);
  const [state, setState] = useState<'' | 'wait' | 'ok'>('');
  const p = linkMaker(url);
  const put = (v: string) => {
    const u = v.trim();
    setText(u);
    if (!isUrl(u) || u === url) return;
    setLiveMeeting(u);
    setState('ok');
  };
  return (
    <div className="fld call-link">
      <span>{a('meetingLink')}</span>
      <div className="paste-row">
        <input
          dir="ltr"
          inputMode="url"
          aria-label={a('meetingLink')}
          value={text}
          onChange={(e) => (isUrl(e.target.value) && state === 'wait' ? put(e.target.value) : setText(e.target.value))}
          onBlur={() => put(text)}
          onKeyDown={(e) => e.key === 'Enter' && put(text)}
          placeholder="https://"
        />
        <PasteBtn onText={put} />
      </div>
      <button
        className="btn small ghost new-link"
        onClick={() => {
          const u = newLink(p);
          if (u) return put(u);
          setText('');
          setState('wait');
        }}
      >
        <Logo p={p} size={24} /> {a('newLink')}: {p.name[lang]}
      </button>
      {state === 'wait' && <small className="muted">{a('wiz2hint')}</small>}
      {state === 'ok' && (
        <p className="form-ok" role="status">
          ✓ {a('linkSent')}
        </p>
      )}
    </div>
  );
}
function PasteBtn({ onText }: { onText: (v: string) => void }) {
  const a = useA();
  if (!('clipboard' in navigator && 'readText' in navigator.clipboard)) return null;
  return (
    <button className="btn small ghost" onClick={async () => { const v = (await navigator.clipboard.readText().catch(() => '')).trim(); if (v) onText(v); }}>
      <Icon name="copy" /> {a('paste')}
    </button>
  );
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
  // back to the choice of the platform; the link stays until another platform is picked
  const toPlat = () => (setLink(url), setPlat(detect(url)?.id ?? plat), setStep(0));
  const toLink = () => (setLink(url), setPlat(detect(url)?.id ?? plat), setStep(1));
  const okLink = isUrl(link);
  // the old link is dropped, the platform's «new meeting» page opens, the tutor pastes the new link
  const maker = linkMaker(url, plat);
  const fresh = () => (setPlat(maker.id), setLink(newLink(maker)), setStep(1));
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
      await startLive(u, gid, { title: groups.find((g) => g.id === gid)?.name, running: groups.find((g) => g.id === gid)?.live });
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
  // a pasted link names its platform itself; an unfinished one keeps the platform that was picked
  const here = okLink ? p : PLATFORMS.find((x) => x.id === plat);
  return (
    <div className="stack wizard">
      <Stepper names={names} cur={cur} hint={hints[cur]} onPick={(i) => (i === 0 ? toPlat() : toLink())} />
      {cur === 0 && (
        <div className="quick-row">
          {PLATFORMS.filter((x) => x.create || x.id === 'jitsi' || x.id === 'telegram').map((x) => (
            <button
              key={x.id}
              className={`quick ${plat === x.id ? 'on' : ''}`}
              onClick={() => {
                setPlat(x.id);
                if (x.id === plat && okLink) return setStep(1); // the same platform: keep the link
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
          <div className="room-ok plain">
            {here ? <Logo p={here} size={32} /> : <Icon name="video" />}
            <b className="room-t">{here ? here.name[lang] : a('otherPlat')}</b>
            <button className="btn small text" onClick={toPlat}>
              {a('changePlat')}
            </button>
          </div>
          <small className="muted">{plat === 'telegram' ? a('wiz2tg') : a('wiz2hint')}</small>
          <div className="paste-row">
            <input dir="ltr" inputMode="url" value={link} onChange={(e) => setLink(e.target.value)} placeholder="https://" />
            <PasteBtn onText={setLink} />
          </div>
          <button className="btn small ghost new-link" onClick={fresh}>
            <Logo p={maker} size={24} /> {a('newLink')}: {maker.name[lang]}
          </button>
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
            <>
            <div className="room-ok">
              {p ? <Logo p={p} size={32} /> : <Icon name="video" />}
              <span className="room-t">
                <small className="muted">{step < 0 ? a('roomSaved') : a('meetingLink')}</small>
                <span dir="ltr" className="room-url">{url.replace(/^https?:\/\//, '')}</span>
              </span>
            </div>
            <div className="btn-row room-edit">
              <button className="btn small ghost" onClick={toPlat}>
                {a('changePlat')}
              </button>
              <button className="btn small ghost" onClick={toLink}>
                {a('changeLink')}
              </button>
              <button className="btn small ghost new-link" onClick={fresh}>
                {a('newLink')}
              </button>
            </div>
            </>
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
