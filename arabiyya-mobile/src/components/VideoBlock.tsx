// The «Видео» block of a lesson (owner 2026-12-23): the player, how much was watched (90% ticks the
// homework), questions with the student's written answers (seen by the tutor in a live lesson).
// In a live lesson the tutor's play / pause / seek happen on the students' screens too.
import { useEffect, useRef, useState } from 'react';
import { useAccount, useLive, type LessonVideo } from '../backend';
import { useA } from '../acc-strings';
import { useSynced, useSyncedEvent } from '../livesync';
import { setText, useProgress } from '../store';
import { parseLink, playUrl, setWatched, useWatched, WATCHED_OK } from '../video';
import { Icon } from './ui';

type Cmd = { a: 'play' | 'pause'; t: number };

export function VideoPlayer({ v, tutorSync = true, auto = false }: { v: LessonVideo; tutorSync?: boolean; auto?: boolean }) {
  const live = useLive();
  const hosting = !!live.hosting;
  const p = parseLink(v.url);
  const [src, setSrc] = useState(p.provider === 'file' ? '' : v.url);
  const vid = useRef<HTMLVideoElement>(null);
  const frame = useRef<HTMLIFrameElement>(null);
  const yt = useRef({ t: 0, d: 0, state: -1 });
  const remote = useRef(false); // the last change came from the tutor: don't send it back
  useEffect(() => {
    if (p.provider === 'file') playUrl(v.url).then(setSrc);
  }, [v.url]); // eslint-disable-line react-hooks/exhaustive-deps

  const ytCmd = (func: string, args: unknown[] = []) => frame.current?.contentWindow?.postMessage(JSON.stringify({ event: 'command', func, args }), '*');
  // what the tutor did, done here too
  const apply = (c: Cmd) => {
    remote.current = true;
    setTimeout(() => (remote.current = false), 600);
    if (vid.current) {
      if (Math.abs(vid.current.currentTime - c.t) > 1.2) vid.current.currentTime = c.t;
      if (c.a === 'play') vid.current.play().catch(() => {});
      else vid.current.pause();
    } else if (p.provider === 'youtube') {
      if (Math.abs(yt.current.t - c.t) > 1.2) ytCmd('seekTo', [c.t, true]);
      ytCmd(c.a === 'play' ? 'playVideo' : 'pauseVideo');
    }
  };
  const send = useSyncedEvent<Cmd>(`video:${v.id}`, (c) => {
    if (!hosting) apply(c);
  });
  const tell = (c: Cmd) => {
    if (hosting && tutorSync && !remote.current) send(c);
  };

  // YouTube: listen to the player (time, duration, play/pause) through postMessage
  useEffect(() => {
    if (p.provider !== 'youtube') return;
    const on = (e: MessageEvent) => {
      if (!/youtube(-nocookie)?\.com$/.test(new URL(e.origin).hostname) || e.source !== frame.current?.contentWindow) return;
      let d: { event?: string; info?: { currentTime?: number; duration?: number; playerState?: number } | number };
      try {
        d = typeof e.data === 'string' ? JSON.parse(e.data) : e.data;
      } catch {
        return;
      }
      const info = typeof d.info === 'object' && d.info ? d.info : {};
      if (typeof info.currentTime === 'number') yt.current.t = info.currentTime;
      if (typeof info.duration === 'number' && info.duration > 0) yt.current.d = info.duration;
      const st = typeof d.info === 'number' && d.event === 'onStateChange' ? d.info : info.playerState;
      if (yt.current.d) setWatched(v.id, (yt.current.t / yt.current.d) * 100 + (st === 0 ? 100 : 0));
      if (typeof st === 'number' && st !== yt.current.state) {
        yt.current.state = st;
        if (st === 1) tell({ a: 'play', t: yt.current.t });
        if (st === 2) tell({ a: 'pause', t: yt.current.t });
      }
    };
    addEventListener('message', on);
    return () => removeEventListener('message', on);
  }); // eslint-disable-line react-hooks/exhaustive-deps
  const ytHello = () => {
    const w = frame.current?.contentWindow;
    if (!w) return;
    const hi = () => w.postMessage(JSON.stringify({ event: 'listening', id: v.id, channel: 'widget' }), '*');
    hi();
    setTimeout(hi, 800);
  };

  if (p.provider === 'file')
    return (
      <div className="vb-player">
        {src ? (
          <video
            ref={vid}
            src={src}
            controls
            playsInline
            autoPlay={auto}
            preload="metadata"
            poster={v.thumb || undefined}
            onTimeUpdate={(e) => {
              const el = e.currentTarget;
              if (el.duration) setWatched(v.id, (el.currentTime / el.duration) * 100);
            }}
            onEnded={() => setWatched(v.id, 100)}
            onPlay={(e) => tell({ a: 'play', t: e.currentTarget.currentTime })}
            onPause={(e) => !e.currentTarget.ended && tell({ a: 'pause', t: e.currentTarget.currentTime })}
            onSeeked={(e) => tell({ a: e.currentTarget.paused ? 'pause' : 'play', t: e.currentTarget.currentTime })}
          />
        ) : (
          <div className="vb-wait loading" />
        )}
      </div>
    );
  if (p.embed)
    return (
      <div className="vb-player">
        <iframe
          ref={frame}
          src={auto ? p.embed + (p.embed.includes('?') ? '&' : '?') + 'autoplay=1' : p.embed}
          title={v.title}
          allow="autoplay; encrypted-media; fullscreen; picture-in-picture"
          allowFullScreen
          onLoad={p.provider === 'youtube' ? ytHello : undefined}
        />
      </div>
    );
  return (
    <a className="vb-ext" href={src} target="_blank" rel="noopener" onClick={() => setWatched(v.id, 100)}>
      {v.thumb ? <img src={v.thumb} alt="" /> : <Icon name="video" />}
      <span>▶ {v.title}</span>
    </a>
  );
}

