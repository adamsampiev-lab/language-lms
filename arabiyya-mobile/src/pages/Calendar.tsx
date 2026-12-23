// Calendar (owner 2026-12-23): a tutor plans lessons (student or group, date, time, weekly, course
// lesson) and starts them from here at any time; a student sees own lessons and joins with one tap
// when the tutor has started. Every lesson can be added to the phone's calendar (Google / .ics).
import { useEffect, useMemo, useState } from 'react';
import { createPortal } from 'react-dom';
import { backend, joinLive, startLive, tutorCard, useAccount, type ClassPlan, type Group, type Profile } from '../backend';
import { useA } from '../acc-strings';
import { useI18n } from '../i18n';
import { go } from '../router';
import { loadIndex, useLoad } from '../content';
import { Icon } from '../components/ui';
import { Crumbs, Panel, Shell } from '../components/shell';

const DAY = 86400000;
/** Repeat step in days (0 = one lesson). */
export const stepOf = (c: ClassPlan) => (c.weekly ? c.every || 7 : 0);
const REPEATS = [0, 1, 2, 3, 4, 5, 6, 7, 14];
const rrule = (c: ClassPlan) => {
  const n = stepOf(c);
  const base = n % 7 === 0 ? `FREQ=WEEKLY${n > 7 ? `;INTERVAL=${n / 7}` : ''}` : `FREQ=DAILY${n > 1 ? `;INTERVAL=${n}` : ''}`;
  return `RRULE:${base}${c.until ? `;UNTIL=${z(c.until + DAY - 1000)}` : ''}`;
};
const openUrl = (u: string) => window.open(u, '_blank', 'noopener');
const appLink = () => `${location.origin}${location.pathname}#/calendar`;

/** Times of a plan between from and to (local wall time kept for weekly lessons). */
export function times(c: ClassPlan, from: number, to: number): number[] {
  const out: number[] = [];
  const d = new Date(c.start);
  for (let k = 0; k < 800; k++) {
    const t = d.getTime();
    if (t > to || (c.until && t > c.until + DAY)) break;
    if (t + c.minutes * 60000 >= from && !c.skip.includes(t)) out.push(t);
    if (!stepOf(c)) break;
    d.setDate(d.getDate() + stepOf(c));
  }
  return out;
}
export interface Occ {
  c: ClassPlan;
  at: number;
}
export function upcoming(list: ClassPlan[], from: number, to: number): Occ[] {
  return list.flatMap((c) => times(c, from, to).map((at) => ({ c, at }))).sort((x, y) => x.at - y.at);
}

/** Live list of my plans (tutor: own; student: where I'm a member). */
export function useClasses() {
  const { user } = useAccount();
  const [list, setList] = useState<ClassPlan[] | null>(null);
  useEffect(() => {
    if (!user) return setList([]);
    let off: (() => void) | undefined;
    let stop = false;
    backend().then((b) => {
      if (!stop) off = b.watchClasses(setList);
    });
    return () => ((stop = true), off?.());
  }, [user?.uid]); // eslint-disable-line react-hooks/exhaustive-deps
  return list;
}

