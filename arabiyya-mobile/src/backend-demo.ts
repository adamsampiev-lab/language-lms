// Demo implementation of backend.ts: no server, everything in this browser's localStorage.
// The first account becomes the admin. Live lessons sync between tabs of the same browser.
import type { Signup, SignupPage } from './signup';
import type { AppInfo, Assignment, Bill, ClassPlan, Group, Impl, Invite, LessonAnswer, LessonFile, LessonTime, LessonVideo, LiveDoc, LiveWho, Message, Payment, Plan, Profile, Submission, Terms, TrialRequest, TutorCard } from './backend';
import { idbDel, idbPut } from './video';
import { newCode } from './backend';
import type { Progress } from './store';
import type { CLevel } from './custom';

interface DB {
  users: Record<string, Profile & { password: string }>;
  admins: string[];
  tutors: string[];
  co?: string[];
  payments?: Record<string, Payment>;
  app?: AppInfo;
  live: Record<string, LiveDoc>;
  who?: Record<string, Record<string, LiveWho>>;
  cards: Record<string, TutorCard>;
  progress: Record<string, Progress>;
  levels: Record<string, CLevel>;
  overrides: Record<string, unknown>;
  images: Record<string, string>;
  assignments: Record<string, Assignment>;
  files?: Record<string, LessonFile & { data: string }>;
  invites?: Record<string, Invite>;
  groups?: Record<string, Group>;
  subs?: Record<string, Submission>;
  classes?: Record<string, ClassPlan>;
  messages?: Record<string, Message>;
  seen?: Record<string, number>;
  videos?: Record<string, LessonVideo>;
  hosts?: Record<string, number>;
  times?: Record<string, LessonTime>;
  answers?: Record<string, LessonAnswer>;
  terms?: Record<string, Terms[]>;
  bills?: Record<string, Bill>;
  trials?: Record<string, TrialRequest>;
  signupPages?: Record<string, SignupPage>;
  signups?: Record<string, Signup>;
  me: string | null;
}
const KEY = 'yusr.demo';
const read = (): DB => {
  try {
    return { users: {}, admins: [], tutors: [], live: {}, cards: {}, progress: {}, levels: {}, overrides: {}, images: {}, assignments: {}, me: null, ...JSON.parse(localStorage.getItem(KEY) || '{}') };
  } catch {
    return { users: {}, admins: [], tutors: [], live: {}, cards: {}, progress: {}, levels: {}, overrides: {}, images: {}, assignments: {}, me: null };
  }
};
const write = (db: DB) => localStorage.setItem(KEY, JSON.stringify(db));
const fail = (code: string) => Object.assign(new Error(code), { code });
const role = (db: DB, uid: string) => (db.admins.includes(uid) ? 'admin' : db.tutors.includes(uid) ? 'tutor' : 'student');
const pub = (db: DB, uid: string): Profile => {
  const { password: _pw, ...p } = db.users[uid];
  void _pw;
  return { ...p, free: p.free ?? null, cutFrom: p.cutFrom ?? null, level: p.level ?? null, levelHow: p.levelHow ?? '', levelAt: p.levelAt ?? null, startAt: p.startAt ?? '', tutorUid: p.tutorUid ?? null, groups: p.groups ?? [], hwRequired: !!p.hwRequired, openLessons: p.openLessons ?? [], plan: p.plan ?? null, planAt: p.planAt ?? null, payAt: p.payAt ?? null, planLog: p.planLog ?? [], openTo: p.openTo ?? '', co: !!db.co?.includes(uid), role: role(db, uid) };
};

