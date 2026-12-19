// Demo implementation of backend.ts: no server, everything in this browser's localStorage.
// The first account becomes the admin. Live lessons sync between tabs of the same browser.
import type { Assignment, Impl, LessonFile, LiveDoc, Profile, TutorCard } from './backend';
import type { Progress } from './store';
import type { CLevel } from './custom';

interface DB {
  users: Record<string, Profile & { password: string }>;
  admins: string[];
  tutors: string[];
  live: Record<string, LiveDoc>;
  cards: Record<string, TutorCard>;
  progress: Record<string, Progress>;
  levels: Record<string, CLevel>;
  overrides: Record<string, unknown>;
  images: Record<string, string>;
  assignments: Record<string, Assignment>;
  files?: Record<string, LessonFile & { data: string }>;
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
  return { ...p, tutorUid: p.tutorUid ?? null, role: role(db, uid) };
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
    async signUp(name, email, password, tutor) {
      const db = read();
      email = email.trim().toLowerCase();
      if (!/^\S+@\S+\.\S+$/.test(email)) throw fail('auth/invalid-email');
      if (password.length < 6) throw fail('auth/weak-password');
      if (Object.values(db.users).some((u) => u.email === email)) throw fail('auth/email-already-in-use');
      const uid = 'u' + Math.random().toString(36).slice(2, 10);
      db.users[uid] = { uid, name, email, password, role: 'student', tutorRequest: tutor, createdAt: Date.now(), accessUntil: null, paid: null, tutorUid: null };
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
    async sendPaid(note) {
      const db = read();
      db.users[me()!].paid = { at: Date.now(), note };
      write(db);
      emit();
    },
    async listUsers() {
      const db = read();
      return Object.keys(db.users).map((uid) => pub(db, uid));
    },
    async setAccess(uid, until) {
      const db = read();
      db.users[uid].accessUntil = until;
      db.users[uid].paid = null;
      write(db);
      emit();
    },
    async setTutor(uid, yes) {
      const db = read();
      db.tutors = db.tutors.filter((x) => x !== uid);
      if (yes) db.tutors.push(uid);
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
      db.live[code] = { ...db.live[code], ...data };
      write(db);
      notify(code);
    },
    liveWatch(code, f) {
      if (!watchers.has(code)) watchers.set(code, new Set());
      watchers.get(code)!.add(f);
      return () => watchers.get(code)?.delete(f);
    },
    async liveGet(code) {
      return read().live[code] ?? null;
    },
    async getTutorCard(uid) {
      return read().cards[uid] ?? null;
    },
    async setTutorCard(c) {
      const db = read();
      db.cards[me()!] = c;
      write(db);
    },
    async setMyTutor(tutorUid) {
      const db = read();
      db.users[me()!].tutorUid = tutorUid;
      write(db);
    },
    async requestTutor() {
      const db = read();
      db.users[me()!].tutorRequest = true;
      write(db);
    },
    async loadProgress() {
      const uid = me();
      return uid ? (read().progress[uid] ?? null) : null;
    },
    async listLevels(all) {
      return Object.values(read().levels).filter((l) => all || l.published);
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
    async uploadFile(lesson, name, type, data, onPart) {
      if (data.length > 3_000_000) throw fail('demo/too-big');
      const db = read();
      const id = Math.random().toString(36).slice(2, 10);
      db.files = { ...db.files, [id]: { id, lesson, name, type, size: Math.round((data.length * 3) / 4), parts: 1, by: me()!, at: Date.now(), data } };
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