// ---- add to the phone's calendar ----
const z = (t: number) => new Date(t).toISOString().replace(/[-:]/g, '').replace(/\.\d{3}/, '');
const esc = (s: string) => s.replace(/[\\;,]/g, (m) => '\\' + m).replace(/\n/g, '\\n');
function icsFile(c: ClassPlan, title: string) {
  const lines = [
    'BEGIN:VCALENDAR',
    'VERSION:2.0',
    'PRODID:-//Yusr//Calendar//RU',
    'BEGIN:VEVENT',
    `UID:${c.id}@yusr`,
    `DTSTAMP:${z(Date.now())}`,
    `DTSTART:${z(c.start)}`,
    `DURATION:PT${c.minutes}M`,
    ...(c.weekly ? [rrule(c)] : []),
    ...(c.skip.length ? [`EXDATE:${c.skip.map(z).join(',')}`] : []),
    `SUMMARY:${esc(title)}`,
    `DESCRIPTION:${esc((c.note ? c.note + '\n' : '') + appLink())}`,
    `URL:${appLink()}`,
    'BEGIN:VALARM',
    'TRIGGER:-PT15M',
    'ACTION:DISPLAY',
    `DESCRIPTION:${esc(title)}`,
    'END:VALARM',
    'END:VEVENT',
    'END:VCALENDAR',
  ];
  const a = document.createElement('a');
  a.href = 'data:text/calendar;charset=utf-8,' + encodeURIComponent(lines.join('\r\n'));
  a.download = 'yusr-lesson.ics';
  document.body.appendChild(a);
  a.click();
  a.remove();
}
function googleLink(c: ClassPlan, title: string) {
  const q = new URLSearchParams({
    action: 'TEMPLATE',
    text: title,
    dates: `${z(c.start)}/${z(c.start + c.minutes * 60000)}`,
    details: (c.note ? c.note + '\n' : '') + appLink(),
  });
  if (c.weekly) q.set('recur', rrule(c));
  return `https://calendar.google.com/calendar/render?${q}`;
}

const dayKey = (t: number) => {
  const d = new Date(t);
  return `${d.getFullYear()}-${d.getMonth()}-${d.getDate()}`;
};
const startOfDay = (t: number) => {
  const d = new Date(t);
  d.setHours(0, 0, 0, 0);
  return d.getTime();
};

