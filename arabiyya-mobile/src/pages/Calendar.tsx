// Calendar (owner 2026-12-23): a tutor plans lessons (student or group, date, time, weekly, course
// lesson) and starts them from here at any time; a student sees own lessons and joins with one tap
// when the tutor has started. Every lesson can be added to the phone's calendar (Google / .ics).
import { lessonNo } from '../custom';
import { useEffect, useMemo, useRef, useState } from 'react';
import { createPortal } from 'react-dom';
import { backend, useAccount, type ClassPlan, type Group, type Profile } from '../backend';
import { DAY, dayKey, REPEATS, startOfDay, stepOf, upcoming, useClasses, type Occ } from '../classes';
import { useA } from '../acc-strings';
import { useI18n } from '../i18n';
import { go, useRoute } from '../router';
import { loadIndex, useLoad } from '../content';
import { Icon } from '../components/ui';
import { Crumbs, Panel, Shell } from '../components/shell';
import { OccCard, repeatLabel } from '../components/Week';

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
  const from = useRef([0, 0]); // where a swipe began
  const [sheet, setSheet] = useState(false); // the day's lessons, opened by a tap on a day (owner 2026-12-23)
  const edit = (c: ClassPlan | 'new') => (setSheet(false), setEditing(c), scrollTo({ top: 0, behavior: 'smooth' }));
  const loc = lang === 'ar' ? 'ar' : lang === 'ru' ? 'ru-RU' : 'en-GB';
  // #/calendar?edit=<id>: the pencil on Home
  const asked = useRoute().query.get('edit');
  useEffect(() => {
    const c = asked && list?.find((x) => x.id === asked);
    if (c) (setEditing(c), go('/calendar', true));
  }, [asked, list]);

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
  const turn = (k: number) => setMonth(new Date(m0.getFullYear(), m0.getMonth() + k, 1).getTime());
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
      <div
        onTouchStart={(e) => (from.current = [e.touches[0].clientX, e.touches[0].clientY])}
        onTouchEnd={(e) => {
          const dx = e.changedTouches[0].clientX - from.current[0];
          const dy = e.changedTouches[0].clientY - from.current[1];
          // a sideways swipe turns the month (the other way round in Arabic)
          if (Math.abs(dx) > 50 && Math.abs(dx) > 2 * Math.abs(dy)) turn((dx < 0 ? 1 : -1) * (lang === 'ar' ? -1 : 1));
        }}
      >
      <Panel className="cal-month">
        <div className="cal-head">
          <button className="icon-btn flip" onClick={() => turn(-1)} aria-label="‹">
            <Icon name="back" />
          </button>
          <b>{m0.toLocaleDateString(loc, { month: 'long', year: 'numeric' })}</b>
          <button className="icon-btn" onClick={() => turn(1)} aria-label="›">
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
      </div>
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
  const [mine, setMine] = useState(true); // become the tutor of a student who has none
  const [err, setErr] = useState('');
  const [busy, setBusy] = useState(false);
  useEffect(() => {
    backend().then(async (b) => {
      setStudents((await b.listUsers().catch(() => [])).filter((u) => u.role === 'student'));
      setGroups(await b.listGroups().catch(() => []));
    });
  }, []);
  const units = useMemo(() => (index?.units ?? []).filter((u) => u.ready && !u.draft), [index]);
  const u = units.find((x) => x.id === unit);
  const free = who.startsWith('s:') && students.find((x) => 's:' + x.uid === who && !x.tutorUid);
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
      if (free && mine) await (await backend()).setStudentTutor(free.uid, user.uid);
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
      {free && (
        <label className="chk">
          <input type="checkbox" checked={mine} onChange={(e) => setMine(e.target.checked)} />
          <span>{a('beTutor')}</span>
        </label>
      )}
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
                  {lessonNo(l.n, u.lessons)}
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
