// Lessons that are running right now, for this person: the calendar lessons and groups that carry a
// live code, and for a student the lessons a tutor invited to (the inbox), each checked against the lesson itself (the mark alone may be left over from a closed
// tab). Used by the strip on every page and by the calendar cards.
import { useEffect, useState, useSyncExternalStore } from 'react';
import { backend, cutTutor, endOther, hostedCode, isRunning, joinLive, liveNow, onAccount, subscribeLive, type ClassPlan, type Group, type LiveDoc, type Message } from './backend';

export interface Running {
  code: string;
  doc: LiveDoc;
  title: string; // staff: who the lesson is with; student: the group's name ('' = one-to-one)
}
let list: Running[] = [];
const subs = new Set<() => void>();
const docs = new Map<string, LiveDoc | null>(); // code -> the lesson (null = not known or gone)
const offs = new Map<string, () => void>();
let classes: ClassPlan[] = [];
let groups: Group[] = [];
let msgs: Message[] | null = null; // a student's inbox (null = not known yet)
let extra = ''; // a tutor's lesson by code, started on this device
let uid = '';
let cut = ''; // the tutor who replaced the code: their lessons are not shown
let staff = false;
let stop: (() => void)[] = [];

const DAY_MS = 86400000; // an older invitation is not worth asking about: its lesson is over
function marks() {
  const m = new Map<string, string>();
  for (const c of classes) if (c.live && (!staff || c.tutorUid === uid)) m.set(c.live, staff ? c.title : '');
  for (const g of groups) if (g.live && (!staff || g.tutorUid === uid)) m.set(g.live, g.name);
  for (const x of msgs ?? []) if (Date.now() - x.at < DAY_MS && !m.has(x.code)) m.set(x.code, '');
  if (extra && !m.has(extra)) m.set(extra, '');
  return m;
}
function update() {
  const m = marks();
  for (const [code, off] of offs)
    if (!m.has(code)) {
      off();
      offs.delete(code);
      docs.delete(code);
    }
  for (const code of m.keys())
    if (!offs.has(code)) {
      offs.set(code, () => {});
      backend().then((b) => {
        if (offs.has(code)) offs.set(code, b.liveWatch(code, (d) => (docs.set(code, d), publish())));
      });
    }
  publish();
}
function publish() {
  const m = marks();
  list = [...m].flatMap(([code, title]) => {
    const doc = docs.get(code);
    return doc && isRunning(doc) && (!staff || doc.tutorUid === uid) && doc.tutorUid !== cut ? [{ code, doc, title: title || (staff && doc.title) || '' }] : [];
  });
  subs.forEach((f) => f());
  if (staff) tidy(m);
  else follow();
}
/** The tutor's own marks of lessons that are over (closed tab, forgotten): taken off. */
const tidied = new Set<string>();
function tidy(m: Map<string, string>) {
  for (const code of m.keys()) {
    const d = docs.get(code);
    if (!d || isRunning(d) || tidied.has(code) || d.tutorUid !== uid) continue;
    tidied.add(code);
    if (extra === code) extra = '';
    const c = classes.find((x) => x.live === code);
    const g = groups.find((x) => x.live === code);
    endOther({ ...d, classId: c?.id ?? '', groupId: g?.id ?? '' });
  }
}
/** The tutor started the lesson anew: a student still sitting in the old one moves along. */
function follow() {
  const f = liveNow().following;
  if (!f) return;
  const next = list.find((r) => r.code !== f.code && r.doc.tutorUid === f.tutorUid && (r.doc.startedAt ?? 0) > (f.startedAt ?? 0));
  if (next) joinLive(next.code);
}

function start() {
  onAccount((p, ready) => {
    const k = (p?.uid ?? '') + (p?.groups.join() ?? '') + p?.role + cutTutor(p);
    if (!ready || k === key) return;
    key = k;
    stop.forEach((f) => f());
    stop = [];
    [classes, groups] = [[], []];
    msgs = null;
    uid = p?.uid ?? '';
    staff = !!p && p.role !== 'student';
    cut = cutTutor(p) || '-';
    extra = staff ? hostedCode() : '';
    update();
    if (!p) return;
    const mine = key;
    backend().then(async (b) => {
      if (mine !== key) return;
      stop.push(b.watchClasses((c) => ((classes = c.filter((x) => x.tutorUid !== cut)), update())));
      if (!staff) stop.push(b.watchMessages((m) => ((msgs = m.filter((x) => x.tutorUid !== cut)), update(), readCurrent())));
      const ids = staff ? (await b.listGroups().catch(() => [])).filter((g) => g.tutorUid === uid).map((g) => g.id) : p.groups;
      if (mine === key && ids.length) stop.push(b.watchGroups(ids, (g) => ((groups = g), update())));
    });
  });
}
/** Joined from the strip or by the code: the invitation to this lesson is read. */
function readCurrent() {
  const code = liveNow().following?.code;
  const m = code && msgs?.find((x) => x.code === code && !x.readAt);
  if (m) backend().then((b) => b.readMessage(m.id).catch(() => {}));
}
subscribeLive(readCurrent);
/** The student's inbox: invitations, newest first (null = not known yet). */
export function useMessages(): Message[] | null {
  useRunning();
  return useSyncExternalStore(
    (l) => (subs.add(l), () => subs.delete(l)),
    () => msgs,
  );
}
/** Is the lesson of an invitation still on? undefined = being asked. */
export const lessonOn = (m: Message): boolean | undefined =>
  Date.now() - m.at >= DAY_MS ? false : docs.has(m.code) ? isRunning(docs.get(m.code)) : undefined;
/** The student's planned lessons as they are now (useRunning tells about changes). */
export const myClasses = () => classes;
/** Students of a calendar lesson (the tutor's own plan). */
export const classMembers = (id: string) => classes.find((c) => c.id === id)?.members ?? [];

let key = '-';
let started = false;
/** Lessons running now that I may lead (tutor) or join (student). */
export function useRunning(): Running[] {
  useEffect(() => {
    if (started) return;
    started = true;
    start();
  }, []);
  return useSyncExternalStore(
    (l) => (subs.add(l), () => subs.delete(l)),
    () => list,
  );
}

/** Names of a group's students (the tutor's list), for "who is in the lesson". */
export function useGroupNames(groupId: string) {
  const [names, setNames] = useState<{ uid: string; name: string }[]>([]);
  useEffect(() => {
    setNames([]);
    if (!groupId) return;
    let off = false;
    backend()
      .then((b) => b.listUsers())
      .then((u) => !off && setNames(u.filter((x) => x.role === 'student' && x.groups.includes(groupId)).map((x) => ({ uid: x.uid, name: x.name }))))
      .catch(() => {});
    return () => void (off = true);
  }, [groupId]);
  return names;
}