export function Calendar() {
  const a = useA();
  const { t, lang } = useI18n();
  const { user } = useAccount();
  const staff = !!user && user.role !== 'student';
  const list = useClasses();
  const [month, setMonth] = useState(() => {
    const d = new Date();
    return new Date(d.getFullYear(), d.getMonth(), 1).getTime();
  });
  const [day, setDay] = useState(() => startOfDay(Date.now()));
  const [editing, setEditing] = useState<ClassPlan | 'new' | null>(null);
  const [sheet, setSheet] = useState(false); // the day's lessons, opened by a tap on a day (owner 2026-12-23)
  const edit = (c: ClassPlan | 'new') => (setSheet(false), setEditing(c), scrollTo({ top: 0, behavior: 'smooth' }));
  const loc = lang === 'ar' ? 'ar' : lang === 'ru' ? 'ru-RU' : 'en-GB';

  if (!user)
    return (
      <Shell>
        <Crumbs items={[[t('home'), '/'], [a('calendar')]]} />
        <h1 className="display page-title">{a('calendar')}</h1>
        <Panel>
          <p>{a('signInFirst')}</p>
          <button className="btn" onClick={() => (sessionStorage.setItem('afterAuth', '/calendar'), go('/account'))}>
            {a('signIn')}
          </button>
        </Panel>
      </Shell>
    );

  const m0 = new Date(month);
  const gridStart = (() => {
    const d = new Date(month);
    const wd = (d.getDay() + 6) % 7; // Monday first
    d.setDate(d.getDate() - wd);
    return d.getTime();
  })();
  const cells = Array.from({ length: 42 }, (_, i) => {
    const d = new Date(gridStart);
    d.setDate(d.getDate() + i);
    return d.getTime();
  });
  const occ = list ? upcoming(list, gridStart, cells[41] + DAY) : [];
  const byDay = new Map<string, Occ[]>();
  occ.forEach((o) => byDay.set(dayKey(o.at), [...(byDay.get(dayKey(o.at)) ?? []), o]));
  const dayList = byDay.get(dayKey(day)) ?? [];
  // the next time of each lesson series (a weekly series shows once)
  const next = list ? upcoming(list, Date.now() - 60 * 60000, Date.now() + 60 * DAY).filter((o, i, all) => all.findIndex((x) => x.c.id === o.c.id) === i).slice(0, 8) : [];
  const wdNames = Array.from({ length: 7 }, (_, i) => new Date(2024, 0, 1 + i).toLocaleDateString(loc, { weekday: 'short' }));

  return (
    <Shell>
      <Crumbs items={[[t('home'), '/'], [a('calendar')]]} />
      <h1 className="display page-title">{a('calendar')}</h1>
      {staff && !editing && (
        <button className="btn block cal-new" onClick={() => edit('new')}>
          <Icon name="plus" /> {a('calNew')}
        </button>
      )}
      {editing && <Editor plan={editing === 'new' ? null : editing} day={day} onClose={() => setEditing(null)} />}
      <Panel className="cal-month">
        <div className="cal-head">
          <button className="icon-btn flip" onClick={() => setMonth(new Date(m0.getFullYear(), m0.getMonth() - 1, 1).getTime())} aria-label="‹">
            <Icon name="back" />
          </button>
          <b>{m0.toLocaleDateString(loc, { month: 'long', year: 'numeric' })}</b>
          <button className="icon-btn" onClick={() => setMonth(new Date(m0.getFullYear(), m0.getMonth() + 1, 1).getTime())} aria-label="›">
            <Icon name="arrow" />
          </button>
        </div>
        <div className="cal-grid">
          {wdNames.map((w) => (
            <span key={w} className="cal-wd">
              {w}
            </span>
          ))}
          {cells.map((c) => {
            const n = byDay.get(dayKey(c))?.length ?? 0;
            const out = new Date(c).getMonth() !== m0.getMonth();
            return (
              <button
                key={c}
                className={`cal-day ${out ? 'out' : ''} ${n ? 'has' : ''} ${dayKey(c) === dayKey(Date.now()) ? 'today' : ''} ${dayKey(c) === dayKey(day) ? 'sel' : ''}`}
                onClick={() => (setDay(startOfDay(c)), setSheet(true))}
              >
                <span>{new Date(c).getDate()}</span>
                {n > 1 && <i className="cal-n">{n}</i>}
              </button>
            );
          })}
        </div>
        <p className="muted small">{a('calTz')}</p>
      </Panel>
      {sheet &&
        createPortal(
          <div className="fm-sheet-bg" onClick={() => setSheet(false)}>
            <div className="fm-sheet cal-sheet" onClick={(e) => e.stopPropagation()} role="dialog">
              <div className="fm-sheet-top">
                <b className="cal-sheet-t">{new Date(day).toLocaleDateString(loc, { weekday: 'long', day: 'numeric', month: 'long' })}</b>
                <button className="icon-btn" onClick={() => setSheet(false)} aria-label="×">
                  <Icon name="close" />
                </button>
              </div>
              {dayList.length ? (
                <div className="stack">
                  {dayList.map((o) => (
                    <OccCard key={o.c.id + o.at} o={o} staff={staff} onEdit={() => edit(o.c)} />
                  ))}
                </div>
              ) : (
                <p className="muted">{a('calDayEmpty')}</p>
              )}
              {staff && (
                <button className="btn ghost block" style={{ marginTop: 12 }} onClick={() => edit('new')}>
                  <Icon name="plus" /> {a('calNew')}
                </button>
              )}
            </div>
          </div>,
          document.body,
        )}
      <h2 className="section-title">{a('calUpcoming')}</h2>
      {next.length ? (
        <div className="stack">
          {next.map((o) => (
            <OccCard key={o.c.id + o.at} o={o} staff={staff} onEdit={() => edit(o.c)} showDate />
          ))}
        </div>
      ) : (
        <p className="muted">{a('calNone')}</p>
      )}
    </Shell>
  );
}

/** Course lesson of a plan as text: "Юнит 3 · Урок 2". */
function useLessonLabel(route: string) {
  const a = useA();
  const m = /^\/lesson\/(\w+?)u(\d+)\/(\d+)/.exec(route);
  if (!m) return '';
  return `${a('calUnit')} ${Number(m[2])} · ${a('calLessonN')} ${m[3]}`;
}