export function create(): Impl {
  let cb: (p: Profile | null) => void = () => {};
  // a session is per tab (sessionStorage), so two tabs can be two different people
  const me = () => sessionStorage.getItem('yusr.demo.me') ?? read().me;
  const setMe = (uid: string | null) => {
    if (uid) sessionStorage.setItem('yusr.demo.me', uid);
    else sessionStorage.removeItem('yusr.demo.me');
    const db = read();
    db.me = uid;
    write(db);
  };
  const emit = () => {
    const db = read();
    const uid = me();
    cb(uid && db.users[uid] ? pub(db, uid) : null);
  };
  const watchers = new Map<string, Set<(d: LiveDoc | null) => void>>();
  window.addEventListener('storage', (e) => {
    if (e.key !== KEY) return;
    const db = read();
    watchers.forEach((set, code) => set.forEach((f) => f(db.live[code] ?? null)));
    emit();
  });
  const notify = (code: string) => {
    const d = read().live[code] ?? null;
    watchers.get(code)?.forEach((f) => f(d));
  };

  return {
    watchAuth(f) {
      cb = f;
      setTimeout(emit, 0);
    },
    async signUp(name, email, password) {
      const db = read();
      email = email.trim().toLowerCase();
      if (!/^\S+@\S+\.\S+$/.test(email)) throw fail('auth/invalid-email');
      if (password.length < 6) throw fail('auth/weak-password');
      if (Object.values(db.users).some((u) => u.email === email)) throw fail('auth/email-already-in-use');
      const uid = 'u' + Math.random().toString(36).slice(2, 10);
      db.users[uid] = { uid, name, email, password, role: 'student', co: false, tutorRequest: false, createdAt: Date.now(), accessUntil: null, free: null, paid: null, plan: null, planAt: null, payAt: null, planLog: [], openTo: '', level: null, levelHow: '', levelAt: null, startAt: '', cutFrom: null, tutorUid: null, groups: [], hwRequired: false, openLessons: [] };
      if (db.admins.length === 0) db.admins.push(uid);
      write(db);
      setMe(uid);
      emit();
    },
    async signIn(email, password) {
      const db = read();
      const u = Object.values(db.users).find((x) => x.email === email.trim().toLowerCase());
      if (!u || u.password !== password) throw fail('auth/invalid-credential');
      setMe(u.uid);
      emit();
    },
    async signOut() {
      setMe(null);
      emit();
    },
    async resetPassword() {
      /* demo: nothing to send */
    },
    async refresh() {
      emit();
    },
    async choosePlan(plan: Plan, pay) {
      const db = read();
      const u = db.users[me()!];
      if (u.plan !== plan) Object.assign(u, { plan, planAt: Date.now(), planLog: [...(u.planLog ?? []), { p: plan, at: Date.now() }] });
      if (pay) u.payAt = Date.now();
      write(db);
      emit();
    },
    async confirmPayment(u, amount, until) {
      const db = read();
      const m = me()!;
      const id = 'p' + Math.random().toString(36).slice(2, 10);
      db.payments = { ...db.payments, [id]: { id, studentUid: u.uid, studentName: u.name, tutorUid: u.tutorUid ?? '', by: m, byName: db.users[m].name, amount, prev: u.accessUntil, until, at: Date.now(), cancelled: false, cancelledName: '' } };
      Object.assign(db.users[u.uid], { accessUntil: until, payAt: null, paid: null });
      write(db);
    },
    async cancelPayment(p) {
      const db = read();
      Object.assign(db.payments![p.id], { cancelled: true, cancelledName: db.users[me()!].name });
      const u = db.users[p.studentUid];
      if (u?.accessUntil === p.until) u.accessUntil = p.prev;
      write(db);
    },
    async listPayments(studentUid) {
      const db = read();
      const m = me()!;
      const boss = db.admins.includes(m) || !!db.co?.includes(m);
      return Object.values(db.payments ?? {})
        .filter((p) => (boss || p.tutorUid === m || p.studentUid === m) && (!studentUid || p.studentUid === studentUid))
        .sort((x, y) => y.at - x.at);
    },
    async getAppInfo() {
      return { payDetails: '', rule: false, ...read().app };
    },
    async saveAppInfo(d) {
      const db = read();
      db.app = { payDetails: '', rule: false, ...db.app, ...d };
      write(db);
    },
    async setCoAdmin(uid, yes) {
      const db = read();
      db.co = [...(db.co ?? []).filter((x) => x !== uid), ...(yes ? [uid] : [])];
      write(db);
    },
    async saveMyLevel(level, how) {
      const db = read();
      Object.assign(db.users[me()!], { level, levelHow: how, levelAt: Date.now() });
      write(db);
    },
    async setLevel(uid, level, startAt) {
      const db = read();
      Object.assign(db.users[uid], { level, levelHow: 'set', levelAt: Date.now(), startAt });
      write(db);
    },
    async deleteUser(uid) {
      const db = read();
      delete db.users[uid];
      delete db.progress[uid];
      if (db.trials) delete db.trials[uid];
      for (const [id, x] of Object.entries(db.assignments)) if (x.studentUid === uid) delete db.assignments[id];
      for (const [id, x] of Object.entries(db.subs ?? {})) if (x.studentUid === uid) delete db.subs![id];
      write(db);
    },
    async setOpenTo(uid, where) {
      const db = read();
      db.users[uid].openTo = where;
      write(db);
    },
    async listUsers(all) {
      const db = read();
      const m = me()!;
      const list = Object.keys(db.users).map((uid) => pub(db, uid));
      return db.admins.includes(m) || (all && db.co?.includes(m)) ? list : list.filter((u) => u.tutorUid === m);
    },
    async setStudentTutor(uid, tutorUid) {
      const db = read();
      db.users[uid].tutorUid = tutorUid;
      db.users[uid].groups = [];
      write(db);
    },
    async myInvite() {
      const db = read();
      const m = me()!;
      const own = Object.values(db.invites ?? {}).find((i) => i.tutorUid === m && !i.groupId);
      if (own) return own.code;
      const code = newCode();
      db.invites = { ...db.invites, [code]: { code, tutorUid: m, tutorName: db.users[m].name, groupId: '', groupName: '' } };
      write(db);
      return code;
    },
    async newInvite() {
      const db = read();
      const m = me()!;
      const inv: Record<string, Invite> = Object.fromEntries(Object.entries(db.invites ?? {}).filter(([, i]) => i.tutorUid !== m));
      for (const g of Object.values(db.groups ?? {}).filter((x) => x.tutorUid === m)) {
        g.invite = newCode();
        inv[g.invite] = { code: g.invite, tutorUid: m, tutorName: db.users[m].name, groupId: g.id, groupName: g.name };
      }
      const code = newCode();
      inv[code] = { code, tutorUid: m, tutorName: db.users[m].name, groupId: '', groupName: '' };
      db.invites = inv;
      for (const u of Object.values(db.users)) if (u.tutorUid === m) [u.tutorUid, u.cutFrom] = [null, m];
      write(db);
      return code;
    },
    async listCut() {
      const db = read();
      const m = me()!;
      return Object.values(db.users).filter((u) => u.cutFrom === m && !u.tutorUid).map((u) => pub(db, u.uid));
    },
    async getInvite(code) {
      return read().invites?.[code] ?? null;
    },
    async acceptInvite(inv) {
      const db = read();
      const u = db.users[me()!];
      u.tutorUid = inv.tutorUid;
      if (inv.groupId) u.groups = [...new Set([...(u.groups ?? []), inv.groupId])];
      write(db);
      emit();
    },
    async listGroups() {
      const db = read();
      const m = me()!;
      return Object.values(db.groups ?? {}).filter((g) => role(db, m) === 'admin' || g.tutorUid === m);
    },
    async saveGroup(g) {
      const db = read();
      const m = me()!;
      if (g.id && db.groups?.[g.id]) {
        db.groups[g.id].name = g.name;
        write(db);
        return g.id;
      }
      const id = 'g' + Math.random().toString(36).slice(2, 10);
      const code = newCode();
      db.groups = { ...db.groups, [id]: { id, tutorUid: m, name: g.name, invite: code, live: '' } };
      db.invites = { ...db.invites, [code]: { code, tutorUid: m, tutorName: db.users[m].name, groupId: id, groupName: g.name } };
      write(db);
      return id;
    },
    async deleteGroup(id) {
      const db = read();
      const inv = db.groups?.[id]?.invite;
      delete db.groups?.[id];
      if (inv) delete db.invites?.[inv];
      write(db);
    },
    async setInGroup(uid, gid, inside) {
      const db = read();
      const u = db.users[uid];
      const set = new Set(u.groups ?? []);
      if (inside) set.add(gid);
      else set.delete(gid);
      u.groups = [...set];
      write(db);
      if (uid === me()) emit();
    },
    async setGroupLive(gid, code) {
      const db = read();
      if (db.groups?.[gid]) db.groups[gid].live = code;
      write(db);
    },
    watchGroups(ids, f) {
      const send = () => f(ids.map((id) => read().groups?.[id]).filter((g): g is Group => !!g));
      send();
      const on = (e: StorageEvent) => e.key === KEY && send();
      window.addEventListener('storage', on);
      window.addEventListener('yusr-classes', send);
      const t = setInterval(send, 3000);
      return () => (window.removeEventListener('storage', on), window.removeEventListener('yusr-classes', send), clearInterval(t));
    },
    watchClasses(f) {
      const send = () => {
        const db = read();
        const uid = me();
        if (!uid) return f([]);
        const r = role(db, uid);
        f(Object.values(db.classes ?? {}).filter((c) => r === 'admin' || c.tutorUid === uid || c.members.includes(uid)));
      };
      send();
      const on = (e: StorageEvent) => e.key === KEY && send();
      window.addEventListener('storage', on);
      const t = setInterval(send, 3000);
      return () => (window.removeEventListener('storage', on), clearInterval(t));
    },
    async sendInvite(code, studentUid) {
      const db = read();
      const m = me()!;
      const id = `${code}_${studentUid}`;
      db.messages = { ...db.messages, [id]: { id, tutorUid: m, tutorName: db.users[m].name, studentUid, code, at: Date.now(), readAt: null } };
      write(db);
    },
    watchMessages(f, code) {
      let was = '';
      const send = () => {
        const m = me();
        const l = Object.values(read().messages ?? {})
          .filter((x) => (code ? x.tutorUid === m && x.code === code : x.studentUid === m))
          .sort((x, y) => y.at - x.at);
        if (JSON.stringify(l) !== was) f(((was = JSON.stringify(l)), l));
      };
      send();
      const t = setInterval(send, 1000);
      return () => clearInterval(t);
    },
    async readMessage(id) {
      const db = read();
      if (db.messages?.[id]) db.messages[id].readAt = Date.now();
      write(db);
    },
    async inboxSeen() {
      return read().seen?.[me()!] ?? 0;
    },
    async setInboxSeen() {
      const db = read();
      db.seen = { ...db.seen, [me()!]: Date.now() };
      write(db);
    },
    async saveClass(c) {
      const db = read();
      const id = c.id || 'c' + Math.random().toString(36).slice(2, 10);
      const old = db.classes?.[id];
      db.classes = { ...db.classes, [id]: { ...c, id, live: old?.live ?? '', liveAt: old?.liveAt ?? 0 } };
      write(db);
      dispatchEvent(new Event('yusr-classes'));
      return id;
    },
    async deleteClass(id) {
      const db = read();
      delete db.classes?.[id];
      write(db);
      dispatchEvent(new Event('yusr-classes'));
    },
    async setClassLive(id, code, at = 0) {
      const db = read();
      if (db.classes?.[id]) Object.assign(db.classes[id], { live: code, liveAt: at });
      write(db);
      dispatchEvent(new Event('yusr-classes'));
    },
    async lessonVideos(unit, lesson) {
      const db = read();
      const uid = me();
      const r = uid ? role(db, uid) : 'student';
      const tu = uid ? db.users[uid]?.tutorUid ?? '' : '';
      return Object.values(db.videos ?? {})
        .filter((v) => v.unit === unit && v.lesson === lesson && (v.all || r === 'admin' || v.tutorUid === uid || (tu && v.tutorUid === tu)))
        .sort((a, b) => a.at - b.at);
    },
    async getVideo(id) {
      const db = read();
      const v = db.videos?.[id];
      const uid = me();
      const r = uid ? role(db, uid) : 'student';
      const tu = uid ? db.users[uid]?.tutorUid ?? '' : '';
      return v && (v.all || r === 'admin' || v.tutorUid === uid || (tu && v.tutorUid === tu)) ? v : null;
    },
    async saveVideo(v) {
      const db = read();
      const id = v.id || 'v' + Math.random().toString(36).slice(2, 10);
      db.videos = { ...db.videos, [id]: { ...(db.videos?.[id] ?? { at: Date.now() }), ...v, id } as LessonVideo };
      write(db);
      return id;
    },
    async deleteVideo(v) {
      const db = read();
      delete db.videos?.[v.id];
      write(db);
      if (v.path) await idbDel(v.path).catch(() => {});
    },
    async deleteVideoFile(path) {
      await idbDel(path).catch(() => {});
    },
    async uploadVideo(file, onProgress) {
      // the demo keeps the file in this browser (IndexedDB)
      const path = 'f' + Math.random().toString(36).slice(2, 10);
      onProgress(30);
      await idbPut(path, file);
      onProgress(100);
      return { url: 'idb:' + path, path };
    },
    async sendSubmission(x) {
      const db = read();
      const id = 's' + Math.random().toString(36).slice(2, 10);
      db.subs = { ...db.subs, [id]: { ...x, id, at: Date.now(), status: 'new', comment: '', grade: '', checkedAt: null } };
      write(db);
    },
    async listSubmissions(asTutor, onlyNew) {
      const m = me()!;
      return Object.values(read().subs ?? {})
        .filter((x) => (asTutor ? x.tutorUid === m : x.studentUid === m) && (!onlyNew || x.status === 'new'))
        .sort((a, b) => b.at - a.at);
    },
    async submissionsOf(studentUid) {
      const m = me()!;
      const db = read();
      return Object.values(db.subs ?? {})
        .filter((x) => x.studentUid === studentUid && (db.admins.includes(m) || db.co?.includes(m) || x.tutorUid === m))
        .sort((a, b) => b.at - a.at);
    },
    async checkSubmission(id, comment, grade) {
      const db = read();
      const x = db.subs?.[id];
      if (x) Object.assign(x, { status: 'checked', comment, grade, checkedAt: Date.now() });
      write(db);
    },
    async setFree(uid, until) {
      const db = read();
      Object.assign(db.users[uid], { free: until, accessUntil: until, paid: null, payAt: null });
      write(db);
      emit();
    },
    async setAccess(uid, until) {
      const db = read();
      db.users[uid].accessUntil = until;
      db.users[uid].paid = null;
      db.users[uid].payAt = null;
      write(db);
      emit();
    },
    async setHwRequired(uid, on) {
      const db = read();
      db.users[uid].hwRequired = on;
      write(db);
      emit();
    },
    async openLesson(uid, where, open) {
      const db = read();
      const rest = (db.users[uid].openLessons ?? []).filter((x) => x !== where);
      db.users[uid].openLessons = open ? [...rest, where] : rest;
      write(db);
      emit();
    },
    async setTutor(uid, yes) {
      const db = read();
      db.tutors = db.tutors.filter((x) => x !== uid);
      if (yes) db.tutors.push(uid);
      else db.co = (db.co ?? []).filter((x) => x !== uid);
      db.users[uid].tutorRequest = false;
      write(db);
      emit();
    },
    async liveCreate(d) {
      const db = read();
      db.live[d.code] = d;
      write(db);
    },
    async liveUpdate(code, data) {
      const db = read();
      if (!db.live[code]) return;
      db.live[code] = { ...db.live[code], ...data, at: Date.now() };
      write(db);
      notify(code);
    },
    liveWatch(code, f) {
      if (!watchers.has(code)) watchers.set(code, new Set());
      watchers.get(code)!.add(f);
      queueMicrotask(() => f(read().live[code] ?? null));
      return () => watchers.get(code)?.delete(f);
    },
    async liveGet(code) {
      return read().live[code] ?? null;
    },
    async liveHere(code, on, name) {
      const db = read();
      const uid = me();
      if (!uid) return;
      db.who = { ...db.who, [code]: { ...db.who?.[code], [uid]: { uid, name, on, n: Date.now() } } };
      write(db);
    },
    liveWatchWho(code, f) {
      const send = () => f(Object.values(read().who?.[code] ?? {}));
      send();
      const t = setInterval(send, 2000);
      return () => clearInterval(t);
    },
    async hostBeat(code) {
      const db = read();
      db.hosts = { ...db.hosts, [code]: Date.now() };
      write(db);
    },
    watchHost(code, f) {
      const send = () => f(read().hosts?.[code] ?? 0);
      send();
      const t = setInterval(send, 2000);
      return () => clearInterval(t);
    },
    async timeStart(code, tutorUid, tutorName, name) {
      const db = read();
      const id = `${code}_${me()}`;
      const now = Date.now();
      const was = db.times?.[id];
      const gap = was ? (now - was.at) / 1000 : 0;
      const sec = was ? was.sec + (gap <= 900 ? gap : 0) : 0;
      db.times = { ...db.times, [id]: { code, tutorUid, tutorName, studentUid: me()!, studentName: name, from: was?.from ?? now, at: now, sec } };
      write(db);
      return sec;
    },
    async timeBeat(code, sec) {
      const db = read();
      const x = db.times?.[`${code}_${me()}`];
      if (x) Object.assign(x, { sec, at: Date.now() });
      write(db);
    },
    async lessonTimes() {
      const db = read();
      const m = me()!;
      return Object.values(db.times ?? {}).filter((x) => db.admins.includes(m) || x.tutorUid === m || x.studentUid === m);
    },
    async lessonAnswers() {
      const db = read();
      const m = me()!;
      return Object.values(db.answers ?? {}).filter((x) => db.admins.includes(m) || x.studentUid === m);
    },
    async answerLesson(x) {
      const db = read();
      db.answers = { ...db.answers, [x.id]: { ...x, studentUid: me()!, studentName: db.users[me()!].name } };
      write(db);
    },
    async isAdminUid(uid) {
      return read().admins.includes(uid);
    },
    async listTerms() {
      const db = read();
      const m = me()!;
      return db.admins.includes(m) ? (db.terms ?? {}) : { [m]: db.terms?.[m] ?? [] };
    },
    async saveTerms(uid, log) {
      const db = read();
      db.terms = { ...db.terms, [uid]: log };
      write(db);
    },
    async listBills() {
      const db = read();
      return Object.values(db.bills ?? {}).filter((x) => db.admins.includes(me()!) || x.tutorUid === me());
    },
    async setBill(tutorUid, month, amount) {
      const db = read();
      db.bills = { ...db.bills, [`${tutorUid}_${month}`]: { tutorUid, month, amount } };
      write(db);
    },
    async sendTrial(contact, when) {
      const db = read();
      const uid = me()!;
      db.trials = { ...db.trials, [uid]: { uid, name: db.users[uid].name, contact, when, at: Date.now(), done: false } };
      write(db);
    },
    async myTrial() {
      return read().trials?.[me()!] ?? null;
    },
    async listTrials() {
      return Object.values(read().trials ?? {}).sort((x, y) => y.at - x.at);
    },
    async setTrialDone(uid, done) {
      const db = read();
      if (db.trials?.[uid]) db.trials[uid].done = done;
      write(db);
    },
    async getSignupPage(uid) {
      return read().signupPages?.[uid] ?? null;
    },
    async saveSignupPage(p) {
      const db = read();
      const uid = me()!;
      db.signupPages = { ...db.signupPages, [uid]: { ...p, tutorUid: uid, tutorName: db.users[uid].name } };
      write(db);
    },
    async sendSignup(tutorUid, people) {
      const db = read();
      for (const p of people) {
        const id = 's' + Math.random().toString(36).slice(2, 10);
        db.signups = { ...db.signups, [id]: { ...p, id, tutorUid, at: Date.now(), start: '', paid: false, solo: false, gid: '', gslots: [] } };
      }
      write(db);
    },
    watchSignups(f) {
      const say = () => f(Object.values(read().signups ?? {}).filter((x) => x.tutorUid === me()).sort((x, y) => y.at - x.at));
      say();
      window.addEventListener('storage', say);
      window.addEventListener('yusr-signups', say);
      return () => (window.removeEventListener('storage', say), window.removeEventListener('yusr-signups', say));
    },
    async markSignups(ids, m) {
      const db = read();
      for (const id of ids) if (db.signups?.[id]) Object.assign(db.signups[id], m);
      write(db);
      dispatchEvent(new Event('yusr-signups'));
    },
    async deleteSignup(id) {
      const db = read();
      if (db.signups) delete db.signups[id];
      write(db);
      dispatchEvent(new Event('yusr-signups'));
    },
    async getTutorCard(uid) {
      return read().cards[uid] ?? null;
    },
    async setTutorCard(c) {
      const db = read();
      db.cards[me()!] = c;
      write(db);
    },
    async loadProgress() {
      const uid = me();
      return uid ? (read().progress[uid] ?? null) : null;
    },
    async listLevels(p) {
      if (!p) return [];
      return Object.values(read().levels).filter((l) =>
        p.role === 'admin' ? true
        : p.role === 'tutor' ? l.ownerUid === p.uid || (!!l.common && l.published)
        : l.published && (!!l.common || l.ownerUid === p.tutorUid));
    },
    async saveLevel(lv) {
      const db = read();
      const id = lv.id || 'L' + Math.random().toString(36).slice(2, 10);
      db.levels[id] = { ...lv, id };
      write(db);
      return id;
    },
    async deleteLevel(id) {
      const db = read();
      delete db.levels[id];
      write(db);
    },
    async getOverride(unitId) {
      return (read().overrides[unitId] ?? null) as never;
    },
    async saveOverride(unitId, data) {
      const db = read();
      if (data) db.overrides[unitId] = data;
      else delete db.overrides[unitId];
      write(db);
    },
    async saveImage(data) {
      const db = read();
      const id = 'i' + Math.random().toString(36).slice(2, 10);
      db.images[id] = data;
      write(db);
      return 'cimg:' + id;
    },
    async getImage(id) {
      return read().images[id] ?? null;
    },
    async createAssignment(a) {
      const db = read();
      const id = 'a' + Math.random().toString(36).slice(2, 10);
      db.assignments[id] = { ...a, id, createdAt: Date.now() };
      write(db);
    },
    async listAssignments(studentUid) {
      return Object.values(read().assignments).filter((a) => a.studentUid === studentUid);
    },
    async deleteAssignment(id) {
      const db = read();
      delete db.assignments[id];
      write(db);
    },
    async progressOf(uid) {
      return read().progress[uid] ?? null;
    },
    async saveProgress(p) {
      const uid = me();
      if (!uid) return;
      const db = read();
      db.progress[uid] = p;
      write(db);
    },
    async listFiles(lesson) {
      return Object.values(read().files ?? {})
        .filter((f) => f.lesson === lesson)
        .map(({ data: _d, ...f }) => (void _d, f))
        .sort((a, b) => a.at - b.at);
    },
    async uploadFile(lesson, name, type, data, onPart, common) {
      if (data.length > 3_000_000) throw fail('demo/too-big');
      const db = read();
      const id = Math.random().toString(36).slice(2, 10);
      db.files = { ...db.files, [id]: { id, lesson, name, type, size: Math.round((data.length * 3) / 4), parts: 1, by: me()!, common: !!common, at: Date.now(), data } };
      write(db);
      onPart?.(1, 1);
    },
    async fileData(f) {
      return read().files?.[f.id]?.data ?? '';
    },
    async deleteFile(f) {
      const db = read();
      delete db.files?.[f.id];
      write(db);
    },
  };
}
