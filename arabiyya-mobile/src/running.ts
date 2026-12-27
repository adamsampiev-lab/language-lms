// Lessons that are running right now, for this person: the calendar lessons and groups that carry a
// live code, each checked against the lesson itself (the mark alone may be left over from a closed
// tab). Used by the strip on every page and by the calendar cards.
import { useEffect, useState, useSyncExternalStore } from 'react';
import { backend, endOther, hostedCode, isRunning, joinLive, liveNow, onAccount, type ClassPlan, type Group, type LiveDoc } from './backend';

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
let extra = ''; // a tutor's lesson by code, started on this device
let uid = '';
let staff = false;
let stop: (() => void)[] = [];

function marks() {
  const m = new Map<string, string>();
  for (const c of classes) if (c.live && (!staff || c.tutorUid === uid)) m.set(c.live, staff ? c.title : '');
  for (const g of groups) if (g.live && (!staff || g.tutorUid === uid)) m.set(g.live, g.name);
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
    return doc && isRunning(doc) ? [{ code, doc, title: title || (staff && doc.title) || '' }] : [];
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
    if (!ready || (p?.uid ?? '') + (p?.groups.join() ?? '') + p?.role === key) return;
    key = (p?.uid ?? '') + (p?.groups.join() ?? '') + p?.role;
    stop.forEach((f) => f());
    stop = [];
    [classes, groups] = [[], []];
    uid = p?.uid ?? '';
    staff = !!p && p.role !== 'student';
    extra = staff ? hostedCode() : '';
    update();
    if (!p) return;
    const mine = key;
    backend().then(async (b) => {
      if (mine !== key) return;
      stop.push(b.watchClasses((c) => ((classes = c), update())));
      const ids = staff ? (await b.listGroups().catch(() => [])).filter((g) => g.tutorUid === uid).map((g) => g.id) : p.groups;
      if (mine === key && ids.length) stop.push(b.watchGroups(ids, (g) => ((groups = g), update())));
    });
  });
}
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