export function OccCard({ o, staff, onEdit, showDate }: { o: Occ; staff: boolean; onEdit?: () => void; showDate?: boolean }) {
  const a = useA();
  const { lang } = useI18n();
  const { user } = useAccount();
  const [menu, setMenu] = useState(false);
  const [busy, setBusy] = useState(false);
  const [room, setRoom] = useState('');
  const loc = lang === 'ar' ? 'ar' : lang === 'ru' ? 'ru-RU' : 'en-GB';
  const { c, at } = o;
  const lesson = useLessonLabel(c.route);
  useEffect(() => {
    if (staff && user) tutorCard(user.uid).then((x) => setRoom(x?.room ?? ''));
  }, [staff, user?.uid]); // eslint-disable-line react-hooks/exhaustive-deps
  const time = (t: number) => new Date(t).toLocaleTimeString(loc, { hour: '2-digit', minute: '2-digit' });
  const title = staff ? c.title : c.tutorName;
  const now = Date.now();
  const soon = at - now < 15 * 60000 && at + c.minutes * 60000 > now;
  const start = async () => {
    // the call opens in the same tap (browsers block windows opened later)
    if (room) openUrl(room);
    setBusy(true);
    try {
      await startLive(room, c.groupId, { route: c.route, classId: c.id });
      if (!c.route) go('/live');
    } finally {
      setBusy(false);
    }
  };
  const join = async () => {
    setBusy(true);
    const ok = await joinLive(c.live).catch(() => false);
    setBusy(false);
    if (ok && !c.route) go('/live');
  };
  return (
    <Panel className={`occ ${soon ? 'soon' : ''} ${c.live ? 'on' : ''}`}>
      <div className="occ-top">
        <span className="occ-time">
          {showDate && <small>{new Date(at).toLocaleDateString(loc, { weekday: 'short', day: 'numeric', month: 'short' })}</small>}
          <b dir="ltr">
            {time(at)}–{time(at + c.minutes * 60000)}
          </b>
        </span>
        <span className="occ-t">
          <b>{title}</b>
          {lesson && <small className="muted">{lesson}</small>}
          {c.weekly && (
            <small className="muted">
              ↻ {repeatLabel(a, stepOf(c))}
              {c.until ? ` · ${a('calTo').toLowerCase()} ${new Date(c.until).toLocaleDateString(loc, { day: 'numeric', month: 'short' })}` : ''}
            </small>
          )}
          {c.note && <small className="occ-note">{c.note}</small>}
        </span>
        {c.live && <span className="occ-live">● {a('calLiveNow')}</span>}
      </div>
      <div className="occ-btns">
        {staff ? (
          <button className="btn glow" disabled={busy} onClick={start}>
            <Icon name="video" /> {a('calStart')}
          </button>
        ) : c.live ? (
          <button className="btn glow" disabled={busy} onClick={join}>
            <Icon name="video" /> {a('calJoin')}
          </button>
        ) : null}
        <button className="btn ghost" onClick={() => setMenu(!menu)}>
          <Icon name="calendar" /> {a('calAdd')}
        </button>
      </div>
      {menu && (
        <div className="occ-menu">
          <button className="btn small ghost" onClick={() => (openUrl(googleLink(c, title)), setMenu(false))}>
            Google
          </button>
          <button className="btn small ghost" onClick={() => (icsFile(c, title), setMenu(false))}>
            {a('calApple')}
          </button>
        </div>
      )}
      {staff && (
        <div className="occ-edit">
          {onEdit && (
            <button className="btn text small" onClick={onEdit}>
              {a('change')}
            </button>
          )}
          {c.weekly && (
            <button className="btn text small" onClick={async () => (await backend()).saveClass({ ...c, skip: [...c.skip, at] })}>
              {a('calSkip')}
            </button>
          )}
        </div>
      )}
    </Panel>
  );
}

const pad = (n: number) => String(n).padStart(2, '0');
const toDateInput = (t: number) => {
  const d = new Date(t);
  return `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`;
};
const toTimeInput = (t: number) => {
  const d = new Date(t);
  return `${pad(d.getHours())}:${pad(d.getMinutes())}`;
};

