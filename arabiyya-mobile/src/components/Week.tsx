// The calendar on Home (seven days) and one lesson card, used here and on the calendar page.
import { useEffect, useState } from 'react';
import { backend, joinLive, startLive, tutorCard, useAccount, useLive } from '../backend';
import { unlockSound } from '../audio';
import { useRunning } from '../running';
import { DAY, dayKey, googleLink, icsFile, openUrl, startOfDay, stepOf, upcoming, useClasses, type Occ } from '../classes';
import { useA } from '../acc-strings';
import { useI18n } from '../i18n';
import { go } from '../router';
import { Icon } from './ui';
import { Panel } from './shell';

/** Home: seven days from today; a tap on a day lists its lessons; the arrow opens the month. */
export function WeekCalendar({ staff }: { staff: boolean }) {
  const a = useA();
  const { lang } = useI18n();
  const { user } = useAccount();
  // the admin's list has every tutor's lessons: Home shows only own ones
  const list = useClasses()?.filter((c) => !staff || c.tutorUid === user?.uid);
  const [pick, setPick] = useState<number | null>(null);
  if (!list) return null;
  const loc = lang === 'ar' ? 'ar' : lang === 'ru' ? 'ru-RU' : 'en-GB';
  const today = startOfDay(Date.now());
  const days = Array.from({ length: 7 }, (_, i) => {
    const d = new Date(today);
    d.setDate(d.getDate() + i);
    return d.getTime();
  });
  const occ = upcoming(list, today, days[6] + DAY - 1);
  const of = (d: number) => occ.filter((o) => dayKey(o.at) === dayKey(d));
  const day = pick ?? days.find((d) => of(d).length) ?? today;
  const shown = of(day);
  return (
    <div className="cal-home">
      <button className="cal-home-h" onClick={() => go('/calendar')}>
        <Icon name="calendar" />
        <b>{a('calendar')}</b>
        <span className="accent flip">
          <Icon name="arrow" />
        </span>
      </button>
      <Panel className="week">
        <div className="week-days">
          {days.map((d) => {
            const n = of(d).length;
            return (
              <button key={d} className={`cal-day ${n ? 'has' : ''} ${d === today ? 'today' : ''} ${d === day ? 'sel' : ''}`} aria-pressed={d === day} onClick={() => setPick(d)}>
                <small>{new Date(d).toLocaleDateString(loc, { weekday: 'short' })}</small>
                <span>{new Date(d).getDate()}</span>
                {n > 0 && <i className="cal-n">{n}</i>}
              </button>
            );
          })}
        </div>
      </Panel>
      <b className="week-t">{new Date(day).toLocaleDateString(loc, { weekday: 'long', day: 'numeric', month: 'long' })}</b>
      {shown.length ? shown.map((o) => <OccCard key={o.c.id + o.at} o={o} staff={staff} onEdit={() => go(`/calendar?edit=${o.c.id}`)} />) : <p className="muted week-none">{a('calDayEmpty')}</p>}
    </div>
  );
}

/** Course lesson of a plan as text: "Юнит 3 · Урок 2". */
function useLessonLabel(route: string) {
  const a = useA();
  const m = /^\/lesson\/(\w+?)u(\d+)\/(\d+)/.exec(route);
  if (!m) return '';
  return `${a('calUnit')} ${Number(m[2])} · ${a('calLessonN')} ${m[3]}`;
}

