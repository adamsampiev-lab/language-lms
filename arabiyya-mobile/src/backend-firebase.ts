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
  onSnapshot,
  serverTimestamp,
  setDoc,
  Timestamp,
  updateDoc,
} from 'firebase/firestore';
import { FIREBASE } from './firebase-config';
import type { Impl, LiveDoc, Profile, Role } from './backend';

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
  };
}