function Editor({ plan, day, onClose }: { plan: ClassPlan | null; day: number; onClose: () => void }) {
  const a = useA();
  const { lang } = useI18n();
  const { user } = useAccount();
  const index = useLoad(loadIndex, []);
  const [students, setStudents] = useState<Profile[]>([]);
  const [groups, setGroups] = useState<Group[]>([]);
  const [who, setWho] = useState(plan ? (plan.groupId ? 'g:' + plan.groupId : 's:' + (plan.members[0] ?? '')) : '');
  const [date, setDate] = useState(toDateInput(plan?.start ?? day + 18 * 3600000));
  const [time, setTime] = useState(plan ? toTimeInput(plan.start) : '18:00');
  const [minutes, setMinutes] = useState(plan?.minutes ?? 60);
  const [every, setEvery] = useState(plan ? stepOf(plan) : 0);
  const weekly = every > 0;
  const [until, setUntil] = useState(plan?.until ? toDateInput(plan.until) : '');
  const m = /^\/lesson\/(\w+)\/(\d+)/.exec(plan?.route ?? '');
  const [unit, setUnit] = useState(m?.[1] ?? '');
  const [lesson, setLesson] = useState(Number(m?.[2] ?? 1));
  const [note, setNote] = useState(plan?.note ?? '');
  const [err, setErr] = useState('');
  const [busy, setBusy] = useState(false);
  useEffect(() => {
    backend().then(async (b) => {
      setStudents((await b.listUsers().catch(() => [])).filter((u) => u.role === 'student'));
      setGroups(await b.listGroups().catch(() => []));
    });
  }, []);
  const units = useMemo(() => (index?.units ?? []).filter((u) => u.ready), [index]);
  const u = units.find((x) => x.id === unit);
  const save = async () => {
    setErr('');
    if (!user || !who) return setErr(a('calNeedWho'));
    const [kind, id] = [who.slice(0, 1), who.slice(2)];
    const g = kind === 'g' ? groups.find((x) => x.id === id) : undefined;
    const s = kind === 's' ? students.find((x) => x.uid === id) : undefined;
    const members = g ? students.filter((x) => x.groups.includes(g.id)).map((x) => x.uid) : s ? [s.uid] : [];
    const start = new Date(`${date}T${time}`).getTime();
    if (!start) return setErr(a('errUnknown'));
    setBusy(true);
    try {
      await (await backend()).saveClass({
        ...(plan ? { id: plan.id } : {}),
        tutorUid: user.uid,
        tutorName: user.name,
        title: g ? `${a('group')}: ${g.name}` : s?.name ?? plan?.title ?? '',
        members,
        groupId: g?.id ?? '',
        start,
        minutes,
        weekly,
        every,
        until: weekly && until ? new Date(`${until}T00:00`).getTime() : 0,
        skip: plan && plan.start === start ? plan.skip : [],
        route: unit ? `/lesson/${unit}/${lesson}` : '',
        note: note.trim().slice(0, 1000),
        live: plan?.live ?? '',
      });
      onClose();
    } catch {
      setErr(a('errUnknown'));
    } finally {
      setBusy(false);
    }
  };
  return (
    <Panel className="cal-edit reveal">
      <h3 className="display">{plan ? a('calEdit') : a('calNew')}</h3>
      <label className="fld">
        <span>{a('calWho')}</span>
        <select value={who} onChange={(e) => setWho(e.target.value)}>
          <option value="">{a('calPickWho')}</option>
          {groups.length > 0 && (
            <optgroup label={a('groups')}>
              {groups.map((g) => (
                <option key={g.id} value={'g:' + g.id}>
                  {a('group')}: {g.name}
                </option>
              ))}
            </optgroup>
          )}
          <optgroup label={a('calStudent')}>
            {students.map((s) => (
              <option key={s.uid} value={'s:' + s.uid}>
                {s.name}
              </option>
            ))}
          </optgroup>
        </select>
      </label>
      <div className="cal-row">
        {!weekly && (
          <label className="fld">
            <span>{a('calDate')}</span>
            <input type="date" value={date} onChange={(e) => setDate(e.target.value)} />
          </label>
        )}
        <label className="fld">
          <span>{a('calTime')}</span>
          <input type="time" value={time} onChange={(e) => setTime(e.target.value)} />
        </label>
      </div>
      <label className="fld">
        <span>{a('calLen')}</span>
        <div className="pills">
          {[30, 45, 60, 90].map((n) => (
            <button key={n} type="button" className={minutes === n ? 'on' : ''} onClick={() => setMinutes(n)}>
              {n} {a('calMin')}
            </button>
          ))}
        </div>
      </label>
      <label className="fld">
        <span>{a('calRepeat')}</span>
        <select value={every} onChange={(e) => setEvery(Number(e.target.value))}>
          {REPEATS.map((n) => (
            <option key={n} value={n}>
              {repeatLabel(a, n)}
            </option>
          ))}
        </select>
      </label>
      {weekly && (
        <div className="cal-row">
          <label className="fld">
            <span>{a('calFrom')}</span>
            <input type="date" value={date} onChange={(e) => setDate(e.target.value)} />
          </label>
          <label className="fld">
            <span>{a('calTo')}</span>
            <input type="date" value={until} min={date} onChange={(e) => setUntil(e.target.value)} />
          </label>
        </div>
      )}
      <div className="cal-row">
        <label className="fld">
          <span>{a('calLesson')}</span>
          <select value={unit} onChange={(e) => (setUnit(e.target.value), setLesson(1))}>
            <option value="">{a('calNoLesson')}</option>
            {units.map((x) => (
              <option key={x.id} value={x.id}>
                {a('calUnit')} {x.n} · {x.title[lang === 'ar' ? 'ar' : lang] || x.title.en}
              </option>
            ))}
          </select>
        </label>
        {u && (
          <label className="fld">
            <span>{a('calLessonN')}</span>
            <select value={lesson} onChange={(e) => setLesson(Number(e.target.value))}>
              {u.lessons.map((l) => (
                <option key={l.n} value={l.n}>
                  {l.n}
                </option>
              ))}
            </select>
          </label>
        )}
      </div>
      <label className="fld">
        <span>{a('calNote')}</span>
        <textarea rows={2} value={note} onChange={(e) => setNote(e.target.value)} maxLength={1000} />
      </label>
      {err && <p className="form-err">{err}</p>}
      <div className="step-btns">
        <button className="btn ghost" onClick={onClose}>
          {a('cancel')}
        </button>
        <button className="btn" disabled={busy} onClick={save}>
          {a('calSave')}
        </button>
      </div>
      {plan && (
        <button
          className="btn text small danger"
          onClick={async () => {
            await (await backend()).deleteClass(plan.id);
            onClose();
          }}
        >
          {plan.weekly ? a('calDelete') : a('calDeleteOne')}
        </button>
      )}
    </Panel>
  );
}

