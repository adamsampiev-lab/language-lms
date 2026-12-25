// A strip under the top bar while a live lesson runs, on every page.
import { useEffect, useState } from 'react';
import { backend, clearEnded, endLive, joinLive, leaveLive, useAccount, useLive, type Group } from '../backend';
import { openUrl } from '../classes';
import { useA } from '../acc-strings';
import { setLiveSound, useLiveSound } from '../livesync';
import { go } from '../router';
import { Icon } from './ui';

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
