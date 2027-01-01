// Planned lessons (the calendar): dates of a repeating plan, the live list, export to the phone's
// calendar (Google / .ics), cancelling all lessons with one student.
import { useEffect, useState } from 'react';
import { backend, cutTutor, useAccount, type ClassPlan, type Profile } from './backend';

export const DAY = 86400000;
/** Repeat step in days (0 = one lesson). */
export const stepOf = (c: ClassPlan) => (c.weekly ? c.every || 7 : 0);
export const REPEATS = [0, 1, 2, 3, 4, 5, 6, 7, 14];
const rrule = (c: ClassPlan) => {
  const n = stepOf(c);
  const base = n % 7 === 0 ? `FREQ=WEEKLY${n > 7 ? `;INTERVAL=${n / 7}` : ''}` : `FREQ=DAILY${n > 1 ? `;INTERVAL=${n}` : ''}`;
  return `RRULE:${base}${c.until ? `;UNTIL=${z(c.until + DAY - 1000)}` : ''}`;
};
export const openUrl = (u: string) => window.open(u, '_blank', 'noopener');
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
      if (!stop) off = b.watchClasses((l) => setList(cutTutor(user) ? l.filter((c) => c.tutorUid !== user.cutFrom) : l));
    });
    return () => ((stop = true), off?.());
  }, [user?.uid, cutTutor(user)]); // eslint-disable-line react-hooks/exhaustive-deps
  return list;
}

// ---- add to the phone's calendar ----
const z = (t: number) => new Date(t).toISOString().replace(/[-:]/g, '').replace(/\.\d{3}/, '');
const esc = (s: string) => s.replace(/[\\;,]/g, (m) => '\\' + m).replace(/\n/g, '\\n');
export function icsFile(c: ClassPlan, title: string) {
  const lines = [
    'BEGIN:VCALENDAR',
    'VERSION:2.0',
    'PRODID:-//Sharh//Calendar//RU',
    'BEGIN:VEVENT',
    `UID:${c.id}@sharh`,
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
  a.download = 'sharh-lesson.ics';
  document.body.appendChild(a);
  a.click();
  a.remove();
}
export function googleLink(c: ClassPlan, title: string) {
  const q = new URLSearchParams({
    action: 'TEMPLATE',
    text: title,
    dates: `${z(c.start)}/${z(c.start + c.minutes * 60000)}`,
    details: (c.note ? c.note + '\n' : '') + appLink(),
  });
  if (c.weekly) q.set('recur', rrule(c));
  return `https://calendar.google.com/calendar/render?${q}`;
}

export const dayKey = (t: number) => {
  const d = new Date(t);
  return `${d.getFullYear()}-${d.getMonth()}-${d.getDate()}`;
};
export const startOfDay = (t: number) => {
  const d = new Date(t);
  d.setHours(0, 0, 0, 0);
  return d.getTime();
};

/** Cancels every coming lesson with one student in the signed-in tutor's calendar (the admin: in any).
 *  Past lessons stay in the calendar: a repeating plan ends yesterday. Group lessons are not touched.
 *  Returns how many plans were cancelled. */
export async function cancelLessonsWith(uid: string, me: Profile): Promise<number> {
  const b = await backend();
  const all = await new Promise<ClassPlan[]>((ok) => {
    let off: (() => void) | undefined;
    let got = false;
    off = b.watchClasses((l) => {
      if (got) return;
      got = true;
      queueMicrotask(() => off?.());
      ok(l);
    });
  });
  const now = Date.now();
  const mine = all.filter((c) => !c.groupId && c.members.length === 1 && c.members[0] === uid && upcoming([c], now, now + 800 * DAY).length > 0);
  for (const c of mine) {
    if (c.start < startOfDay(now) && c.tutorUid === me.uid) await b.saveClass({ ...c, until: startOfDay(now) - DAY });
    else await b.deleteClass(c.id);
  }
  return mine.length;
}