// next planned lesson (or the one going on), with Start / Join; the whole calendar is one tap away
export function CalendarCard({ staff, always }: { staff: boolean; always?: boolean }) {
  const a = useA();
  const list = useClasses();
  const now = Date.now();
  const live = (list ?? []).find((c) => c.live);
  const next = live
    ? { c: live, at: upcoming([live], now - 3 * 3600000, now + 7 * 86400000)[0]?.at ?? live.start }
    : list && upcoming(list, now - 30 * 60000, now + 60 * 86400000)[0];
  if (!list || (!next && !staff && !always)) return null;
  return (
    <div className="cal-home">
      <button className="cal-home-h" onClick={() => go('/calendar')}>
        <Icon name="calendar" />
        <b>{next ? a('calNext') : a('calendar')}</b>
        <span className="muted">{next ? '' : a('calNone')}</span>
        <span className="accent flip">
          <Icon name="arrow" />
        </span>
      </button>
      {next && <OccCard o={next} staff={staff} showDate />}
    </div>
  );
}

function repeatLabel(a: (k: never) => string, n: number) {
  const t = a as unknown as (k: string) => string;
  if (!n) return t('calOnce');
  if (n === 1) return t('calDaily');
  if (n === 2) return t('calEvery2');
  if (n === 7) return t('calWeekly');
  if (n === 14) return t('calEvery2w');
  return t(n >= 5 ? 'calEveryN5' : 'calEveryN').replace('{n}', String(n));
}
