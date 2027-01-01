// The student's inbox: invitations to lessons, the "last opened" mark, free access (2026-12-30).
import { initializeTestEnvironment, assertSucceeds, assertFails } from '@firebase/rules-unit-testing';
import { readFileSync } from 'fs';
import { collection, deleteDoc, doc, getDoc, getDocs, query, serverTimestamp, setDoc, Timestamp, updateDoc, where } from 'firebase/firestore';
const env = await initializeTestEnvironment({ projectId: 'sharh-inbox', firestore: { rules: readFileSync('firestore.rules', 'utf8'), host: '127.0.0.1', port: 8085 } });
await env.withSecurityRulesDisabled(async (c) => {
  const d = c.firestore();
  await setDoc(doc(d, 'admins/ADM'), {});
  for (const t of ['T1', 'T2', 'CO']) await setDoc(doc(d, 'tutors/' + t), {});
  await setDoc(doc(d, 'coadmins/CO'), {});
  for (const [u, t] of [['ADM', null], ['T1', null], ['T2', null], ['CO', null], ['S1', 'T1'], ['S2', 'T2'], ['S3', null], ['S4', 'ADM']])
    await setDoc(doc(d, 'users/' + u), { name: u, email: u.toLowerCase() + '@x.ru', createdAt: Timestamp.now(), tutorRequest: false, tutorUid: t });
  for (const [c, t] of [['LESSN1', 'T1'], ['LESSN2', 'T2'], ['LESSNA', 'ADM']]) await setDoc(doc(d, 'liveSessions/' + c), { tutorUid: t, active: true });
});
const as = (u) => env.authenticatedContext(u, { email: u.toLowerCase() + '@x.ru' }).firestore();
const [ADM, T1, T2, CO, S1, S2] = ['ADM', 'T1', 'T2', 'CO', 'S1', 'S2'].map(as);
const ANON = env.unauthenticatedContext().firestore();
let bad = 0, n = 0;
const say = (good, name, why = '') => (n++, good || bad++, console.log(`${good ? 'OK  ' : 'FAIL'} ${name}${why}`));
const ok = (name, p) => assertSucceeds(p).then(() => say(true, name), (e) => say(false, name, ' — blocked: ' + e.message.slice(0, 160)));
const no = (name, p) => assertFails(p).then(() => say(true, name), () => say(false, name, ' — ALLOWED (hole)'));
const msg = (d, by, st, code, x = {}, id = `${code}_${st}`) => setDoc(doc(d, 'messages/' + id), { tutorUid: by, tutorName: by, studentUid: st, code, at: serverTimestamp(), readAt: null, ...x });

await ok('tutor invites own student', msg(T1, 'T1', 'S1', 'LESSN1'));
await ok('admin invites own student', msg(ADM, 'ADM', 'S4', 'LESSNA'));
await no("tutor invites another tutor's student", msg(T1, 'T1', 'S2', 'LESSN1'));
await no('tutor invites a student without a tutor', msg(T1, 'T1', 'S3', 'LESSN1'));
await no("tutor sends another tutor's lesson", msg(T1, 'T1', 'S1', 'LESSN2'));
await no('tutor sends a lesson that does not exist', msg(T1, 'T1', 'S1', 'NOPE11'));
await no('tutor signs as another tutor', msg(T1, 'T2', 'S1', 'LESSN1', {}, 'LESSN1_S1'));
await no('message under another id', msg(T1, 'T1', 'S1', 'LESSN1', {}, 'free'));
await no('message with an extra field', msg(T1, 'T1', 'S1', 'LESSN1', { url: 'https://x' }));
await no('message marked read by the sender', msg(T1, 'T1', 'S1', 'LESSN1', { readAt: serverTimestamp() }));
await no('message with an own date', msg(T1, 'T1', 'S1', 'LESSN1', { at: Timestamp.fromMillis(1) }));
await no('student writes to a student', msg(S1, 'S1', 'S2', 'LESSN1'));
await no('student writes to self', msg(S1, 'S1', 'S1', 'LESSN1'));
await no('anon writes', msg(ANON, 'T1', 'S1', 'LESSN1'));
await ok('student lists own inbox', getDocs(query(collection(S1, 'messages'), where('studentUid', '==', 'S1'))));
await ok('tutor lists what was sent for the lesson', getDocs(query(collection(T1, 'messages'), where('tutorUid', '==', 'T1'), where('code', '==', 'LESSN1'))));
await no('student reads another inbox', getDocs(query(collection(S2, 'messages'), where('studentUid', '==', 'S1'))));
await no("another tutor reads the message", getDoc(doc(T2, 'messages/LESSN1_S1')));
await no('student lists all messages', getDocs(collection(S1, 'messages')));
await no('anon reads a message', getDoc(doc(ANON, 'messages/LESSN1_S1')));
await no('student changes the code', updateDoc(doc(S1, 'messages/LESSN1_S1'), { code: 'LESSN2' }));
await no('student marks read with an own date', updateDoc(doc(S1, 'messages/LESSN1_S1'), { readAt: Timestamp.fromMillis(1) }));
await no('another student marks it read', updateDoc(doc(S2, 'messages/LESSN1_S1'), { readAt: serverTimestamp() }));
await ok('student marks it read', updateDoc(doc(S1, 'messages/LESSN1_S1'), { readAt: serverTimestamp() }));
await ok('tutor sends it once more', msg(T1, 'T1', 'S1', 'LESSN1'));
await no('student deletes a message', deleteDoc(doc(S1, 'messages/LESSN1_S1')));
await ok('student notes when the inbox was opened', setDoc(doc(S1, 'inboxSeen/S1'), { at: serverTimestamp() }));
await ok('student reads the note', getDoc(doc(S1, 'inboxSeen/S1')));
await no('student writes the note of another', setDoc(doc(S1, 'inboxSeen/S2'), { at: serverTimestamp() }));
await no('tutor reads the note', getDoc(doc(T1, 'inboxSeen/S1')));
await no('note with an own date', setDoc(doc(S1, 'inboxSeen/S1'), { at: Timestamp.fromMillis(1) }));

// free access: only the admin
const FREE = { free: 4102444800000, accessUntil: Timestamp.fromMillis(4102444800000), paid: null, payAt: null };
await no('student gives free access to self', updateDoc(doc(S1, 'users/S1'), FREE));
await no('tutor gives free access', updateDoc(doc(T1, 'users/S1'), FREE));
await no('co-admin gives free access', updateDoc(doc(CO, 'users/S1'), FREE));
await ok('admin gives free access', updateDoc(doc(ADM, 'users/S1'), FREE));
console.log(`\n${n - bad}/${n} passed`);
await env.cleanup();
process.exit(bad ? 1 : 0);
