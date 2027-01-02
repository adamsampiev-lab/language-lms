// «Запись на обучение»: anyone sends a request by the link, only that tutor and the admin read it (2027-01-02).
import { initializeTestEnvironment, assertSucceeds, assertFails } from '@firebase/rules-unit-testing';
import { readFileSync } from 'fs';
import { collection, query, where, writeBatch, deleteDoc, doc, getDoc, getDocs, serverTimestamp, setDoc, Timestamp, updateDoc } from 'firebase/firestore';
const env = await initializeTestEnvironment({ projectId: 'yusr-signup', firestore: { rules: readFileSync('firestore.rules', 'utf8'), host: '127.0.0.1', port: 8085 } });
await env.withSecurityRulesDisabled(async (c) => {
  const d = c.firestore();
  await setDoc(doc(d, 'admins/ADM'), {});
  for (const t of ['T1', 'CO']) await setDoc(doc(d, 'tutors/' + t), {});
  await setDoc(doc(d, 'coadmins/CO'), {});
});
const as = (u) => env.authenticatedContext(u).firestore();
const [ADM, T1, CO, S1, S2] = ['ADM', 'T1', 'CO', 'S1', 'S2'].map(as);
const ANON = env.unauthenticatedContext().firestore();
let bad = 0, n = 0;
const say = (good, name, why = '') => (n++, good || bad++, console.log(`${good ? 'OK  ' : 'FAIL'} ${name}${why}`));
const ok = (name, p) => assertSucceeds(p).then(() => say(true, name), (e) => say(false, name, ' — blocked: ' + e.message.slice(0, 160)));
const no = (name, p) => assertFails(p).then(() => say(true, name), () => say(false, name, ' — ALLOWED (hole)'));
const page = (d, uid, x = {}) => setDoc(doc(d, 'signupPages/' + uid), { tutorUid: uid, tutorName: 'Имя', on: true, open: ['01700', '21830'], busy: [], at: serverTimestamp(), ...x });
const req = (x = {}) => ({ tutorUid: 'T1', name: 'Мадина', age: 0, parent: '', tel: '+7 (900) 000-00-01', goal: 0, freq: 2, level: 0, how: 'zero', slots: ['01700', '21830'], at: serverTimestamp(), start: '', paid: false, solo: false, gid: '', gslots: [], ...x });
const put = (d, id, x = {}) => setDoc(doc(d, 'signups/' + id), req(x));
await no('request before the tutor opened the page', put(ANON, 'r0'));
await ok('tutor opens the page', page(T1, 'T1'));
await ok('co-admin opens own page', page(CO, 'CO', { on: false }));
await ok('no open windows', page(T1, 'T1', { open: [] }));
await ok('windows again', page(T1, 'T1'));
await no('student opens a page', page(S1, 'S1'));
await no('anon opens a page', page(ANON, 'T1'));
await no("someone else's page", page(CO, 'T1'));
await no('wrong slot', page(T1, 'T1', { open: ['71700'] }));
await no('text instead of a slot', page(T1, 'T1', { open: ['<b>x</b>'] }));
await no('extra field in the page', page(T1, 'T1', { url: 'x' }));
await ok('anon reads the page by the link', getDoc(doc(ANON, 'signupPages/T1')));
await no('anon lists the pages', getDocs(collection(ANON, 'signupPages')));
await ok('anon sends a request', put(ANON, 'r1'));
await ok('signed-in sends a request', put(S1, 'r2', { age: 9, parent: 'Мама', level: -1, how: 'tutor', slots: [] }));
const w = writeBatch(ANON);
for (const i of [3, 4, 5]) w.set(doc(ANON, 'signups/r' + i), req({ age: 7 + i, parent: 'Папа' }));
await ok('three children at once', w.commit());
for (const [n, x] of Object.entries({
  'closed page': { tutorUid: 'CO' }, 'no such tutor': { tutorUid: 'S1' }, 'no name': { name: '' }, 'long name': { name: 'x'.repeat(101) },
  'letters in the phone': { tel: 'https://x.ru' }, 'short phone': { tel: '12' }, 'age text': { age: '9' }, 'age 40': { age: 40 }, 'goal 9': { goal: 9 }, 'level 9': { level: 9 },
  'five times a week': { freq: 5 }, 'bad slots': { slots: ['x'] }, 'paid at once': { paid: true }, 'in a group at once': { gid: 'g' }, 'start at once': { start: 'b1u01/1' },
  'own date': { at: Timestamp.fromMillis(1) }, 'extra field': { url: 'x' } }))
  await no('request: ' + n, put(ANON, 'bad', x));
for (const [who, d] of [['anon', ANON], ['student', S1], ['another tutor (co-admin)', CO]]) {
  await no(who + ' reads a request', getDoc(doc(d, 'signups/r1')));
  await no(who + ' lists requests', getDocs(query(collection(d, 'signups'), where('tutorUid', '==', 'T1'))));
  await no(who + ' overwrites a request', put(d, 'r1'));
  await no(who + ' marks a request', updateDoc(doc(d, 'signups/r1'), { paid: true }));
  await no(who + ' deletes a request', deleteDoc(doc(d, 'signups/r1')));
}
await no('tutor lists everything', getDocs(collection(T1, 'signups')));
await ok('tutor lists own', getDocs(query(collection(T1, 'signups'), where('tutorUid', '==', 'T1'))));
await ok('tutor sets level, lesson, marks', updateDoc(doc(T1, 'signups/r1'), { level: 2, start: 'b1u03/2', paid: true, solo: true, gid: 'g1', gslots: ['01700'] }));
await no('tutor changes the phone', updateDoc(doc(T1, 'signups/r1'), { tel: '+70000000000' }));
await no('tutor gives it to another tutor', updateDoc(doc(T1, 'signups/r1'), { tutorUid: 'CO' }));
await no('wrong lesson', updateDoc(doc(T1, 'signups/r1'), { start: 'javascript:1' }));
await ok('admin reads', getDoc(doc(ADM, 'signups/r1')));
await ok('admin deletes', deleteDoc(doc(ADM, 'signups/r2')));
await ok('tutor deletes own', deleteDoc(doc(T1, 'signups/r1')));
await env.withSecurityRulesDisabled((c) => deleteDoc(doc(c.firestore(), 'tutors/T1')));
await no('a removed tutor reads nothing', getDocs(query(collection(T1, 'signups'), where('tutorUid', '==', 'T1'))));
await no('request to a removed tutor', put(ANON, 'r9'));
console.log(`signup: ${n - bad}/${n}`);
await env.cleanup();
process.exit(bad ? 1 : 0);