export function OccCard({ o, staff, onEdit, showDate }: { o: Occ; staff: boolean; onEdit: () => void; showDate?: boolean }) {
  const a = useA();
  const { lang } = useI18n();
  const { user } = useAccount();
  const [menu, setMenu] = useState<'' | 'add' | 'edit'>('');
  const [busy, setBusy] = useState(false);
  const [room, setRoom] = useState('');
  const loc = lang === 'ar' ? 'ar' : lang === 'ru' ? 'ru-RU' : 'en-GB';
  const { c, at } = o;
  const lesson = useLessonLabel(c.route);
  useEffect(() => {
    if (staff && user) tutorCard(user.uid).then((x) => setRoom(x?.room ?? ''));
  }, [staff, user?.uid]); // eslint-disable-line react-hooks/exhaustive-deps
  const time = (t: number) => new Date(t).toLocaleTimeString(loc, { hour: '2-digit', minute: '2-digit' });
  const own = staff && c.tutorUid === user?.uid; // the admin also sees other tutors' lessons, without buttons
  const title = !staff ? c.tutorName : own ? c.title : `${c.title} (${c.tutorName})`;
  const now = Date.now();
  const soon = at - now < 15 * 60000 && at + c.minutes * 60000 > now;
  // running = the lesson itself is on (not only its mark), shown on the date it was started for
  const run = useRunning().find((r) => r.code === c.live);
  const on = !!run && (!stepOf(c) || !c.liveAt || c.liveAt === at);
  const leading = useLive().hosting?.code === c.live && !!c.live;
  const start = async () => {
    // the call opens in the same tap (browsers block windows opened later)
    if (room) openUrl(room);
    setBusy(true);
    try {
      await startLive(room, c.groupId, { route: c.route, classId: c.id, at, title: c.groupId ? c.title.replace(/^[^:]*: /, '') : c.title, running: on ? c.live : '' });
      if (!c.route && !on) go('/live');
    } finally {
      setBusy(false);
    }
  };
  const join = async () => {
    unlockSound();
    setBusy(true);
    const ok = await joinLive(c.live).catch(() => false);
    setBusy(false);
    if (ok && !c.route) go('/live');
  };
  return (
    <Panel className={`occ ${soon ? 'soon' : ''} ${on ? 'on' : ''}`}>
      <div className="occ-line">
        {showDate && <span className="occ-date">{new Date(at).toLocaleDateString(loc, { weekday: 'short', day: 'numeric', month: 'short' })}</span>}
        <b className="occ-time" dir="ltr">
          {time(at)}–{time(at + c.minutes * 60000)}
        </b>
        <b>{title}</b>
        {lesson && <span className="muted">{lesson}</span>}
        {c.weekly && (
          <span className="muted">
            {repeatLabel(a, stepOf(c)).toLowerCase()}
            {c.until ? ` ${a('calTo').toLowerCase()} ${new Date(c.until).toLocaleDateString(loc, { day: 'numeric', month: 'short' })}` : ''}
          </span>
        )}
        {on && <span className="occ-live">● {a('calLiveNow')}</span>}
      </div>
      {c.note && <small className="occ-note">{c.note}</small>}
      <div className="occ-btns">
        {own ? (
          <button className="btn glow" disabled={busy || (on && leading)} onClick={start}>
            <Icon name="video" /> {a(on ? (leading ? 'leading' : 'backToLesson') : 'calStart')}
          </button>
        ) : !staff && on ? (
          <button className="btn glow" disabled={busy} onClick={join}>
            <Icon name="video" /> {a('calJoin')}
          </button>
        ) : null}
        <button className="icon-btn" aria-expanded={menu === 'add'} aria-label={a('calAdd')} title={a('calAdd')} onClick={() => setMenu(menu === 'add' ? '' : 'add')}>
          <Icon name="calendar" />
        </button>
        {own && (
          <button className="icon-btn" aria-expanded={menu === 'edit'} aria-label={a('change')} title={a('change')} onClick={() => (c.weekly ? setMenu(menu === 'edit' ? '' : 'edit') : onEdit())}>
            <Icon name="pen" />
          </button>
        )}
      </div>
      {menu === 'add' && (
        <div className="occ-menu">
          <span className="muted small">{a('calAdd')}:</span>
          <button className="btn small ghost" onClick={() => (openUrl(googleLink(c, title)), setMenu(''))}>
            Google
          </button>
          <button className="btn small ghost" onClick={() => (icsFile(c, title), setMenu(''))}>
            {a('calApple')}
          </button>
        </div>
      )}
      {menu === 'edit' && (
        <div className="occ-menu">
          <button className="btn small ghost" onClick={onEdit}>
            {a('change')}
          </button>
          <button className="btn small ghost" onClick={async () => (await backend()).saveClass({ ...c, skip: [...c.skip, at] })}>
            {a('calSkip')}
          </button>
        </div>
      )}
    </Panel>
  );
}

export function repeatLabel(a: ReturnType<typeof useA>, n: number) {
  if (!n) return a('calOnce');
  if (n === 1) return a('calDaily');
  if (n === 2) return a('calEvery2');
  if (n === 7) return a('calWeekly');
  if (n === 14) return a('calEvery2w');
  return a(n >= 5 ? 'calEveryN5' : 'calEveryN').replace('{n}', String(n));
}
