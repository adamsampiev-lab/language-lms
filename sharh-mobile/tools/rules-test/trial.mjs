// Requests for a trial lesson: own one only, the contact is seen by the admin alone (2026-12-30).
import { initializeTestEnvironment, assertSucceeds, assertFails } from '@firebase/rules-unit-testing';
import { readFileSync } from 'fs';
import { collection, deleteDoc, doc, getDoc, getDocs, serverTimestamp, setDoc, Timestamp, updateDoc } from 'firebase/firestore';
const env = await initializeTestEnvironment({ projectId: 'sharh-trial', firestore: { rules: readFileSync('firestore.rules', 'utf8'), host: '127.0.0.1', port: 8085 } });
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
const put = (d, uid, x = {}) => setDoc(doc(d, 'trialRequests/' + uid), { uid, name: 'Имя', contact: '@nick', when: '', at: serverTimestamp(), done: false, ...x });
await ok('no request yet: own read', getDoc(doc(S1, 'trialRequests/S1')));
await ok('student sends', put(S1, 'S1'));
await ok('student changes own', put(S1, 'S1', { contact: '+79000000000', when: 'вечером' }));
await no('for someone else', put(S1, 'S2'));
await no('anon sends', put(ANON, 'S1'));
await no('another uid inside', put(S1, 'S1', { uid: 'S2' }));
await no('marked as answered by the author', put(S1, 'S1', { done: true }));
await no('own date', put(S1, 'S1', { at: Timestamp.fromMillis(1) }));
await no('extra field', put(S1, 'S1', { url: 'https://x' }));
await no('contact too long', put(S1, 'S1', { contact: 'x'.repeat(101) }));
await no('contact too short', put(S1, 'S1', { contact: 'x' }));
await no('when too long', put(S1, 'S1', { when: 'x'.repeat(201) }));
await ok('author reads own', getDoc(doc(S1, 'trialRequests/S1')));
for (const [w, d] of [['another student', S2], ['tutor', T1], ['co-admin', CO], ['anon', ANON]]) {
  await no(w + ' reads a request', getDoc(doc(d, 'trialRequests/S1')));
  await no(w + ' lists requests', getDocs(collection(d, 'trialRequests')));
  await no(w + ' marks a request', updateDoc(doc(d, 'trialRequests/S1'), { done: true }));
  await no(w + ' deletes a request', deleteDoc(doc(d, 'trialRequests/S1')));
}
await no('author deletes', deleteDoc(doc(S1, 'trialRequests/S1')));
await ok('admin lists', getDocs(collection(ADM, 'trialRequests')));
await no('admin changes the contact', updateDoc(doc(ADM, 'trialRequests/S1'), { contact: '@other' }));
await ok('admin marks as answered', updateDoc(doc(ADM, 'trialRequests/S1'), { done: true }));
await ok('author asks again', put(S1, 'S1'));
await ok('admin deletes', deleteDoc(doc(ADM, 'trialRequests/S1')));
console.log(`trial: ${n - bad}/${n}`);
await env.cleanup();
process.exit(bad ? 1 : 0);