/** Can the app see how much was watched? (YouTube and files; other players: «Я посмотрел»). */
export const tracked = (url: string) => ['youtube', 'file'].includes(parseLink(url).provider);

export function VideoStep({ v, unit, lesson }: { v: LessonVideo; unit: string; lesson: number }) {
  const a = useA();
  const { user } = useAccount();
  const live = useLive();
  const w = useWatched()[v.id] ?? 0;
  const staff = !!user && user.role !== 'student';
  const inLive = !!(live.hosting || live.following);
  // a big preview with ▶ first (owner 2026-12-24); in a live lesson the player is there at once,
  // so that the tutor's play / pause reach it
  const [play, setPlay] = useState(false);
  return (
    <div className="stack vb">
      {play || inLive ? (
        <VideoPlayer v={v} auto={play && !inLive} />
      ) : (
        <button className="vb-cover" onClick={() => setPlay(true)} aria-label={`${a('vPlay')}: ${v.title}`}>
          {v.thumb ? <img src={v.thumb} alt="" /> : <span className="vb-cover-ph" />}
          <span className="vb-play">
            <Icon name="play" />
          </span>
          <span className="vb-cap">{v.title}</span>
        </button>
      )}
      {!staff && (
        <div className={`vb-watch ${w >= WATCHED_OK ? 'ok' : ''}`}>
          <span className="vb-bar">
            <i style={{ width: `${w}%` }} />
          </span>
          <span>{w >= WATCHED_OK ? `✓ ${a('vWatched')}` : `${a('vWatchedPct')} ${w}%`}</span>
          {!tracked(v.url) && w < WATCHED_OK && (
            <button className="btn small ghost" onClick={() => setWatched(v.id, 100)}>
              {a('vISaw')}
            </button>
          )}
        </div>
      )}
      {inLive && !live.hosting && <p className="hint">{a('vSyncHint')}</p>}
      {v.questions.length > 0 && (
        <section className="vb-q">
          <h3>{a('vQuestions')}</h3>
          {!staff && <p className="hint">{inLive ? a('vLiveSeen') : a('vWriteHint')}</p>}
          {v.questions.map((q, i) => (
            <Answer key={i} q={q} i={i} k={`${unit}/${lesson}#v:${v.id}:${i}`} staff={staff} />
          ))}
        </section>
      )}
    </div>
  );
}

/** One question with the student's answer: kept in the student's progress; in a live lesson what
 *  the student types shows on the tutor's screen (no «send» here: only homework goes to the tutor). */
function Answer({ q, i, k, staff }: { q: string; i: number; k: string; staff: boolean }) {
  const a = useA();
  const prog = useProgress();
  const live = useLive();
  const saved = prog.texts?.[k] ?? '';
  const [shared, setShared] = useSynced<string>(`vq:${k}`, staff ? '' : saved);
  // on joining a live lesson, what was already written shows on the tutor's screen too
  const following = !!live.following;
  useEffect(() => {
    if (!staff && following && saved) setShared(saved);
  }, [following]); // eslint-disable-line react-hooks/exhaustive-deps
  // the tutor in a live lesson sees what the student writes; otherwise everyone (tutors too, to try) gets a field
  if (staff && live.hosting)
    return (
      <div className="vb-qa">
        <span>
          {i + 1}. {q}
        </span>
        <div className={`vb-their ${shared ? '' : 'muted'}`} dir="auto">
          {shared || `${a('vStudentAns')}…`}
        </div>
      </div>
    );
  return (
    <label className="vb-qa">
      <span>
        {i + 1}. {q}
      </span>
      <textarea
        rows={2}
        dir="auto"
        value={saved}
        onChange={(e) => {
          setText(k, e.target.value);
          if (live.following && !staff) setShared(e.target.value);
        }}
      />
    </label>
  );
}
