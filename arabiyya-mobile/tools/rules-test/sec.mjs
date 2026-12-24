// Owner's security checklist (2026-12-24). EXPECT = what the owner asked for. A FAIL line = a hole.
import { initializeTestEnvironment, assertSucceeds, assertFails } from '@firebase/rules-unit-testing';
import { readFileSync } from 'fs';
import { doc, getDoc, setDoc, updateDoc, getDocs, addDoc, deleteDoc, collection, serverTimestamp, Timestamp, query, where } from 'firebase/firestore';
import { ref, uploadBytes, getBytes } from 'firebase/storage';
const env = await initializeTestEnvironment({
  projectId: 'yusr-test',
  firestore: { rules: readFileSync('firestore.rules', 'utf8'), host: '127.0.0.1', port: 8085 },
  storage: { rules: readFileSync('storage.rules', 'utf8'), host: '127.0.0.1', port: 9199 },
});
const NOW = Timestamp.now();
await env.withSecurityRulesDisabled(async (c) => {
  const d = c.firestore();
  await setDoc(doc(d, 'admins/ADM'), { since: 'owner' });
  await setDoc(doc(d, 'tutors/T1'), { since: NOW });
  await setDoc(doc(d, 'tutors/T2'), { since: NOW });
  for (const [u, t] of [['ADM', ''], ['T1', ''], ['T2', ''], ['S1', 'T1'], ['S2', 'T2'], ['S3', ''], ['S4', '']])
    await setDoc(doc(d, 'users/' + u), { name: u, email: u.toLowerCase() + '@x.ru', createdAt: u === 'S4' ? Timestamp.fromMillis(Date.now() - 30 * 864e5) : NOW, tutorRequest: false, ...(t ? { tutorUid: t } : {}) });
  await setDoc(doc(d, 'mfiles/F0'), { lesson: 'b1u01~1', name: 'free.pdf', type: 'application/pdf', size: 10, parts: 1, by: 'T1', at: NOW });
  await setDoc(doc(d, 'mfiles/F0/parts/0'), { d: 'AAAA', by: 'T1' });
  for (const u of ['S1', 'S2']) await setDoc(doc(d, 'progress/' + u), { done: {}, steps: {}, hw: {} });
  await setDoc(doc(d, 'submissions/W1'), { tutorUid: 'T1', studentUid: 'S1', studentName: 'S1', unit: 'b1u01', lesson: 1, title: 'x', items: [], at: NOW, status: 'new', comment: '', grade: '', checkedAt: null });
  await setDoc(doc(d, 'submissions/W2'), { tutorUid: 'T2', studentUid: 'S2', studentName: 'S2', unit: 'b1u01', lesson: 1, title: 'x', items: [], at: NOW, status: 'new', comment: '', grade: '', checkedAt: null });
  await setDoc(doc(d, 'assignments/A2'), { tutorUid: 'T2', tutorName: 'T2', studentUid: 'S2', studentName: 'S2', unit: 'b1u02', lesson: 1, step: 5, title: 'x', items: [], due: null, note: '', createdAt: NOW });
  await setDoc(doc(d, 'mfiles/F1'), { lesson: 'b1u05~1', name: 'paid.pdf', type: 'application/pdf', size: 10, parts: 1, by: 'T1', at: NOW });
  await setDoc(doc(d, 'mfiles/F1/parts/0'), { d: 'AAAA', by: 'T1' });
  await setDoc(doc(d, 'groups/G2'), { tutorUid: 'T2', name: 'g', invite: '', live: '', at: NOW });
  await uploadBytes(ref(c.storage(), 'videos/T1/v.mp4'), new Uint8Array([1, 2, 3]), { contentType: 'video/mp4' });
});
const as = (u) => env.authenticatedContext(u, { email: u.toLowerCase() + '@x.ru' });
const S1 = as('S1').firestore(), T1 = as('T1').firestore(), ADM = as('ADM').firestore(), ANON = env.unauthenticatedContext().firestore();
const R = [];
const ok = async (n, p) => { try { await assertSucceeds(p); R.push('OK   ' + n); } catch (e) { R.push('FAIL ' + n + ' — blocked: ' + e.message.slice(0, 90)); } };
const no = async (n, p) => { try { await assertFails(p); R.push('OK   ' + n); } catch { R.push('FAIL ' + n + ' — ALLOWED (hole)'); } };

