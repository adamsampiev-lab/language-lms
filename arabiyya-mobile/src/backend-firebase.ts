// Firebase implementation of backend.ts (Auth email/password + Firestore). Loaded only when
// firebase-config.ts has an apiKey.
import { initializeApp } from 'firebase/app';
import {
  createUserWithEmailAndPassword,
  deleteUser,
  browserLocalPersistence,
  browserSessionPersistence,
  indexedDBLocalPersistence,
  initializeAuth,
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
  arrayUnion,
  arrayRemove,
  writeBatch,
} from 'firebase/firestore';
import { FIREBASE } from './firebase-config';
import { GONE, newCode as newInviteCode } from './backend';
import type { Signup } from './signup';
import type { Assignment, Bill, ClassPlan, Group, Impl, LessonAnswer, LessonFile, LessonTime, LessonVideo, LiveDoc, Message, Payment, Profile, Role, Submission, Terms, TrialRequest, TutorCard } from './backend';
import type { Progress } from './store';
import type { CLevel } from './custom';

const ms = (v: unknown) => (v instanceof Timestamp ? v.toMillis() : typeof v === 'number' ? v : null);

export function create(): Impl {
  const app = initializeApp(FIREBASE);
  // only e-mail sign-in: without the pop-up code of getAuth() (same places to keep the session)
  const auth = initializeAuth(app, { persistence: [indexedDBLocalPersistence, browserLocalPersistence, browserSessionPersistence] });
  const db = getFirestore(app);
  let cb: (p: Profile | null) => void = () => {};

  async function roleOf(uid: string): Promise<Role> {
    if ((await getDoc(doc(db, 'admins', uid))).exists()) return 'admin';
    if ((await getDoc(doc(db, 'tutors', uid))).exists()) return 'tutor';
    return 'student';
  }
  const has = async (col: string, uid: string) => (await getDoc(doc(db, col, uid)).catch(() => null))?.exists() ?? false;
  const isBoss = async (uid: string) => (await Promise.all([has('admins', uid), has('coadmins', uid)])).some(Boolean);
  function toProfile(uid: string, d: Record<string, unknown>, role: Role, co = false): Profile {
    const paid = d.paid as { at?: unknown; note?: string } | undefined;
    return {
      uid,
      name: String(d.name ?? ''),
      email: String(d.email ?? ''),
      role,
      co,
      tutorRequest: !!d.tutorRequest,
      createdAt: ms(d.createdAt) ?? Date.now(),
      accessUntil: ms(d.accessUntil),
      free: typeof d.free === 'number' ? d.free : null,
      paid: paid?.at ? { at: ms(paid.at) ?? 0, note: paid.note ?? '' } : null,
      plan: d.plan === 'self' || d.plan === 'tutor' ? d.plan : null,
      planAt: ms(d.planAt),
      payAt: ms(d.payAt),
      planLog: Array.isArray(d.planLog) ? (d.planLog as Profile['planLog']) : [],
      openTo: String(d.openTo ?? ''),
      level: typeof d.level === 'number' ? d.level : null,
      levelHow: (d.levelHow as Profile['levelHow']) ?? '',
      levelAt: ms(d.levelAt),
      startAt: String(d.startAt ?? ''),
      cutFrom: typeof d.cutFrom === 'string' ? d.cutFrom : null,
      tutorUid: typeof d.tutorUid === 'string' ? d.tutorUid : null,
      groups: Array.isArray(d.groups) ? (d.groups as string[]) : [],
      hwRequired: d.hwRequired === true,
      openLessons: Array.isArray(d.openLessons) ? d.openLessons.map(String) : [],
    };
  }
  async function load(u: User | null) {
    if (!u) return cb(null);
    const snap = await getDoc(doc(db, 'users', u.uid));
    if (!snap.exists()) {
      // deleted by the admin: the login goes too (only its owner's app can do that), the email is free again
      if (await has('deleted', u.uid)) {
        sessionStorage.setItem(GONE, '1');
        await deleteDoc(doc(db, 'progress', u.uid)).catch(() => {});
        await deleteUser(u).catch(() => signOut(auth));
        return cb(null);
      }
      // signed in but the profile was not written (e.g. sign-up interrupted): write a minimal one
      await setDoc(doc(db, 'users', u.uid), { name: u.displayName || u.email?.split('@')[0] || '', email: u.email, createdAt: serverTimestamp(), tutorRequest: false });
      return load(u);
    }
    const [r, co] = await Promise.all([roleOf(u.uid), has('coadmins', u.uid)]);
    cb(toProfile(u.uid, snap.data(), r, co && r !== 'admin'));
  }

  const toGroup = (id: string, d: Record<string, unknown>): Group => ({ id, tutorUid: String(d.tutorUid ?? ''), name: String(d.name ?? ''), invite: String(d.invite ?? ''), live: String(d.live ?? '') });
  const live = (code: string) => doc(db, 'liveSessions', code);
  const toClass = (id: string, d: Record<string, unknown>): ClassPlan => ({
    id,
    tutorUid: String(d.tutorUid ?? ''),
    tutorName: String(d.tutorName ?? ''),
    title: String(d.title ?? ''),
    members: Array.isArray(d.members) ? d.members.map(String) : [],
    groupId: String(d.groupId ?? ''),
    start: Number(d.start ?? 0),
    minutes: Number(d.minutes ?? 60),
    weekly: !!d.weekly,
    every: Number(d.every ?? (d.weekly ? 7 : 0)),
    until: Number(d.until ?? 0),
    skip: Array.isArray(d.skip) ? d.skip.map(Number) : [],
    route: String(d.route ?? ''),
    note: String(d.note ?? ''),
    live: String(d.live ?? ''),
    liveAt: Number(d.liveAt ?? 0),
  });
  const toLive = (code: string, d: Record<string, unknown>): LiveDoc => ({
    code,
    tutorUid: String(d.tutorUid ?? ''),
    tutorName: String(d.tutorName ?? ''),
    route: String(d.route ?? '/'),
    meetingUrl: String(d.meetingUrl ?? ''),
    active: !!d.active,
    groupId: String(d.groupId ?? ''),
    classId: String(d.classId ?? ''),
    title: String(d.title ?? ''),
    inv: String(d.inv ?? ''),
    startedAt: Number(d.startedAt ?? 0),
    at: ms(d.updatedAt) ?? Date.now(),
    dr: d.dr === true,
    act: (d.act as LiveDoc['act']) ?? undefined,
    sact: (d.sact as LiveDoc['act']) ?? undefined,
  });

  return {
    watchAuth(f) {
      cb = f;
      onAuthStateChanged(auth, (u) => void load(u));
    },
    async signUp(name, email, password) {
      const c = await createUserWithEmailAndPassword(auth, email, password);
      await updateProfile(c.user, { displayName: name });
      await setDoc(doc(db, 'users', c.user.uid), { name, email: c.user.email, createdAt: serverTimestamp(), tutorRequest: false });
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
    async choosePlan(plan, pay) {
      const u = auth.currentUser!;
      const now = (await getDoc(doc(db, 'users', u.uid))).data() ?? {};
      const log = Array.isArray(now.planLog) ? now.planLog : [];
      await updateDoc(doc(db, 'users', u.uid), {
        ...(now.plan !== plan ? { plan, planAt: serverTimestamp(), ...(log.length < 50 ? { planLog: [...log, { p: plan, at: Date.now() }] } : {}) } : {}),
        ...(pay ? { payAt: serverTimestamp() } : {}),
      });
      await load(u);
    },
    async confirmPayment(u, amount, until) {
      const me = auth.currentUser!;
      const b = writeBatch(db);
      b.set(doc(collection(db, 'payments')), {
        studentUid: u.uid, studentName: u.name.slice(0, 100), tutorUid: u.tutorUid ?? '', by: me.uid, byName: (me.displayName ?? me.email ?? '').slice(0, 100),
        amount, prev: u.accessUntil, until, at: serverTimestamp(), cancelled: false, cancelledName: '',
      });
      b.update(doc(db, 'users', u.uid), { accessUntil: Timestamp.fromMillis(until), payAt: null, paid: null });
      await b.commit();
    },
    async cancelPayment(p) {
      const me = auth.currentUser!;
      const b = writeBatch(db);
      b.update(doc(db, 'payments', p.id), { cancelled: true, cancelledName: (me.displayName ?? me.email ?? '').slice(0, 100) });
      // the access it opened goes back, unless it was changed after this payment
      const u = await getDoc(doc(db, 'users', p.studentUid)).catch(() => null);
      if (u?.exists() && ms(u.data().accessUntil) === p.until) b.update(u.ref, { accessUntil: p.prev ? Timestamp.fromMillis(p.prev) : null });
      await b.commit();
    },
    async listPayments(studentUid) {
      const me = auth.currentUser!.uid;
      const col = collection(db, 'payments');
      const boss = await isBoss(me);
      const cond = [...(boss || studentUid === me ? [] : [where('tutorUid', '==', me)]), ...(studentUid ? [where('studentUid', '==', studentUid)] : [])];
      const r = await getDocs(cond.length ? query(col, ...cond) : col);
      return r.docs.map((d) => ({ ...(d.data() as Payment), id: d.id, at: ms(d.data().at) ?? Date.now() })).sort((x, y) => y.at - x.at);
    },
    async getAppInfo() {
      const d = (await getDoc(doc(db, 'settings', 'app'))).data() ?? {};
      return { payDetails: String(d.payDetails ?? ''), rule: d.rule === true };
    },
    async saveAppInfo(d) {
      await setDoc(doc(db, 'settings', 'app'), d, { merge: true });
    },
    async setCoAdmin(uid, yes) {
      if (yes) await setDoc(doc(db, 'coadmins', uid), { since: serverTimestamp() });
      else await deleteDoc(doc(db, 'coadmins', uid));
    },
    async saveMyLevel(level, how) {
      await updateDoc(doc(db, 'users', auth.currentUser!.uid), { level, levelHow: how, levelAt: serverTimestamp() });
    },
    async setLevel(uid, level, startAt) {
      await updateDoc(doc(db, 'users', uid), { level, levelHow: 'set', levelAt: serverTimestamp(), startAt });
    },
    async deleteUser(uid) {
      const mine = async (name: string) => (await getDocs(query(collection(db, name), where('studentUid', '==', uid)))).docs.map((d) => d.ref);
      const plans = (await getDocs(query(collection(db, 'classes'), where('members', 'array-contains', uid)))).docs;
      // the mark comes first: from now on the profile can't be made again
      await setDoc(doc(db, 'deleted', uid), { at: serverTimestamp() });
      for (const d of plans) await updateDoc(d.ref, { members: arrayRemove(uid), updatedAt: serverTimestamp() });
      const refs = [...(await Promise.all(['assignments', 'submissions', 'messages'].map(mine))).flat(), ...['progress', 'inboxSeen', 'trialRequests'].map((c) => doc(db, c, uid))];
      await Promise.all(refs.map((r) => deleteDoc(r)));
      await deleteDoc(doc(db, 'users', uid)); // last: until then the admin can press the button again
    },
    async setOpenTo(uid, where) {
      await updateDoc(doc(db, 'users', uid), { openTo: where });
    },
    async listUsers(all) {
      // the admin sees everyone, the co-admin too when asked for all; a tutor only own students
      const me = auth.currentUser!.uid;
      if ((await roleOf(me)) !== 'admin' && !(all && (await has('coadmins', me)))) {
        const r = await getDocs(query(collection(db, 'users'), where('tutorUid', '==', me)));
        return r.docs.map((d) => toProfile(d.id, d.data(), 'student'));
      }
      const [users, ...marks] = await Promise.all(['users', 'tutors', 'admins', 'coadmins'].map((c) => getDocs(collection(db, c))));
      const [t, a, c] = marks.map((x) => new Set(x.docs.map((d) => d.id)));
      return users.docs.map((d) => toProfile(d.id, d.data(), a.has(d.id) ? 'admin' : t.has(d.id) ? 'tutor' : 'student', c.has(d.id)));
    },
    async setStudentTutor(uid, tutorUid) {
      const was = (await getDoc(doc(db, 'users', uid))).data()?.cutFrom;
      await updateDoc(doc(db, 'users', uid), { tutorUid, groups: [], ...(was ? { cutFrom: null } : {}) });
    },
    async myInvite() {
      const u = auth.currentUser!;
      const r = await getDocs(query(collection(db, 'invites'), where('tutorUid', '==', u.uid)));
      const own = r.docs.find((d) => !d.data().groupId);
      if (own) return own.id;
      const code = newInviteCode();
      const name = (await getDoc(doc(db, 'users', u.uid))).data()?.name ?? '';
      await setDoc(doc(db, 'invites', code), { tutorUid: u.uid, tutorName: name, groupId: '', groupName: '', at: serverTimestamp() });
      return code;
    },
    async newInvite() {
      const me = auth.currentUser!.uid;
      const name = String((await getDoc(doc(db, 'users', me))).data()?.name ?? '');
      const inv = (groupId: string, groupName: string) => ({ tutorUid: me, tutorName: name, groupId, groupName, at: serverTimestamp() });
      const [old, groups, students] = await Promise.all([
        getDocs(query(collection(db, 'invites'), where('tutorUid', '==', me))),
        getDocs(query(collection(db, 'groups'), where('tutorUid', '==', me))),
        getDocs(query(collection(db, 'users'), where('tutorUid', '==', me))),
      ]);
      // the groups' codes first: if the connection breaks here, nobody is disconnected yet
      for (const g of groups.docs) {
        const b = writeBatch(db);
        const c = newInviteCode();
        b.set(doc(db, 'invites', c), inv(g.id, String(g.data().name ?? '').slice(0, 80)));
        b.update(g.ref, { invite: c });
        old.docs.filter((d) => d.data().groupId === g.id).forEach((d) => b.delete(d.ref));
        await b.commit();
      }
      const code = newInviteCode();
      const first = writeBatch(db);
      first.set(doc(db, 'invites', code), inv('', ''));
      old.docs.filter((d) => !d.data().groupId).forEach((d) => first.delete(d.ref));
      // the student keeps everything; only the connection is taken off, and who it was with is noted
      students.docs.slice(0, 400).forEach((d) => first.update(d.ref, { tutorUid: null, cutFrom: me }));
      await first.commit();
      for (let i = 400; i < students.docs.length; i += 400) {
        const b = writeBatch(db);
        students.docs.slice(i, i + 400).forEach((d) => b.update(d.ref, { tutorUid: null, cutFrom: me }));
        await b.commit();
      }
      return code;
    },
    async listCut() {
      const me = auth.currentUser!.uid;
      const r = await getDocs(query(collection(db, 'users'), where('cutFrom', '==', me), where('tutorUid', '==', null)));
      return r.docs.map((d) => toProfile(d.id, d.data(), 'student'));
    },
    async getInvite(code) {
      const s = await getDoc(doc(db, 'invites', code)).catch(() => null);
      if (!s?.exists()) return null;
      const d = s.data();
      return { code, tutorUid: d.tutorUid, tutorName: d.tutorName ?? '', groupId: d.groupId ?? '', groupName: d.groupName ?? '' };
    },
    async acceptInvite(inv) {
      const u = auth.currentUser!;
      // the invitation code goes along: the rules let a student change tutor only by an invitation
      await updateDoc(doc(db, 'users', u.uid), inv.groupId ? { tutorUid: inv.tutorUid, groups: arrayUnion(inv.groupId), inviteCode: inv.code } : { tutorUid: inv.tutorUid, inviteCode: inv.code });
      await load(u);
    },
    async listGroups() {
      const me = auth.currentUser!.uid;
      const q = (await roleOf(me)) === 'admin' ? collection(db, 'groups') : query(collection(db, 'groups'), where('tutorUid', '==', me));
      const r = await getDocs(q);
      return r.docs.map((d) => toGroup(d.id, d.data())).sort((a, b) => a.name.localeCompare(b.name));
    },
    async saveGroup(g) {
      const u = auth.currentUser!;
      if (g.id) {
        await updateDoc(doc(db, 'groups', g.id), { name: g.name.slice(0, 80) });
        return g.id;
      }
      const ref = doc(collection(db, 'groups'));
      const code = newInviteCode();
      const name = (await getDoc(doc(db, 'users', u.uid))).data()?.name ?? '';
      await setDoc(ref, { tutorUid: u.uid, name: g.name.slice(0, 80), invite: code, live: '', at: serverTimestamp() });
      await setDoc(doc(db, 'invites', code), { tutorUid: u.uid, tutorName: name, groupId: ref.id, groupName: g.name.slice(0, 80), at: serverTimestamp() });
      return ref.id;
    },
    async deleteGroup(id) {
      const g = await getDoc(doc(db, 'groups', id));
      const inv = g.data()?.invite;
      await deleteDoc(doc(db, 'groups', id));
      if (inv) await deleteDoc(doc(db, 'invites', inv)).catch(() => {});
    },
    async setInGroup(uid, gid, inside) {
      await updateDoc(doc(db, 'users', uid), { groups: inside ? arrayUnion(gid) : arrayRemove(gid) });
    },
    async setGroupLive(gid, code) {
      await updateDoc(doc(db, 'groups', gid), { live: code });
    },
    watchGroups(ids, f) {
      const got = new Map<string, Group>();
      const offs = ids.map((id) =>
        onSnapshot(
          doc(db, 'groups', id),
          (s) => {
            if (s.exists()) got.set(id, toGroup(id, s.data()));
            else got.delete(id);
            f([...got.values()]);
          },
          () => {},
        ),
      );
      return () => offs.forEach((o) => o());
    },
    watchClasses(f) {
      const me = auth.currentUser?.uid;
      if (!me) {
        f([]);
        return () => {};
      }
      let off = () => {};
      let stop = false;
      roleOf(me).then((r) => {
        if (stop) return;
        const col = collection(db, 'classes');
        const q = r === 'admin' ? col : r === 'tutor' ? query(col, where('tutorUid', '==', me)) : query(col, where('members', 'array-contains', me));
        off = onSnapshot(
          q,
          (s) => f(s.docs.map((d) => toClass(d.id, d.data()))),
          () => f([]),
        );
      });
      return () => ((stop = true), off());
    },
    async sendInvite(code, studentUid) {
      const me = auth.currentUser!;
      const name = String((await getDoc(doc(db, 'users', me.uid))).data()?.name ?? me.displayName ?? '');
      await setDoc(doc(db, 'messages', `${code}_${studentUid}`), { tutorUid: me.uid, tutorName: name.slice(0, 100), studentUid, code, at: serverTimestamp(), readAt: null });
    },
    watchMessages(f, code) {
      const me = auth.currentUser?.uid;
      if (!me) return () => {};
      const col = collection(db, 'messages');
      return onSnapshot(
        code ? query(col, where('tutorUid', '==', me), where('code', '==', code)) : query(col, where('studentUid', '==', me)),
        // a mark just made here has no server time yet: null would look unread
        (s) => f(s.docs.map((d) => { const x = d.data({ serverTimestamps: 'estimate' }); return { ...(x as Message), id: d.id, at: ms(x.at) ?? Date.now(), readAt: ms(x.readAt) }; }).sort((x, y) => y.at - x.at)),
        () => f([]),
      );
    },
    async readMessage(id) {
      await updateDoc(doc(db, 'messages', id), { readAt: serverTimestamp() });
    },
    async inboxSeen() {
      return ms((await getDoc(doc(db, 'inboxSeen', auth.currentUser!.uid))).data()?.at) ?? 0;
    },
    async setInboxSeen() {
      await setDoc(doc(db, 'inboxSeen', auth.currentUser!.uid), { at: serverTimestamp() });
    },
    async saveClass(c) {
      const { id, ...data } = c;
      if (id) {
        // the running-lesson mark is not the editor's: it may have changed while the form was open
        const { live: _l, liveAt: _t, ...rest } = data;
        await updateDoc(doc(db, 'classes', id), { ...rest, updatedAt: serverTimestamp() });
        return id;
      }
      const r = await addDoc(collection(db, 'classes'), { ...data, updatedAt: serverTimestamp() });
      return r.id;
    },
    async deleteClass(id) {
      await deleteDoc(doc(db, 'classes', id));
    },
    async setClassLive(id, code, at = 0) {
      await updateDoc(doc(db, 'classes', id), { live: code, liveAt: at, updatedAt: serverTimestamp() });
    },
    async lessonVideos(unit, lesson) {
      const me = auth.currentUser?.uid;
      const col = collection(db, 'videos');
      const toV = (id: string, x: Record<string, unknown>) => ({ ...(x as unknown as LessonVideo), id, at: ms(x.at) ?? 0 });
      const qs = [query(col, where('unit', '==', unit), where('lesson', '==', lesson), where('all', '==', true))];
      if (me) {
        const r = await roleOf(me);
        if (r === 'admin') qs.splice(0, 1, query(col, where('unit', '==', unit), where('lesson', '==', lesson)));
        else {
          qs.push(query(col, where('unit', '==', unit), where('lesson', '==', lesson), where('tutorUid', '==', me)));
          const u = await getDoc(doc(db, 'users', me));
          const tu = String(u.data()?.tutorUid ?? '');
          if (tu) qs.push(query(col, where('unit', '==', unit), where('lesson', '==', lesson), where('tutorUid', '==', tu)));
        }
      }
      const seen = new Map<string, LessonVideo>();
      for (const q of qs) {
        const r = await getDocs(q).catch(() => null);
        r?.docs.forEach((d) => seen.set(d.id, toV(d.id, d.data())));
      }
      return [...seen.values()].sort((a, b) => a.at - b.at);
    },
    async getVideo(id) {
      try {
        const d = await getDoc(doc(db, 'videos', id));
        return d.exists() ? ({ ...(d.data() as LessonVideo), id: d.id, at: ms(d.data().at) ?? 0 }) : null;
      } catch {
        return null;
      }
    },
    async saveVideo(v) {
      const { id, ...data } = v;
      if (id) {
        await updateDoc(doc(db, 'videos', id), { ...data });
        return id;
      }
      return (await addDoc(collection(db, 'videos'), { ...data, at: serverTimestamp() })).id;
    },
    async deleteVideo(v) {
      await deleteDoc(doc(db, 'videos', v.id));
      if (v.path) {
        const st = await import('firebase/storage');
        await st.deleteObject(st.ref(st.getStorage(app), v.path)).catch(() => {});
      }
    },
    async deleteVideoFile(path) {
      const st = await import('firebase/storage');
      await st.deleteObject(st.ref(st.getStorage(app), path)).catch(() => {});
    },
    async uploadVideo(file, onProgress) {
      const st = await import('firebase/storage');
      const me = auth.currentUser!.uid;
      const ext = (file.name.match(/\.(\w{2,5})$/)?.[1] ?? 'mp4').toLowerCase();
      const path = `videos/${me}/${Date.now().toString(36)}${Math.random().toString(36).slice(2, 6)}.${ext}`;
      const r = st.ref(st.getStorage(app), path);
      const task = st.uploadBytesResumable(r, file, { contentType: file.type || 'video/mp4' });
      await new Promise<void>((ok, no) => task.on('state_changed', (s) => onProgress(Math.round((s.bytesTransferred / s.totalBytes) * 100)), no, () => ok()));
      return { url: await st.getDownloadURL(r), path };
    },
    async sendSubmission(x) {
      await addDoc(collection(db, 'submissions'), { ...x, at: serverTimestamp(), status: 'new', comment: '', grade: '', checkedAt: null });
    },
    async submissionsOf(studentUid) {
      const me = auth.currentUser!.uid;
      const q = (await isBoss(me))
        ? query(collection(db, 'submissions'), where('studentUid', '==', studentUid))
        : query(collection(db, 'submissions'), where('studentUid', '==', studentUid), where('tutorUid', '==', me));
      const r = await getDocs(q);
      return r.docs
        .map((d) => {
          const x = d.data();
          return { ...(x as Submission), id: d.id, at: ms(x.at) ?? Date.now(), checkedAt: ms(x.checkedAt) } as Submission;
        })
        .sort((a, b) => b.at - a.at);
    },
    async listSubmissions(asTutor, onlyNew) {
      const me = auth.currentUser!.uid;
      const r = await getDocs(query(collection(db, 'submissions'), where(asTutor ? 'tutorUid' : 'studentUid', '==', me), ...(onlyNew ? [where('status', '==', 'new')] : [])));
      return r.docs
        .map((d) => {
          const x = d.data();
          return { ...(x as Submission), id: d.id, at: ms(x.at) ?? Date.now(), checkedAt: ms(x.checkedAt) } as Submission;
        })
        .sort((a, b) => b.at - a.at);
    },
    async checkSubmission(id, comment, grade) {
      await updateDoc(doc(db, 'submissions', id), { status: 'checked', comment: comment.slice(0, 2000), grade: grade.slice(0, 20), checkedAt: serverTimestamp() });
    },
    async setAccess(uid, until) {
      await updateDoc(doc(db, 'users', uid), { accessUntil: until ? Timestamp.fromMillis(until) : null, paid: null, payAt: null });
    },
    async setFree(uid, until) {
      await updateDoc(doc(db, 'users', uid), { free: until, accessUntil: Timestamp.fromMillis(until), paid: null, payAt: null });
    },
    async setHwRequired(uid, on) {
      await updateDoc(doc(db, 'users', uid), { hwRequired: on });
    },
    async openLesson(uid, where, open) {
      await updateDoc(doc(db, 'users', uid), { openLessons: open ? arrayUnion(where) : arrayRemove(where) });
    },
    async setTutor(uid, yes) {
      if (yes) await setDoc(doc(db, 'tutors', uid), { since: serverTimestamp() });
      else {
        await deleteDoc(doc(db, 'tutors', uid));
        await deleteDoc(doc(db, 'coadmins', uid)).catch(() => {});
      }
      await updateDoc(doc(db, 'users', uid), { tutorRequest: false });
    },
    async liveCreate({ at: _at, ...d }) {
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
    async liveHere(code, on, name) {
      const u = auth.currentUser;
      if (u) await setDoc(doc(live(code), 'who', u.uid), { name: name.slice(0, 100), on, at: serverTimestamp() });
    },
    liveWatchWho(code, f) {
      return onSnapshot(
        collection(live(code), 'who'),
        (s) => f(s.docs.map((d) => ({ uid: d.id, name: String(d.data().name ?? ''), on: !!d.data().on, n: ms(d.data().at) ?? 0 }))),
        () => {},
      );
    },
    async hostBeat(code) {
      await setDoc(doc(live(code), 'host', auth.currentUser!.uid), { at: serverTimestamp() });
    },
    watchHost(code, f) {
      let off = () => {};
      let stop = false;
      getDoc(live(code)).then((d) => {
        const t = String(d.data()?.tutorUid ?? '');
        if (!stop && t) off = onSnapshot(doc(live(code), 'host', t), (s) => f(ms(s.data()?.at) ?? 0), () => {});
      }, () => {});
      return () => ((stop = true), off());
    },
    async timeStart(code, tutorUid, tutorName, name) {
      const u = auth.currentUser!;
      const ref = doc(db, 'lessonTime', `${code}_${u.uid}`);
      // "own times" as a query: reading a record that is not there yet would be refused
      const was = (await getDocs(query(collection(db, 'lessonTime'), where('studentUid', '==', u.uid), where('code', '==', code)))).docs[0]?.data();
      if (!was) {
        await setDoc(ref, { code, tutorUid, tutorName: tutorName.slice(0, 100), studentUid: u.uid, studentName: name.slice(0, 100), from: serverTimestamp(), at: serverTimestamp(), sec: 0 });
        return 0;
      }
      // the page was opened again (phones drop it under the call app): a short pause belongs to the lesson
      await updateDoc(ref, { at: serverTimestamp() });
      const gap = ((ms((await getDoc(ref)).data()?.at) ?? 0) - (ms(was.at) ?? 0)) / 1000;
      return Number(was.sec) + (gap > 0 && gap <= 900 ? gap : 0);
    },
    async timeBeat(code, sec) {
      await updateDoc(doc(db, 'lessonTime', `${code}_${auth.currentUser!.uid}`), { sec, at: serverTimestamp() });
    },
    async lessonTimes() {
      const me = auth.currentUser!.uid;
      const col = collection(db, 'lessonTime');
      const r = await roleOf(me);
      const s = await getDocs(r === 'admin' ? col : query(col, where(r === 'tutor' ? 'tutorUid' : 'studentUid', '==', me)));
      return s.docs.map((d) => ({ ...(d.data() as LessonTime), from: ms(d.data().from) ?? Date.now(), at: ms(d.data().at) ?? Date.now() }));
    },
    async lessonAnswers() {
      const me = auth.currentUser!.uid;
      const col = collection(db, 'lessonAnswers');
      const s = await getDocs((await has('admins', me)) ? col : query(col, where('studentUid', '==', me)));
      return s.docs.map((d) => ({ ...(d.data() as LessonAnswer), id: d.id }));
    },
    async answerLesson({ id, ...x }) {
      const u = auth.currentUser!;
      const name = String((await getDoc(doc(db, 'users', u.uid))).data()?.name ?? '');
      await setDoc(doc(db, 'lessonAnswers', id), { ...x, studentUid: u.uid, studentName: name.slice(0, 100), at: serverTimestamp() });
    },
    isAdminUid: (uid) => has('admins', uid),
    async listTerms() {
      const me = auth.currentUser!.uid;
      const log = (d: Record<string, unknown> | undefined) => (Array.isArray(d?.log) ? (d.log as Terms[]) : []);
      if (await has('admins', me)) return Object.fromEntries((await getDocs(collection(db, 'tutorTerms'))).docs.map((d) => [d.id, log(d.data())]));
      return { [me]: log((await getDoc(doc(db, 'tutorTerms', me))).data()) };
    },
    async saveTerms(uid, log) {
      await setDoc(doc(db, 'tutorTerms', uid), { log });
    },
    async listBills() {
      const me = auth.currentUser!.uid;
      const col = collection(db, 'tutorBills');
      const s = await getDocs((await has('admins', me)) ? col : query(col, where('tutorUid', '==', me)));
      return s.docs.map((d) => d.data() as Bill);
    },
    async setBill(tutorUid, month, amount) {
      await setDoc(doc(db, 'tutorBills', `${tutorUid}_${month}`), { tutorUid, month, amount, at: serverTimestamp() });
    },
    async sendTrial(contact, when) {
      const u = auth.currentUser!;
      const name = String((await getDoc(doc(db, 'users', u.uid))).data()?.name ?? '');
      await setDoc(doc(db, 'trialRequests', u.uid), { uid: u.uid, name: name.slice(0, 100), contact, when, at: serverTimestamp(), done: false });
    },
    async myTrial() {
      const d = (await getDoc(doc(db, 'trialRequests', auth.currentUser!.uid))).data();
      return d ? { ...(d as TrialRequest), at: ms(d.at) ?? Date.now() } : null;
    },
    async listTrials() {
      const s = await getDocs(collection(db, 'trialRequests'));
      return s.docs.map((d) => ({ ...(d.data() as TrialRequest), uid: d.id, at: ms(d.data().at) ?? Date.now() })).sort((x, y) => y.at - x.at);
    },
    async setTrialDone(uid, done) {
      await updateDoc(doc(db, 'trialRequests', uid), { done });
    },
    async getSignupPage(uid) {
      const d = (await getDoc(doc(db, 'signupPages', uid))).data();
      return d ? { tutorUid: uid, tutorName: String(d.tutorName ?? ''), on: !!d.on, open: d.open ?? [], busy: d.busy ?? [] } : null;
    },
    async saveSignupPage(p) {
      const u = auth.currentUser!;
      const name = String((await getDoc(doc(db, 'users', u.uid))).data()?.name ?? '');
      await setDoc(doc(db, 'signupPages', u.uid), { tutorUid: u.uid, tutorName: name.slice(0, 100), on: p.on, open: p.open, busy: p.busy, at: serverTimestamp() });
    },
    async sendSignup(tutorUid, people) {
      const w = writeBatch(db);
      for (const p of people) w.set(doc(collection(db, 'signups')), { ...p, tutorUid, at: serverTimestamp(), start: '', paid: false, solo: false, gid: '', gslots: [] });
      await w.commit();
    },
    watchSignups(f) {
      return onSnapshot(
        query(collection(db, 'signups'), where('tutorUid', '==', auth.currentUser!.uid)),
        (s) => f(s.docs.map((d) => ({ ...(d.data() as Signup), id: d.id, at: ms(d.data().at) ?? Date.now() })).sort((x, y) => y.at - x.at || x.name.localeCompare(y.name))),
        () => f([]),
      );
    },
    async markSignups(ids, m) {
      const w = writeBatch(db);
      for (const id of ids) w.update(doc(db, 'signups', id), { ...m });
      await w.commit();
    },
    async deleteSignup(id) {
      await deleteDoc(doc(db, 'signups', id));
    },
    async getTutorCard(uid) {
      const s = await getDoc(doc(db, 'tutorCards', uid));
      if (!s.exists()) return null;
      const d = s.data();
      return { name: String(d.name ?? ''), telegram: String(d.telegram ?? ''), whatsapp: String(d.whatsapp ?? ''), email: String(d.email ?? ''), room: String(d.room ?? '') } as TutorCard;
    },
    async setTutorCard(c) {
      await setDoc(doc(db, 'tutorCards', auth.currentUser!.uid), { name: c.name, telegram: c.telegram, whatsapp: c.whatsapp, email: c.email, room: c.room ?? '' });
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
        solved: dec<string[]>(d.solved),
        last: d.last ?? undefined,
      } as Partial<Progress>;
    },
    async listLevels(p) {
      if (!p) return [];
      const col = collection(db, 'clevels');
      const pub = where('published', '==', true);
      // the rules give a tutor own levels and the common ones, a student the published ones of own tutor
      const docs =
        p.role === 'admin'
          ? (await getDocs(col)).docs
          : [
              ...(p.role === 'tutor' ? (await getDocs(query(col, where('ownerUid', '==', p.uid)))).docs : []),
              ...(await getDocs(query(col, pub, where('common', '==', true))).then((r) => r.docs, () => [])),
              ...(p.tutorUid ? await getDocs(query(col, pub, where('ownerUid', '==', p.tutorUid))).then((r) => r.docs, () => []) : []),
            ];
      const seen = new Set<string>();
      return docs.filter((d) => !seen.has(d.id) && !!seen.add(d.id)).map((d) => {
        const x = d.data();
        let units = [];
        try {
          units = JSON.parse(String(x.data ?? '[]'));
        } catch {
          /* broken level: show it empty */
        }
        return { id: d.id, ownerUid: String(x.ownerUid ?? ''), ownerName: String(x.ownerName ?? ''), title: String(x.title ?? ''), sub: String(x.sub ?? ''), published: !!x.published, common: !!x.common, order: Number(x.order ?? 0), units } as CLevel;
      }).filter((l) => p.role !== 'tutor' || l.ownerUid === p.uid || (l.common && l.published));
    },
    async saveLevel(lv) {
      const body = { ownerUid: lv.ownerUid, ownerName: lv.ownerName, title: lv.title, sub: lv.sub, published: lv.published, common: !!lv.common, order: lv.order, data: JSON.stringify(lv.units), updatedAt: serverTimestamp() };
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
          return { id: d.id, lesson: x.lesson, name: x.name, type: x.type, size: x.size, parts: x.parts, by: x.by, common: !!x.common, at: x.at?.toMillis?.() ?? 0 } as LessonFile;
        })
        .sort((a, b) => a.at - b.at);
    },
    async uploadFile(lesson, name, type, data, onPart, common) {
      const P = 700000;
      const parts = Math.max(1, Math.ceil(data.length / P));
      const ref = doc(collection(db, 'mfiles'));
      const by = auth.currentUser!.uid;
      for (let i = 0; i < parts; i++) {
        await setDoc(doc(db, 'mfiles', ref.id, 'parts', String(i)), { d: data.slice(i * P, (i + 1) * P), by });
        onPart?.(i + 1, parts);
      }
      // the file shows up only once every part is there
      await setDoc(ref, { lesson, name: name.slice(0, 200), type: type.slice(0, 120), size: Math.round((data.length * 3) / 4), parts, by, ...(common ? { common: true } : {}), at: serverTimestamp() });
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
      // a tutor may read only the tasks he gave (the rules check the query, not each document)
      const me = auth.currentUser!.uid;
      const base = query(collection(db, 'assignments'), where('studentUid', '==', studentUid));
      const own = studentUid === me || (await isBoss(me));
      const r = await getDocs(own ? base : query(base, where('tutorUid', '==', me)));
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
        solved: enc(p.solved ?? {}),
        last: p.last ? { unit: p.last.unit, lesson: p.last.lesson, step: p.last.step, at: p.last.at ?? 0 } : null,
        updatedAt: serverTimestamp(),
      });
    },
  };
}
