// Plans, payments, the co-admin and the access rule (2026-12-25).
import { initializeTestEnvironment, assertSucceeds, assertFails } from '@firebase/rules-unit-testing';
import { readFileSync } from 'fs';
import { arrayUnion, collection, deleteDoc, doc, getDoc, getDocs, query, serverTimestamp, setDoc, Timestamp, updateDoc, where, writeBatch } from 'firebase/firestore';
const env = await initializeTestEnvironment({ projectId: 'sharh-pay', firestore: { rules: readFileSync('firestore.rules', 'utf8'), host: '127.0.0.1', port: 8085 } });
const NOW = Timestamp.now();
const OLD = Timestamp.fromMillis(Date.now() - 30 * 864e5);
const admin = (f) => env.withSecurityRulesDisabled((c) => f(c.firestore()));
await admin(async (d) => {
  await setDoc(doc(d, 'admins/ADM'), {});
  for (const t of ['T1', 'T2', 'CO']) await setDoc(doc(d, 'tutors/' + t), {});
  await setDoc(doc(d, 'coadmins/CO'), {});
  for (const [u, t] of [['ADM', null], ['T1', null], ['T2', null], ['CO', null], ['S1', 'T1'], ['S2', 'T2'], ['S3', null], ['NEW', null]])
    await setDoc(doc(d, 'users/' + u), { name: u, email: u.toLowerCase() + '@x.ru', createdAt: u === 'NEW' ? NOW : OLD, tutorRequest: false, tutorUid: t });
  for (const n of [5, 6]) {
    await setDoc(doc(d, 'mfiles/U1L' + n), { lesson: 'b1u01~' + n, by: 'ADM', common: true });
    await setDoc(doc(d, 'mfiles/U1L' + n + '/parts/0'), { d: 'A', by: 'ADM' });
    await setDoc(doc(d, 'videos/U1V' + n), { unit: 'b1u01', lesson: n, all: true, tutorUid: 'ADM' });
  }
  for (const n of [2, 3]) {
    await setDoc(doc(d, 'mfiles/U3L' + n), { lesson: 'b1u03~' + n, by: 'ADM', common: true });
    await setDoc(doc(d, 'mfiles/U3L' + n + '/parts/0'), { d: 'A', by: 'ADM' });
    await setDoc(doc(d, 'videos/U3V' + n), { unit: 'b1u03', lesson: n, all: true, tutorUid: 'ADM' });
  }
  await setDoc(doc(d, 'progress/S2'), { done: {} });
  await setDoc(doc(d, 'submissions/W2'), { tutorUid: 'T2', studentUid: 'S2', status: 'new' });
  await setDoc(doc(d, 'assignments/A2'), { tutorUid: 'T2', studentUid: 'S2' });
});
const as = (u) => env.authenticatedContext(u, { email: u.toLowerCase() + '@x.ru' }).firestore();
const [ADM, T1, T2, CO, S1, S2, S3, NEW] = ['ADM', 'T1', 'T2', 'CO', 'S1', 'S2', 'S3', 'NEW'].map(as);
const ANON = env.unauthenticatedContext().firestore();
let bad = 0;
let n = 0;
const say = (good, name, why = '') => (n++, good || bad++, console.log(`${good ? 'OK  ' : 'FAIL'} ${name}${why}`));
const ok = (name, p) => assertSucceeds(p).then(() => say(true, name), (e) => say(false, name, ' — blocked: ' + e.message.slice(0, 120)));
const no = (name, p) => assertFails(p).then(() => say(true, name), () => say(false, name, ' — ALLOWED (hole)'));
const u = (d, id) => doc(d, 'users/' + id);

