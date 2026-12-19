// Firebase implementation of backend.ts (Auth email/password + Firestore). Loaded only when
// firebase-config.ts has an apiKey.
import { initializeApp } from 'firebase/app';
import {
  createUserWithEmailAndPassword,
  getAuth,
  onAuthStateChanged,
  sendPasswordResetEmail,
  signInWithEmailAndPassword,
  signOut,
  updateProfile,
  type User,
} from 'firebase/auth';
import {
  collection,
  deleteDoc,
  doc,
  getDoc,
  getDocs,
  getFirestore,
  addDoc,
  query,
  where,
  onSnapshot,
  serverTimestamp,
  setDoc,
  Timestamp,
  updateDoc,
} from 'firebase/firestore';
import { FIREBASE } from './firebase-config';
import type { Assignment, Impl, LessonFile, LiveDoc, Profile, Role, TutorCard } from './backend';
import type { Progress } from './store';
import type { CLevel } from './custom';

const ms = (v: unknown) => (v instanceof Timestamp ? v.toMillis() : typeof v === 'number' ? v : null);

export function create(): Impl {
  const app = initializeApp(FIREBASE);
  const auth = getAuth(app);
  const db = getFirestore(app);
  let cb: (p: Profile | null) => void = () => {};

  async function roleOf(uid: string): Promise<Role> {
    if ((await getDoc(doc(db, 'admins', uid))).exists()) return 'admin';
    if ((await getDoc(doc(db, 'tutors', uid))).exists()) return 'tutor';
    return 'student';
  }
  function toProfile(uid: string, d: Record<string, unknown>, role: Role): Profile {
    const paid = d.paid as { at?: unknown; note?: string } | undefined;
    return {
      uid,
      name: String(d.name ?? ''),
      email: String(d.email ?? ''),
      role,
      tutorRequest: !!d.tutorRequest,
      createdAt: ms(d.createdAt) ?? Date.now(),
      accessUntil: ms(d.accessUntil),
      paid: paid?.at ? { at: ms(paid.at) ?? 0, note: paid.note ?? '' } : null,
      tutorUid: typeof d.tutorUid === 'string' ? d.tutorUid : null,
    };
  }
  async function load(u: User | null) {
    if (!u) return cb(null);
    const snap = await getDoc(doc(db, 'users', u.uid));
    if (!snap.exists()) {
      // signed in but the profile was not written (e.g. sign-up interrupted): write a minimal one
      await setDoc(doc(db, 'users', u.uid), { name: u.displayName || u.email?.split('@')[0] || '', email: u.email, createdAt: serverTimestamp(), tutorRequest: false });
      return load(u);
    }
    cb(toProfile(u.uid, snap.data(), await roleOf(u.uid)));
  }

  const live = (code: string) => doc(db, 'liveSessions', code);
  const toLive = (code: string, d: Record<string, unknown>): LiveDoc => ({
    code,
    tutorUid: String(d.tutorUid ?? ''),
    tutorName: String(d.tutorName ?? ''),
    route: String(d.route ?? '/'),
    meetingUrl: String(d.meetingUrl ?? ''),
    active: !!d.active,
  });

  return {
    watchAuth(f) {
      cb = f;
      onAuthStateChanged(auth, (u) => void load(u));
    },
    async signUp(name, email, password, tutor) {
      const c = await createUserWithEmailAndPassword(auth, email, password);
      await updateProfile(c.user, { displayName: name });
      await setDoc(doc(db, 'users', c.user.uid), { name, email: c.user.email, createdAt: serverTimestamp(), tutorRequest: tutor });
      await load(c.user);
    },
    async signIn(email, password) {
      await signInWithEmailAndPassword(auth, email, password);
    },
    async signOut() {
      await signOut(auth);
    },
    async resetPassword(email) {
      await sendPasswordResetEmail(auth, email);
    },
    async refresh() {
      await load(auth.currentUser);
    },
    async sendPaid(note) {
      const u = auth.currentUser!;
      await updateDoc(doc(db, 'users', u.uid), { paid: { at: serverTimestamp(), note: note.slice(0, 300) } });
      await load(u);
    },
    async listUsers() {
      const [users, tutors, admins] = await Promise.all(['users', 'tutors', 'admins'].map((c) => getDocs(collection(db, c))));
      const t = new Set(tutors.docs.map((d) => d.id));
      const a = new Set(admins.docs.map((d) => d.id));
      return users.docs.map((d) => toProfile(d.id, d.data(), a.has(d.id) ? 'admin' : t.has(d.id) ? 'tutor' : 'student'));
    },
    async setAccess(uid, until) {
      await updateDoc(doc(db, 'users', uid), { accessUntil: until ? Timestamp.fromMillis(until) : null, paid: null });
    },
    async setTutor(uid, yes) {
      if (yes) await setDoc(doc(db, 'tutors', uid), { since: serverTimestamp() });
      else await deleteDoc(doc(db, 'tutors', uid));
      await updateDoc(doc(db, 'users', uid), { tutorRequest: false });
    },
    async liveCreate(d) {
      await setDoc(live(d.code), { ...d, updatedAt: serverTimestamp() });
    },
    async liveUpdate(code, data) {
      await updateDoc(live(code), { ...data, updatedAt: serverTimestamp() });
    },
    liveWatch(code, f) {
      return onSnapshot(
        live(code),
        (s) => f(s.exists() ? toLive(code, s.data()) : null),
        () => f(null),
      );
    },
    async liveGet(code) {
      try {
        const s = await getDoc(live(code));
        return s.exists() ? toLive(code, s.data()) : null;
      } catch {
        return null;
      }
    },
    async getTutorCard(uid) {
      const s = await getDoc(doc(db, 'tutorCards', uid));
      if (!s.exists()) return null;
      const d = s.data();
      return { name: String(d.name ?? ''), telegram: String(d.telegram ?? ''), whatsapp: String(d.whatsapp ?? ''), email: String(d.email ?? '') } as TutorCard;
    },
    async setTutorCard(c) {
      await setDoc(doc(db, 'tutorCards', auth.currentUser!.uid), { name: c.name, telegram: c.telegram, whatsapp: c.whatsapp, email: c.email });
    },
    async setMyTutor(tutorUid) {
      await updateDoc(doc(db, 'users', auth.currentUser!.uid), { tutorUid });
    },
    async requestTutor() {
      await updateDoc(doc(db, 'users', auth.currentUser!.uid), { tutorRequest: true });
    },
    // map keys like "b1u01/3" are stored as "b1u01~3" (plain field names, safe everywhere)
    async loadProgress() {
      const u = auth.currentUser;
      if (!u) return null;
      return this.progressOf(u.uid);
    },
    async progressOf(uid) {
      const s = await getDoc(doc(db, 'progress', uid));
      if (!s.exists()) return null;
      const d = s.data();
      const dec = <T,>(m: unknown) => Object.fromEntries(Object.entries((m ?? {}) as Record<string, T>).map(([k, v]) => [k.replace('~', '/'), v]));
      return {
        done: dec<true>(d.done),
        steps: dec<number>(d.steps),
        hw: dec<number[]>(d.hw),
        listen: dec<number>(d.listen),
        words: dec<{ speed?: number; type?: number }>(d.words),
        texts: dec<string>(d.texts),
        last: d.last ?? undefined,
      } as Partial<Progress>;
    },
    async listLevels(all) {
      const q = all ? collection(db, 'clevels') : query(collection(db, 'clevels'), where('published', '==', true));
      const r = await getDocs(q);
      return r.docs.map((d) => {
        const x = d.data();
        let units = [];
        try {
          units = JSON.parse(String(x.data ?? '[]'));
        } catch {
          /* broken level: show it empty */
        }
        return { id: d.id, ownerUid: String(x.ownerUid ?? ''), ownerName: String(x.ownerName ?? ''), title: String(x.title ?? ''), sub: String(x.sub ?? ''), published: !!x.published, order: Number(x.order ?? 0), units } as CLevel;
      });
    },
    async saveLevel(lv) {
      const body = { ownerUid: lv.ownerUid, ownerName: lv.ownerName, title: lv.title, sub: lv.sub, published: lv.published, order: lv.order, data: JSON.stringify(lv.units), updatedAt: serverTimestamp() };
      if (lv.id) {
        await setDoc(doc(db, 'clevels', lv.id), body);
        return lv.id;
      }
      return (await addDoc(collection(db, 'clevels'), body)).id;
    },
    async deleteLevel(id) {
      await deleteDoc(doc(db, 'clevels', id));
    },
    async getOverride(unitId) {
      const s = await getDoc(doc(db, 'overrides', unitId));
      if (!s.exists()) return null;
      try {
        return JSON.parse(String(s.data().data));
      } catch {
        return null;
      }
    },
    async saveOverride(unitId, data) {
      if (!data) return deleteDoc(doc(db, 'overrides', unitId));
      await setDoc(doc(db, 'overrides', unitId), { data: JSON.stringify(data), by: auth.currentUser!.uid, updatedAt: serverTimestamp() });
    },
    // a file is split into parts of ≤700 000 base64 characters (Firestore keeps ≤1 MB per document)
    async listFiles(lesson) {
      const r = await getDocs(query(collection(db, 'mfiles'), where('lesson', '==', lesson)));
      return r.docs
        .map((d) => {
          const x = d.data();
          return { id: d.id, lesson: x.lesson, name: x.name, type: x.type, size: x.size, parts: x.parts, by: x.by, at: x.at?.toMillis?.() ?? 0 } as LessonFile;
        })
        .sort((a, b) => a.at - b.at);
    },
    async uploadFile(lesson, name, type, data, onPart) {
      const P = 700000;
      const parts = Math.max(1, Math.ceil(data.length / P));
      const ref = doc(collection(db, 'mfiles'));
      const by = auth.currentUser!.uid;
      for (let i = 0; i < parts; i++) {
        await setDoc(doc(db, 'mfiles', ref.id, 'parts', String(i)), { d: data.slice(i * P, (i + 1) * P), by });
        onPart?.(i + 1, parts);
      }
      // the file shows up only once every part is there
      await setDoc(ref, { lesson, name: name.slice(0, 200), type: type.slice(0, 120), size: Math.round((data.length * 3) / 4), parts, by, at: serverTimestamp() });
    },
    async fileData(f) {
      const ps = await Promise.all(Array.from({ length: f.parts }, (_, i) => getDoc(doc(db, 'mfiles', f.id, 'parts', String(i)))));
      return ps.map((p) => String(p.data()?.d ?? '')).join('');
    },
    async deleteFile(f) {
      await deleteDoc(doc(db, 'mfiles', f.id));
      await Promise.all(Array.from({ length: f.parts }, (_, i) => deleteDoc(doc(db, 'mfiles', f.id, 'parts', String(i))).catch(() => {})));
    },
    async saveImage(data) {
      const r = await addDoc(collection(db, 'cimages'), { ownerUid: auth.currentUser!.uid, data });
      return 'cimg:' + r.id;
    },
    async getImage(id) {
      try {
        const s = await getDoc(doc(db, 'cimages', id));
        return s.exists() ? String(s.data().data) : null;
      } catch {
        return null;
      }
    },
    async createAssignment(a) {
      await addDoc(collection(db, 'assignments'), { ...a, due: a.due ? Timestamp.fromMillis(a.due) : null, createdAt: serverTimestamp() });
    },
    async listAssignments(studentUid) {
      const r = await getDocs(query(collection(db, 'assignments'), where('studentUid', '==', studentUid)));
      return r.docs.map((d) => {
        const x = d.data();
        return { ...(x as Assignment), id: d.id, due: ms(x.due), createdAt: ms(x.createdAt) ?? Date.now() };
      });
    },
    async deleteAssignment(id) {
      await deleteDoc(doc(db, 'assignments', id));
    },
    async saveProgress(p) {
      const u = auth.currentUser;
      if (!u) return;
      const enc = <T,>(m: Record<string, T>) => Object.fromEntries(Object.entries(m).map(([k, v]) => [k.replace('/', '~'), v]));
      await setDoc(doc(db, 'progress', u.uid), {
        done: enc(p.done),
        steps: enc(p.steps),
        hw: enc(p.hw ?? {}),
        listen: enc(p.listen ?? {}),
        words: enc(p.words ?? {}),
        texts: enc(p.texts ?? {}),
        last: p.last ? { unit: p.last.unit, lesson: p.last.lesson, step: p.last.step, at: p.last.at ?? 0 } : null,
        updatedAt: serverTimestamp(),
      });
    },
  };
}