R.push('--- student: own data only');
await ok('student reads own profile', getDoc(doc(S1, 'users/S1')));
await ok('student reads own progress', getDoc(doc(S1, 'progress/S1')));
await ok('student writes own progress', setDoc(doc(S1, 'progress/S1'), { done: {}, steps: { 'b1u01~1': 2 }, hw: {}, solved: {} }));
await no('student reads another student profile', getDoc(doc(S1, 'users/S2')));
await no('student reads another student progress', getDoc(doc(S1, 'progress/S2')));
await no('student writes another student progress', setDoc(doc(S1, 'progress/S2'), { done: {}, steps: {}, hw: {} }));
await no('student reads another student work', getDoc(doc(S1, 'submissions/W2')));
await no('student lists all works', getDocs(collection(S1, 'submissions')));
await no('student reads another student homework', getDoc(doc(S1, 'assignments/A2')));
await no('student sends a work as another student', addDoc(collection(S1, 'submissions'), { tutorUid: 'T2', studentUid: 'S2', studentName: 'x', unit: 'b1u01', lesson: 1, title: 'x', items: [], at: serverTimestamp(), status: 'new', comment: '', grade: '', checkedAt: null }));
await no('student lists users', getDocs(collection(S1, 'users')));
R.push('--- student cannot change role, access or tutor');
await no('student makes self admin', setDoc(doc(S1, 'admins/S1'), { since: 'x' }));
await no('student makes self tutor', setDoc(doc(S1, 'tutors/S1'), { since: NOW }));
await no('student extends own access', updateDoc(doc(S1, 'users/S1'), { accessUntil: Timestamp.fromMillis(Date.now() + 9e10) }));
await no('student sets a role field', updateDoc(doc(S1, 'users/S1'), { role: 'admin' }));
await no('student switches to another tutor', updateDoc(doc(S1, 'users/S1'), { tutorUid: 'T2' }));
await no('student removes own tutor', updateDoc(doc(S1, 'users/S1'), { tutorUid: null }));
await no('student joins another tutor group', updateDoc(doc(S1, 'users/S1'), { groups: ['G2'] }));
await env.withSecurityRulesDisabled(async (c) => updateDoc(doc(c.firestore(), 'users/S1'), { tutorUid: 'T1', groups: [] }));
R.push('--- tutor: own students only');
await ok('tutor reads own student', getDoc(doc(T1, 'users/S1')));
await ok('tutor reads own student progress', getDoc(doc(T1, 'progress/S1')));
await ok('tutor reads own student work', getDoc(doc(T1, 'submissions/W1')));
await no('tutor reads other tutor student', getDoc(doc(T1, 'users/S2')));
await no('tutor reads other tutor student progress', getDoc(doc(T1, 'progress/S2')));
await no('tutor reads other tutor student work', getDoc(doc(T1, 'submissions/W2')));
await no('tutor lists all works', getDocs(collection(T1, 'submissions')));
await ok('tutor lists own works', getDocs(query(collection(T1, 'submissions'), where('tutorUid', '==', 'T1'))));
await no('tutor lists all users', getDocs(collection(T1, 'users')));
await no('tutor lists all progress', getDocs(collection(T1, 'progress')));
await no('tutor gives homework to other tutor student', addDoc(collection(T1, 'assignments'), { tutorUid: 'T1', tutorName: 'T1', studentUid: 'S2', studentName: 'S2', unit: 'b1u01', lesson: 1, step: 5, title: 'x', items: [], due: null, note: '', createdAt: NOW }));
await no('tutor takes another tutor student', updateDoc(doc(T1, 'users/S2'), { tutorUid: 'T1' }));
await no('tutor makes a student tutor', setDoc(doc(T1, 'tutors/S1'), { since: NOW }));
await ok('tutor changes own student access (owner 2026-12-24)', updateDoc(doc(T1, 'users/S1'), { accessUntil: Timestamp.fromMillis(Date.now() + 9e10) }));
R.push('--- roles and access: only the admin; admins closed');
await ok('admin sets access', updateDoc(doc(ADM, 'users/S3'), { accessUntil: NOW }));
await ok('admin assigns a tutor', updateDoc(doc(ADM, 'users/S3'), { tutorUid: 'T1' }));
await ok('admin approves a tutor', setDoc(doc(ADM, 'tutors/S3'), { since: NOW }));
await no('admin writes admins from the app', setDoc(doc(ADM, 'admins/T1'), { since: 'x' }));
await no('nobody deletes admins from the app', deleteDoc(doc(ADM, 'admins/ADM')));
R.push('--- paid lessons and files');
await ok('the list of a lesson files (names) stays visible', getDoc(doc(ANON, 'mfiles/F1')));
await ok('anonymous opens a file of the free unit', getDoc(doc(ANON, 'mfiles/F0/parts/0')));
await no('anonymous reads file content', getDoc(doc(ANON, 'mfiles/F1/parts/0')));
await no('student without access (trial over) reads paid lesson file', getDoc(doc(as('S4').firestore(), 'mfiles/F1/parts/0')));
await ok('student in the trial reads paid lesson file', getDoc(doc(S1, 'mfiles/F1/parts/0')));
await env.withSecurityRulesDisabled(async (c) => updateDoc(doc(c.firestore(), 'users/S4'), { accessUntil: Timestamp.fromMillis(Date.now() + 864e5) }));
await ok('student with paid access reads paid lesson file', getDoc(doc(as('S4').firestore(), 'mfiles/F1/parts/0')));
let anonVideo = 'blocked';
try { await getBytes(ref(env.unauthenticatedContext().storage(), 'videos/T1/v.mp4')); anonVideo = 'ALLOWED'; } catch {}
R.push((anonVideo === 'blocked' ? 'OK   ' : 'FAIL ') + 'anonymous downloads a tutor video file' + (anonVideo === 'blocked' ? '' : ' — ALLOWED (hole)'));
R.push('--- storage writes');
const up = async (u, path, type) => { try { await uploadBytes(ref(as(u).storage(), path), new Uint8Array([1]), { contentType: type }); return true; } catch { return false; } };
R.push(((await up('S1', 'videos/S1/x.mp4', 'video/mp4')) ? 'FAIL student uploads a video — ALLOWED' : 'OK   student cannot upload video'));
R.push(((await up('T1', 'videos/T2/x.mp4', 'video/mp4')) ? 'FAIL tutor uploads into another tutor folder — ALLOWED' : 'OK   tutor cannot upload into another tutor folder'));
R.push(((await up('T1', 'videos/T1/x.html', 'text/html')) ? 'FAIL tutor uploads non-video — ALLOWED' : 'OK   tutor cannot upload non-video'));
R.push(((await up('T1', 'videos/T1/ok.mp4', 'video/mp4')) ? 'OK   tutor uploads own video' : 'FAIL tutor cannot upload own video'));
R.push(((await up('S1', 'other/x.bin', 'application/octet-stream')) ? 'FAIL upload outside videos/ — ALLOWED' : 'OK   nothing outside videos/'));
console.log(R.join('\n'));
console.log(`\n${R.filter((x) => x.startsWith('OK')).length} OK, ${R.filter((x) => x.startsWith('FAIL')).length} FAIL`);
await env.cleanup();