// the plan
const choose = (plan, log) => ({ plan, planAt: serverTimestamp(), payAt: serverTimestamp(), planLog: log });
await ok('student chooses a plan and presses Pay', updateDoc(u(S1, 'S1'), choose('self', [{ p: 'self', at: 1 }])));
await ok('student changes the plan, the history grows', updateDoc(u(S1, 'S1'), choose('tutor', [{ p: 'self', at: 1 }, { p: 'tutor', at: 2 }])));
await no('student rewrites the plan history', updateDoc(u(S1, 'S1'), { planLog: [{ p: 'tutor', at: 1 }, { p: 'tutor', at: 2 }, { p: 'self', at: 3 }] }));
await no('student empties the plan history', updateDoc(u(S1, 'S1'), { planLog: [] }));
await no('student backdates Pay', updateDoc(u(S1, 'S1'), { payAt: OLD }));
await no('student invents a plan', updateDoc(u(S1, 'S1'), { plan: 'free' }));
await no('student opens the access along with the plan', updateDoc(u(S1, 'S1'), { ...choose('self', arrayUnion({ p: 'self', at: 3 })), accessUntil: NOW }));
await no('student moves the boundary', updateDoc(u(S1, 'S1'), { openTo: 'b1u16/9' }));
await no("student changes another student's plan", updateDoc(u(S1, 'S2'), { plan: 'self' }));

// payments
const pay = (d, by, st, tutorUid, x = {}) => {
  const b = writeBatch(d);
  const until = Date.now() + 30 * 864e5;
  b.set(doc(d, 'payments/' + (x.id ?? by + st)), { studentUid: st, studentName: st, tutorUid, by, byName: by, amount: 450, prev: null, until, at: serverTimestamp(), cancelled: false, cancelledName: '', ...x.data });
  b.update(u(d, st), { accessUntil: Timestamp.fromMillis(until), payAt: null, paid: null });
  return b.commit();
};
await no('student records a payment', setDoc(doc(S1, 'payments/X'), { studentUid: 'S1', studentName: '', tutorUid: 'T1', by: 'S1', byName: '', amount: 1, prev: null, until: 1, at: serverTimestamp(), cancelled: false, cancelledName: '' }));
await ok('tutor confirms own student', pay(T1, 'T1', 'S1', 'T1'));
await no("tutor confirms another tutor's student", pay(T1, 'T1', 'S2', 'T2'));
await no('tutor signs a payment with another name', pay(T1, 'T1', 'S1', 'T1', { id: 'Y', data: { by: 'T2' } }));
await no('tutor hides whose student it is', pay(T1, 'T1', 'S1', 'T2', { id: 'Z' }));
await no('negative amount', pay(T1, 'T1', 'S1', 'T1', { id: 'N', data: { amount: -5 } }));
await ok('co-admin confirms a student without a tutor', pay(CO, 'CO', 'S3', ''));
await ok('admin confirms any student', pay(ADM, 'ADM', 'S2', 'T2'));
await ok('student reads own payments', getDocs(query(collection(S1, 'payments'), where('studentUid', '==', 'S1'))));
await no("student reads another's payment", getDoc(doc(S1, 'payments/ADMS2')));
await no('student lists all payments', getDocs(collection(S1, 'payments')));
await ok("tutor lists own students' payments", getDocs(query(collection(T1, 'payments'), where('tutorUid', '==', 'T1'), where('studentUid', '==', 'S1'))));
await no('tutor lists all payments', getDocs(collection(T1, 'payments')));
await ok('co-admin lists all payments', getDocs(collection(CO, 'payments')));
await no('tutor changes the amount', updateDoc(doc(T1, 'payments/T1S1'), { amount: 1 }));
await no('tutor deletes a payment', deleteDoc(doc(T1, 'payments/T1S1')));
await no('admin deletes a payment', deleteDoc(doc(ADM, 'payments/T1S1')));
await no("tutor cancels another tutor's payment", updateDoc(doc(T1, 'payments/ADMS2'), { cancelled: true, cancelledName: 'T1' }));
await ok('tutor cancels a payment with a mark', updateDoc(doc(T1, 'payments/T1S1'), { cancelled: true, cancelledName: 'T1' }));
await no('a cancelled payment comes back', updateDoc(doc(T1, 'payments/T1S1'), { cancelled: false }));

