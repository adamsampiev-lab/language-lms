// A tutor's new code: students are disconnected and come back with the new code (owner, 2027-01-01).
// And: a tutor can't touch the main course, own additions are seen by own students only.
import { initializeTestEnvironment, assertSucceeds, assertFails } from '@firebase/rules-unit-testing';
import { readFileSync } from 'fs';
import { collection, deleteDoc, doc, getDoc, getDocs, query, serverTimestamp, setDoc, Timestamp, updateDoc, where, writeBatch } from 'firebase/firestore';
const env = await initializeTestEnvironment({ projectId: 'sharh-cut', firestore: { rules: readFileSync('firestore.rules', 'utf8'), host: '127.0.0.1', port: 8085 } });
const soon = Timestamp.fromMillis(Date.now() + 864e5 * 30);
const user = (tutorUid, x = {}) => ({ name: 'N', email: 'n@x', createdAt: Timestamp.fromMillis(Date.now()), tutorRequest: false, accessUntil: soon, tutorUid, groups: [], ...x });
await env.withSecurityRulesDisabled(async (c) => {
  const d = c.firestore();
  await setDoc(doc(d, 'admins/ADM'), {});
  for (const t of ['T1', 'T2', 'CO']) await setDoc(doc(d, 'tutors/' + t), {});
  await setDoc(doc(d, 'coadmins/CO'), {});
  await setDoc(doc(d, 'users/S1'), user('T1', { groups: ['G1'], openTo: 'b1u03/2' }));
  await setDoc(doc(d, 'users/S2'), user('T1'));
  await setDoc(doc(d, 'users/S3'), user('T2'));
  await setDoc(doc(d, 'groups/G1'), { tutorUid: 'T1', name: 'G', invite: 'GRPOLD', live: '' });
  await setDoc(doc(d, 'invites/OLD111'), { tutorUid: 'T1', tutorName: 'T', groupId: '', groupName: '' });
  await setDoc(doc(d, 'invites/GRPOLD'), { tutorUid: 'T1', tutorName: 'T', groupId: 'G1', groupName: 'G' });
  await setDoc(doc(d, 'progress/S1'), { done: {}, steps: {}, hw: {} });
  await setDoc(doc(d, 'submissions/W1'), { tutorUid: 'T1', studentUid: 'S1', status: 'new' });
  await setDoc(doc(d, 'clevels/A1'), { ownerUid: 'T1', ownerName: 'T', title: 'L', sub: '+b1', published: true, common: false, order: 1, data: '[]' });
});
const as = (u) => env.authenticatedContext(u).firestore();
const [ADM, T1, T2, CO, S1, S2, S3] = ['ADM', 'T1', 'T2', 'CO', 'S1', 'S2', 'S3'].map(as);
let bad = 0, n = 0;
const say = (good, name, why = '') => (n++, good || bad++, console.log(`${good ? 'OK  ' : 'FAIL'} ${name}${why}`));
const ok = (name, p) => assertSucceeds(p).then(() => say(true, name), (e) => say(false, name, ' — blocked: ' + e.message.slice(0, 160)));
const no = (name, p) => assertFails(p).then(() => say(true, name), () => say(false, name, ' — ALLOWED (hole)'));
const put = (d, uid, x = {}) => setDoc(doc(d, 'trialRequests/' + uid), { uid, name: 'Имя', contact: '@nick', when: '', at: serverTimestamp(), done: false, ...x });
const cutIt = (d, uid, x = {}) => updateDoc(doc(d, 'users/' + uid), { tutorUid: null, cutFrom: 'T1', ...x });
const adds = (d) => getDocs(query(collection(d, 'clevels'), where('published', '==', true), where('ownerUid', '==', 'T1')));
// additions to the main levels
await ok('own student reads the additions', adds(S1));
await no("another tutor's student does not", adds(S3));
await no('another tutor does not', getDoc(doc(T2, 'clevels/A1')));
await no('another tutor changes the additions', updateDoc(doc(T2, 'clevels/A1'), { data: '[1]' }));
await no('another tutor deletes the additions', deleteDoc(doc(T2, 'clevels/A1')));
for (const [w, d] of [['tutor', T1], ['co-admin', CO]]) {
  await no(w + ' changes a main lesson', setDoc(doc(d, 'overrides/b1u01'), { data: '[]', by: w === 'tutor' ? 'T1' : 'CO', updatedAt: serverTimestamp() }));
  await no(w + ' deletes a main correction', deleteDoc(doc(d, 'overrides/b1u01')));
}
// who may disconnect
await ok('group is open before', getDoc(doc(S1, 'groups/G1')));
await no('another tutor disconnects', cutIt(T2, 'S1'));
await no('another tutor in own name', cutIt(T2, 'S1', { cutFrom: 'T2' }));
await no('tutor writes another name', cutIt(T1, 'S1', { cutFrom: 'T2' }));
await no('tutor gives the student to another', updateDoc(doc(T1, 'users/S1'), { tutorUid: 'T2', cutFrom: 'T1' }));
await no('tutor empties the groups too', cutIt(T1, 'S1', { groups: [], name: 'X' }));
await no('student disconnects like that', cutIt(S1, 'S1'));
await no('student writes cutFrom', updateDoc(doc(S1, 'users/S1'), { cutFrom: null }));
// the change itself, as the app does it
await ok('group code is replaced', (() => { const b = writeBatch(T1); b.set(doc(T1, 'invites/GRPNEW'), { tutorUid: 'T1', tutorName: 'T', groupId: 'G1', groupName: 'G', at: serverTimestamp() }); b.update(doc(T1, 'groups/G1'), { invite: 'GRPNEW' }); b.delete(doc(T1, 'invites/GRPOLD')); return b.commit(); })());
await ok('code is replaced, students are off', (() => { const b = writeBatch(T1); b.set(doc(T1, 'invites/NEW222'), { tutorUid: 'T1', tutorName: 'T', groupId: '', groupName: '', at: serverTimestamp() }); b.delete(doc(T1, 'invites/OLD111')); for (const u of ['S1', 'S2']) b.update(doc(T1, 'users/' + u), { tutorUid: null, cutFrom: 'T1' }); return b.commit(); })());
const s1 = (await getDoc(doc(S1, 'users/S1'))).data();
say(s1.groups[0] === 'G1' && s1.openTo === 'b1u03/2' && !!s1.accessUntil, 'the student keeps groups, lessons and paid time');
// cut off both ways
await no('student: group', getDoc(doc(S1, 'groups/G1')));
await no("student: tutor's lessons", adds(S1));
await no("tutor: student's progress", getDoc(doc(T1, 'progress/S1')));
await no('tutor: opens lessons', updateDoc(doc(T1, 'users/S1'), { openTo: '' }));
await no('tutor: takes the student back by hand', updateDoc(doc(T1, 'users/S1'), { tutorUid: 'T1' }));
await no('student: old code', updateDoc(doc(S1, 'users/S1'), { tutorUid: 'T1', inviteCode: 'OLD111' }));
await no('student: old group code', updateDoc(doc(S1, 'users/S1'), { tutorUid: 'T1', inviteCode: 'GRPOLD' }));
await no('student: without a code', updateDoc(doc(S1, 'users/S1'), { tutorUid: 'T1' }));
const waiting = (d, t) => getDocs(query(collection(d, 'users'), where('cutFrom', '==', t), where('tutorUid', '==', null)));
await ok('tutor sees who has not come back', waiting(T1, 'T1'));
say((await waiting(T1, 'T1')).size === 2, 'two are waited for');
await no('another tutor does not see them', waiting(T2, 'T1'));
await ok('student: own sent work stays', getDoc(doc(S1, 'submissions/W1')));
// back
await ok('student: the new code', updateDoc(doc(S1, 'users/S1'), { tutorUid: 'T1', inviteCode: 'NEW222' }));
await ok('group is back', getDoc(doc(S1, 'groups/G1')));
await ok('lessons are back', adds(S1));
await ok('progress is back', getDoc(doc(T1, 'progress/S1')));
say((await waiting(T1, 'T1')).size === 1, 'one is waited for');
await ok('co-admin moves a student', updateDoc(doc(CO, 'users/S2'), { tutorUid: 'T2', groups: [], cutFrom: null }));
await no('the former tutor no longer reads the student', getDoc(doc(T1, 'users/S2')));
// one tutor (owner, 2027-01-02): what the co-admin adds is for every student, like the admin's; a plain tutor can't do that
const VID = { tutorUid: 'CO', tutorName: 'C', unit: 'b1u01', lesson: 1, title: 'v', kind: 'link', url: 'https://youtu.be/aaaaaaaaaaa', path: '', thumb: '', questions: [], all: true, at: serverTimestamp() };
await ok('co-admin adds a video for all', setDoc(doc(CO, 'videos/CV'), VID));
await ok("another tutor's student reads it", getDoc(doc(S1, 'videos/CV')));
await no('tutor adds a video for all', setDoc(doc(T1, 'videos/CV2'), { ...VID, tutorUid: 'T1' }));
const LV = { ownerUid: 'CO', ownerName: 'C', title: 'L', sub: '+b1', published: true, common: true, order: 1, data: '[]', updatedAt: serverTimestamp() };
await ok('co-admin adds common lessons', setDoc(doc(CO, 'clevels/CC'), LV));
await ok("another tutor's student reads them", getDoc(doc(S1, 'clevels/CC')));
await no('tutor adds common lessons', setDoc(doc(T1, 'clevels/CC2'), { ...LV, ownerUid: 'T1' }));
await ok('co-admin adds a common file', setDoc(doc(CO, 'mfiles/CF'), { lesson: 'b1u01~1', name: 'x.pdf', type: 'application/pdf', size: 10, parts: 1, by: 'CO', common: true, at: serverTimestamp() }));

console.log(`cut: ${n - bad}/${n}`);
await env.cleanup();
process.exit(bad ? 1 : 0);