// the co-admin
await ok('co-admin lists users', getDocs(collection(CO, 'users')));
for (const c of ['tutors', 'admins', 'coadmins']) await ok('co-admin lists ' + c, getDocs(collection(CO, c)));
await ok('co-admin reads a progress', getDoc(doc(CO, 'progress/S2')));
await ok('co-admin reads works', getDocs(query(collection(CO, 'submissions'), where('studentUid', '==', 'S2'))));
await ok('co-admin reads given homework', getDocs(query(collection(CO, 'assignments'), where('studentUid', '==', 'S2'))));
await ok('co-admin moves a student and the boundary', updateDoc(u(CO, 'S2'), { tutorUid: 'T1', groups: [], openTo: 'b1u02/1' }));
await updateDoc(u(ADM, 'S2'), { tutorUid: 'T2' });
await no('co-admin renames a student', updateDoc(u(CO, 'S2'), { name: 'x' }));
await no('co-admin deletes a user', deleteDoc(u(CO, 'S2')));
await no('co-admin makes a tutor', setDoc(doc(CO, 'tutors/S3'), {}));
await no('co-admin removes a tutor', deleteDoc(doc(CO, 'tutors/T1')));
await no('co-admin makes an admin', setDoc(doc(CO, 'admins/CO'), {}));
await no('co-admin removes the owner', deleteDoc(doc(CO, 'admins/ADM')));
await no('co-admin makes a co-admin', setDoc(doc(CO, 'coadmins/T1'), {}));
await no('tutor makes self a co-admin', setDoc(doc(T1, 'coadmins/T1'), {}));
await no('student makes self a co-admin', setDoc(doc(S1, 'coadmins/S1'), {}));
await no('tutor lists co-admins', getDocs(collection(T1, 'coadmins')));
await ok('admin makes a co-admin', setDoc(doc(ADM, 'coadmins/T2'), {}));
await ok('admin removes a co-admin', deleteDoc(doc(ADM, 'coadmins/T2')));

// settings
await ok('anyone reads the settings', getDoc(doc(ANON, 'settings/app')));
for (const [who, d] of [['student', S1], ['tutor', T1], ['co-admin', CO]]) await no(who + ' changes the settings', setDoc(doc(d, 'settings/app'), { rule: true }));

// the boundary and the rule. S1: trial over, payment cancelled below, tutor T1
await admin((d) => updateDoc(u(d, 'S1'), { accessUntil: null }));
const file = (d, id) => getDoc(doc(d, 'mfiles/' + id + '/parts/0'));
const vids = (d, unit, lesson) => getDocs(query(collection(d, 'videos'), where('unit', '==', unit), where('lesson', '==', lesson), where('all', '==', true)));
await ok('rule off: a guest opens lesson 6 of unit 1', file(ANON, 'U1L6'));
await ok('rule off: guest videos of lesson 6', vids(ANON, 'b1u01', 6));
await no('unit 3 without access', file(S1, 'U3L2'));
await no('tutor writes a broken boundary', updateDoc(u(T1, 'S1'), { openTo: 'all' }));
await no("tutor moves another tutor's student", updateDoc(u(T1, 'S2'), { openTo: 'b1u03/2' }));
await ok('tutor sets the boundary', updateDoc(u(T1, 'S1'), { openTo: 'b1u03/2' }));
await ok('admin switches the rule on', setDoc(doc(ADM, 'settings/app'), { rule: true }, { merge: true }));
await ok('rule on: a guest opens lesson 5', file(ANON, 'U1L5'));
await ok('rule on: guest videos of lesson 5', vids(ANON, 'b1u01', 5));
await no('rule on: a guest opens lesson 6', file(ANON, 'U1L6'));
await no('rule on: guest videos of lesson 6', vids(ANON, 'b1u01', 6));
await ok('up to the boundary: file', file(S1, 'U3L2'));
await ok('up to the boundary: videos', vids(S1, 'b1u03', 2));
await no('past the boundary: file', file(S1, 'U3L3'));
await no('past the boundary: videos', vids(S1, 'b1u03', 3));
await ok('first 7 days: everything', file(NEW, 'U3L3'));
await ok('paid: everything', file(S3, 'U3L3'));
await ok('tutor: everything', file(T1, 'U3L3'));

console.log(`pay: ${n - bad} of ${n} OK`);
await env.cleanup();
process.exit(bad ? 1 : 0);
